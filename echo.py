#!/usr/bin/env python3
"""
Echo assistant - single-file v2
Features:
 - SQLite persistence for notes, kv, reminders
 - TTS (pyttsx3 or espeak fallback)
 - Safe calculator (math only via AST)
 - Scheduling reminders (APScheduler if available, fallback)
 - File search / open
 - Local LLM hookup placeholder (local_llm.py)
 - Optional simple Tk GUI (--gui)
 - Centralized respond() for console + optional GUI output
"""
import ast
import json
import os
import shutil
import signal
import subprocess
import sys
import sqlite3
import tarfile
import threading
from datetime import datetime, timezone
from pathlib import Path
import platform
import socket
try:
    from typing import Optional
except Exception:
    pass

# optional deps
try:
    import psutil
except Exception:
    psutil = None

try:
    import pyttsx3
except Exception:
    pyttsx3 = None

# scheduler (APScheduler optional)
try:
    from apscheduler.schedulers.background import BackgroundScheduler
    APS = True
except Exception:
    APS = False

# GUI (optional)
try:
    import tkinter as tk
    from tkinter.scrolledtext import ScrolledText
    TK = True
except Exception:
    TK = False

HOME = Path.home()
ROOT = HOME / ".local" / "share" / "echo_assistant"
ROOT.mkdir(parents=True, exist_ok=True)
DB_PATH = ROOT / "echo.db"
PROJECTS_ROOT = HOME / "echo_projects"
PROJECTS_ROOT.mkdir(parents=True, exist_ok=True)
CONFIG_PATH = ROOT / "config.json"
if not CONFIG_PATH.exists():
    CONFIG_PATH.write_text(json.dumps({"persona": "companion", "voice": "default"}, indent=2), encoding="utf-8")


def load_config():
    try:
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


# ---------- persistence (SQLite) ----------
def init_db(path=DB_PATH):
    conn = sqlite3.connect(str(path), check_same_thread=False)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT NOT NULL,
        ts TEXT NOT NULL
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS kv (
        key TEXT PRIMARY KEY,
        value TEXT
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS reminders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        at TEXT NOT NULL,
        msg TEXT NOT NULL,
        delivered INTEGER DEFAULT 0
    )""")
    conn.commit()
    return conn


DB = init_db()


def db_add_note(text):
    cur = DB.cursor()
    cur.execute("INSERT INTO notes (text, ts) VALUES (?,?)", (text, datetime.now(timezone.utc).isoformat()))
    DB.commit()


def db_list_notes():
    cur = DB.cursor()
    cur.execute("SELECT id, text, ts FROM notes ORDER BY id DESC")
    return cur.fetchall()


def db_kv_set(k, v):
    cur = DB.cursor()
    cur.execute("INSERT OR REPLACE INTO kv (key, value) VALUES (?,?)", (k, v))
    DB.commit()


def db_kv_get(k):
    cur = DB.cursor()
    cur.execute("SELECT value FROM kv WHERE key=?", (k,))
    r = cur.fetchone()
    return r[0] if r else None


def db_add_reminder(at_iso, msg):
    cur = DB.cursor()
    cur.execute("INSERT INTO reminders (at, msg, delivered) VALUES (?,?,0)", (at_iso, msg))
    DB.commit()
    return cur.lastrowid


def db_list_reminders(show_all=False):
    cur = DB.cursor()
    if show_all:
        cur.execute("SELECT id, at, msg, delivered FROM reminders ORDER BY at")
    else:
        cur.execute("SELECT id, at, msg, delivered FROM reminders WHERE delivered=0 ORDER BY at")
    return cur.fetchall()


def db_mark_delivered(rem_id):
    cur = DB.cursor()
    cur.execute("UPDATE reminders SET delivered=1 WHERE id=?", (rem_id,))
    DB.commit()


# ---------- TTS ----------
class TTS:
    def __init__(self):
        self.engine = None
        if pyttsx3:
            try:
                self.engine = pyttsx3.init()
            except Exception:
                self.engine = None

    def available(self):
        return self.engine is not None or shutil.which("espeak") is not None

    def say(self, text, block=False):
        try:
            if self.engine:
                self.engine.say(text)
                if block:
                    self.engine.runAndWait()
                else:
                    threading.Thread(target=self.engine.runAndWait, daemon=True).start()
                return
            if shutil.which("espeak"):
                if block:
                    subprocess.run(["espeak", text], check=False)
                else:
                    threading.Thread(target=subprocess.run, args=(["espeak", text],), kwargs={"check": False},
                                     daemon=True).start()
        except Exception:
            pass


tts = TTS()


# ---------- central output + optional GUI ----------
GUI = {"enabled": False, "app": None}


def respond(text, speak=True, block=False):
    # console
    if text is None:
        text = ""
    print(text)
    # GUI log
    if GUI["enabled"] and GUI["app"]:
        GUI["app"].append_text(str(text) + "\n")
    if speak:
        tts.say(str(text), block=block)


# ---------- safe calculator ----------
ALLOWED_NODES = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Num,
                 ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Mod, ast.Pow,
                 ast.USub, ast.UAdd, ast.FloorDiv)


def safe_eval(expr: str):
    """
    Evaluate simple arithmetic expressions only.
    """
    try:
        tree = ast.parse(expr, mode="eval")
        for node in ast.walk(tree):
            if not isinstance(node, ALLOWED_NODES):
                raise ValueError("unsupported operation")
        return eval(compile(tree, "<safe>", "eval"), {"__builtins__": {}}, {})
    except Exception as e:
        raise ValueError(str(e))


# ---------- scheduler ----------
if APS:
    SCHED = BackgroundScheduler()
    SCHED.start()
else:
    SCHED = None  # fallback: simple thread timers mapping
    _timers = {}
    _timers_lock = threading.Lock()


def _schedule_callback(rem_id, at_iso, msg):
    respond(f"Reminder: {msg}")
    db_mark_delivered(rem_id)


def schedule_reminder(rem_id, at_iso, msg):
    at_dt = datetime.fromisoformat(at_iso)
    now = datetime.now(timezone.utc)
    # ensure tz-aware; if naive, assume UTC
    try:
        if at_dt.tzinfo is None:
            at_dt = at_dt.replace(tzinfo=timezone.utc)
    except Exception:
        at_dt = at_dt
    delay = (at_dt - now).total_seconds()
    if delay < 0:
        # immediate
        threading.Thread(target=_schedule_callback, args=(rem_id, at_iso, msg), daemon=True).start()
        return
    if SCHED:
        job_id = f"reminder-{rem_id}"
        try:
            SCHED.add_job(_schedule_callback, 'date', run_date=at_dt.astimezone(None), args=(rem_id, at_iso, msg),
                          id=job_id, replace_existing=True)
        except Exception:
            threading.Timer(delay, _schedule_callback, args=(rem_id, at_iso, msg)).start()
    else:
        t = threading.Timer(delay, _schedule_callback, args=(rem_id, at_iso, msg))
        with _timers_lock:
            _timers[rem_id] = t
        t.start()


def load_and_schedule_pending():
    rows = db_list_reminders(show_all=False)
    for rid, at, msg, delivered in rows:
        try:
            schedule_reminder(rid, at, msg)
        except Exception:
            pass


# ---------- file utilities ----------
def search_files(query, root=HOME, max_results=200):
    # prefer ripgrep if available
    rg = shutil.which("rg") or shutil.which("ripgrep")
    results = []
    if rg:
        try:
            p = subprocess.run([rg, "--hidden", "--line-number", "--max-count", str(max_results), query, str(root)],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, check=False)
            results = p.stdout.splitlines()
        except Exception:
            results = []
    else:
        # fallback: filename match (not content)
        ql = query.lower()
        for dirpath, dirs, files in os.walk(root):
            for fn in files:
                if ql in fn.lower():
                    results.append(os.path.join(dirpath, fn))
                    if len(results) >= max_results:
                        return results
    return results


def open_path(path):
    try:
        subprocess.Popen(["xdg-open", str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass


# ---------- LLM hookup placeholder ----------
def llm_query(prompt):
    # Try a user-provided local_llm.py with query(prompt) -> str
    try:
        import local_llm  # user-provided module
        return local_llm.query(prompt)
    except Exception:
        # try llama-cpp-python if installed
        try:
            from llama_cpp import Llama
            # user must set LLAMA_PATH env var to model path; this is best-effort
            model_path = os.environ.get("LLAMA_PATH")
            if not model_path:
                return "local LLM not configured (set LLAMA_PATH or provide local_llm.py)"
            llm = Llama(model_path=model_path)
            res = llm(prompt, max_tokens=150)
            return res.get("choices", [{}])[0].get("text", "")
        except Exception:
            return "local LLM not available"


# ---------- commands ----------
def cmd_start(args):
    os.system("clear")
    respond("Starting Echo...", speak=False)
    cmd_time([])
    cmd_date([])
    load_and_schedule_pending()
    respond("startup complete", speak=False)


def cmd_time(args):
    respond(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


def cmd_date(args):
    respond(datetime.now().strftime("%Y-%m-%d"))


def cmd_clear(args):
    os.system("clear")
    respond("screen cleared", speak=False)


def cmd_sysinfo(args):
    info = {
        "platform": platform.platform(),
        "hostname": socket.gethostname()
    }
    if psutil:
        try:
            info.update({
                "cpu_percent": psutil.cpu_percent(interval=0.1),
                "memory_percent": psutil.virtual_memory().percent
            })
        except Exception:
            pass
    respond(" | ".join(f"{k}: {v}" for k, v in info.items()))


def cmd_calc(args):
    if not args:
        respond("usage: calc <expression>")
        return
    expr = " ".join(args)
    try:
        out = safe_eval(expr)
        respond(f"{expr} = {out}")
    except Exception as e:
        respond("calc error: " + str(e))


def cmd_note(args):
    if not args:
        rows = db_list_notes()
        if not rows:
            respond("no notes")
            return
        for rid, text, ts in rows:
            respond(f"{rid}. {text} ({ts})", speak=False)
        return
    if args[0] == "add":
        text = " ".join(args[1:])
        if not text:
            respond("usage: note add <text>")
            return
        db_add_note(text)
        respond("note saved")
    else:
        respond("note add <text> | note")


def cmd_remember(args):
    if not args or "=" not in " ".join(args):
        respond("remember key=value")
        return
    full = " ".join(args)
    k, v = full.split("=", 1)
    db_kv_set(k.strip(), v.strip())
    respond("remembered")


def cmd_recall(args):
    if not args:
        respond("recall <key>")
        return
    v = db_kv_get(args[0])
    if v is None:
        respond("no value")
    else:
        respond(v)


def cmd_idea(args):
    if len(args) < 2:
        respond("usage: idea <project> <text>")
        return
    project = args[0]
    text = " ".join(args[1:])
    pdir = PROJECTS_ROOT / project
    pdir.mkdir(parents=True, exist_ok=True)
    fn = pdir / "ideas.txt"
    with fn.open("a", encoding="utf-8") as fh:
        fh.write(f"{datetime.now(timezone.utc).isoformat()} - {text}\n")
    respond(f"saved to {fn}")


def cmd_projects(args):
    items = sorted([p.name for p in PROJECTS_ROOT.iterdir() if p.is_dir()])
    if not items:
        respond("no projects")
        return
    for i, n in enumerate(items, 1):
        respond(f"{i}. {n}", speak=False)


def cmd_open(args):
    if not args:
        respond("open <project/path>")
        return
    p = Path(args[0])
    if not p.exists():
        # assume project name
        p = PROJECTS_ROOT / args[0]
        if not p.exists():
            respond("not found")
            return
    open_path(p)
    respond(f"opened {p}", speak=False)


def cmd_search(args):
    if not args:
        respond("usage: search <query> [path]")
        return
    q = args[0]
    path = args[1] if len(args) > 1 else str(HOME)
    res = search_files(q, root=path)
    if not res:
        respond("no matches")
        return
    for r in res[:100]:
        respond(r, speak=False)


def cmd_mkfile(args):
    if not args:
        respond("usage: mkfile <path> [text]")
        return
    path = Path(args[0])
    text = " ".join(args[1:]) if len(args) > 1 else ""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    respond(f"created {path}")


def cmd_rm(args):
    if not args:
        respond("usage: rm <path>")
        return
    p = Path(args[0])
    try:
        if p.is_dir():
            shutil.rmtree(p)
        else:
            p.unlink()
        respond(f"removed {p}")
    except Exception as e:
        respond("remove error: " + str(e))


def cmd_freeze(args):
    out = ROOT / "requirements-freeze.txt"
    try:
        with out.open("w", encoding="utf-8") as fh:
            subprocess.run([sys.executable, "-m", "pip", "freeze"], stdout=fh, check=False)
        respond(f"frozen to {out}")
    except Exception as e:
        respond("freeze error: " + str(e))


def cmd_backup(args):
    name = f"echo_backup_{datetime.now().strftime('%Y%m%dT%H%M%S')}.tar.gz"
    out = ROOT / name
    try:
        with tarfile.open(out, "w:gz") as tar:
            tar.add(str(PROJECTS_ROOT), arcname="projects")
            tar.add(str(ROOT), arcname="echo_data")
        respond(f"backup created {out}")
    except Exception as e:
        respond("backup error: " + str(e))


def cmd_remind(args):
    # remind "in 10m" or remind "2026-01-09T12:00:00+00:00" msg
    if len(args) < 2:
        respond("usage: remind <ISO-datetime|inXm/inXh> <message>")
        return
    when = args[0]
    msg = " ".join(args[1:])
    # parse quick "in10m" or "in 10m"
    try:
        if when.startswith("in"):
            # e.g. in10m or in 10m
            rest = when[2:] if len(when) > 2 else args[1]
            if rest.endswith("m"):
                minutes = int(rest[:-1])
                at = datetime.now(timezone.utc) + timedelta(minutes=minutes)
            elif rest.endswith("h"):
                hours = int(rest[:-1])
                at = datetime.now(timezone.utc) + timedelta(hours=hours)
            else:
                respond("unknown relative format")
                return
        else:
            at = datetime.fromisoformat(when)
            if at.tzinfo is None:
                at = at.replace(tzinfo=timezone.utc)
    except Exception:
        respond("time parse error")
        return
    rid = db_add_reminder(at.isoformat(), msg)
    schedule_reminder(rid, at.isoformat(), msg)
    respond(f"reminder scheduled id={rid} at {at.isoformat()}")


def cmd_listrem(args):
    rows = db_list_reminders(show_all=True)
    if not rows:
        respond("no reminders")
        return
    for rid, at, msg, delivered in rows:
        respond(f"{rid}. {at} - {msg} (delivered={delivered})", speak=False)


def cmd_delrem(args):
    if not args:
        respond("usage: delrem <id>")
        return
    try:
        rid = int(args[0])
        cur = DB.cursor()
        cur.execute("DELETE FROM reminders WHERE id=?", (rid,))
        DB.commit()
        respond(f"deleted {rid}")
    except Exception as e:
        respond("delete error: " + str(e))


def cmd_llm(args):
    prompt = " ".join(args) if args else "hello"
    out = llm_query(prompt)
    respond("LLM: " + str(out))


def cmd_gui(args):
    if not TK:
        respond("Tkinter not available")
        return
    if GUI["enabled"]:
        respond("GUI already running")
        return
    # create a simple GUI window to show logs and input
    class EchoApp:
        def __init__(self):
            self.root = tk.Tk()
            self.root.title("Echo Assistant")
            self.txt = ScrolledText(self.root, width=100, height=30)
            self.txt.pack(fill="both", expand=True)
            self.entry = tk.Entry(self.root)
            self.entry.pack(fill="x")
            self.entry.bind("<Return>", self.on_enter)

        def append_text(self, s):
            self.txt.insert("end", s)
            self.txt.see("end")

        def on_enter(self, event=None):
            line = self.entry.get().strip()
            self.entry.delete(0, "end")
            if line:
                handle_command_line(line)

        def run(self):
            threading.Thread(target=self.root.mainloop, daemon=True).start()

    app = EchoApp()
    GUI["enabled"] = True
    GUI["app"] = app
    app.append_text("Echo GUI started\n")
    app.run()
    respond("GUI started", speak=False)


HELP = """commands:
  start, time, date, clear, sysinfo
  calc <expr>
  note add <text> | note
  remember key=value | recall key
  idea <proj> <text>, projects, open <proj>
  search <query> [path]
  mkfile <path> [text], rm <path>, cat <file>
  remind <ISO|inXm> <msg>, listrem, delrem <id>
  freeze, backup
  llm <prompt>
  gui
  help, exit, quit
"""


def cmd_help(args):
    respond(HELP, speak=False)


COMMANDS = {
    "start": cmd_start,
    "time": cmd_time,
    "date": cmd_date,
    "clear": cmd_clear,
    "sysinfo": cmd_sysinfo,
    "calc": cmd_calc,
    "note": cmd_note,
    "remember": cmd_remember,
    "recall": cmd_recall,
    "idea": cmd_idea,
    "projects": cmd_projects,
    "open": cmd_open,
    "search": cmd_search,
    "mkfile": cmd_mkfile,
    "rm": cmd_rm,
    "cat": lambda a: respond(Path(a[0]).read_text(encoding='utf-8') if a else "usage: cat <file>", speak=False) if a else respond("usage: cat <file>"),
    "remind": cmd_remind,
    "listrem": cmd_listrem,
    "delrem": cmd_delrem,
    "freeze": cmd_freeze,
    "backup": cmd_backup,
    "llm": cmd_llm,
    "gui": cmd_gui,
    "help": cmd_help,
    "exit": lambda a: sys.exit(0),
    "quit": lambda a: sys.exit(0),
}


def handle_command_line(line):
    parts = line.split()
    cmd = parts[0].lower()
    args = parts[1:]
    fn = COMMANDS.get(cmd)
    if fn:
        try:
            fn(args)
        except SystemExit:
            raise
        except Exception as e:
            respond("error: " + str(e))
    else:
        respond("unknown command. type help")


def repl():
    respond("Echo assistant started. Type 'help'.", speak=False)
    if tts.available():
        tts.say("Echo started", block=False)
    while True:
        try:
            line = input("echo> ").strip()
        except (EOFError, KeyboardInterrupt):
            respond("goodbye", speak=False)
            break
        if not line:
            continue
        handle_command_line(line)


def handle_sig(signum, frame):
    respond("shutting down...", speak=False)
    try:
        if SCHED:
            SCHED.shutdown(wait=False)
    except Exception:
        pass
    sys.exit(0)


def main():
    signal.signal(signal.SIGINT, handle_sig)
    signal.signal(signal.SIGTERM, handle_sig)
    # start scheduled reminders already in DB
    load_and_schedule_pending()
    # clear terminal for tty
    try:
        os.system("clear")
    except Exception:
        pass
    # if --gui flag provided, start GUI
    if "--gui" in sys.argv:
        cmd_gui([])
    repl()


if __name__ == "__main__":
    main()