class Persistence:
    def __init__(self, db_path):
        self.db_path = db_path

    def save_data(self, data):
        import sqlite3
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, content TEXT)')
        cursor.execute('INSERT INTO notes (content) VALUES (?)', (data,))
        conn.commit()
        conn.close()

    def load_data(self):
        import sqlite3
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT content FROM notes')
        rows = cursor.fetchall()
        conn.close()
        return [row[0] for row in rows]