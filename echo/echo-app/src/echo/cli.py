import argparse
from echo.commands import time_cmd, sysinfo_cmd, notes_cmd

def main():
    parser = argparse.ArgumentParser(description="Echo Application Command Line Interface")
    parser.add_argument('command', choices=['time', 'sysinfo', 'notes'], help='Command to execute')
    parser.add_argument('--note', type=str, help='Note text for note commands')

    args = parser.parse_args()

    if args.command == 'time':
        time_cmd.get_current_time()
    elif args.command == 'sysinfo':
        sysinfo_cmd.get_system_info()
    elif args.command == 'notes':
        if args.note:
            notes_cmd.manage_notes(args.note)
        else:
            notes_cmd.view_notes()

if __name__ == "__main__":
    main()