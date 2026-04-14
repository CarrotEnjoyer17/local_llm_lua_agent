import sqlite3
from pathlib import Path

class DBManager:
    def __init__(self) -> None:
        BASE_DIR = Path(__file__).resolve().parents[2]
        DB_PATH = BASE_DIR / "data" / "chat.db"
        print(DB_PATH)
        self.conn = sqlite3.connect(DB_PATH)
        self.cur = self.conn.cursor()
        self.cur.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id TEXT,
            role TEXT,
            content TEXT
            )
            """
        )

    def save_message(self, chat_id: str, role:str, content: str) -> None:
        self.cur.execute(
            "INSERT INTO messages (chat_id, role, content) VALUES (?, ?, ?)",
            (chat_id, role, content)
        )
        self.conn.commit()

    def clear_history(self, chat_id: int | None = None) -> None:
        if chat_id is None:
            self.cur.execute("DELETE FROM messages")
        else:
            self.cur.execute(
                "DELETE FROM messages WHERE chat_id = ?",
                (chat_id,)
            )
        self.conn.commit()

    def load_history(self, chat_id: str) -> list[dict]:
        self.cur.execute(
            """
            SELECT role, content
            FROM messages
            WHERE chat_id = ?
            ORDER BY id
            """,
            (chat_id,)
        )
        return [{"role": r, "content": c} for r, c in self.cur.fetchall()]

    def form_user_request(self, chat_id: int, user_text: str):
        history = self.load_history(chat_id)[-30:]
        history.append({"role": "user", "content": user_text})
        return history