import sqlite3
from pathlib import Path

class Database:
    def __init__(self, db_path="data/knowledge_space.db"):
        if db_path == "data/knowledge_space.db":
            Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT,
            parent_id INTEGER,
            FOREIGN KEY(parent_id) REFERENCES notes(id)
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def add_note(self, title, content, parent_id=None):
        query = "INSERT INTO notes (title, content, parent_id) VALUES (?, ?, ?)"
        self.conn.execute(query, (title, content, parent_id))
        self.conn.commit()
    
    def get_all_notes(self):
        cursor = self.conn.execute("SELECT id, title, content, parent_id FROM notes ORDER BY id")
        return [dict(zip(("id", "title", "content", "parent_id"), row)) for row in cursor]
