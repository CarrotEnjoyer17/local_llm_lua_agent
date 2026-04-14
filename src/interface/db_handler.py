import sqlite3
from pathlib import Path

def init_db():
    BASE_DIR = Path(__file__).resolve().parents[2]
    DB_PATH = BASE_DIR / "data" / "chat.db"
    conn = sqlite3.connect()
    cur = conn.cursor()

    cur.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    chat_id TEXT,
    role TEXT,
    contenc TEXT
)
""")

def save_message(chat_id: str, role:str, content: str):
    cur.execute(
        "INSERT INTO messages (chat_id, role, content) VALUES (?, ?, ?)",
        (chat_id, role, content)
    )
    conn.commit()

def load_history(chat_id: str):
    cur.execute("""
        SELECT role, content
        FROM messages
        WHERE chat_id = ?
        ORDER BY id
    """, (chat_id,))
    return [{"role": r, "content": c} for r, c in cur.fetchall()]

def form_user_request(chat_id: int, user_text: str):
    history = load_history(chat_id[-30:])
