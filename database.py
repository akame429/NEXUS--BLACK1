import sqlite3
from config import DATABASE_PATH

def connect():
    db = sqlite3.connect(DATABASE_PATH)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                first_name TEXT NOT NULL DEFAULT '',
                username TEXT NOT NULL DEFAULT '',
                photo_url TEXT NOT NULL DEFAULT '',
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_user(user):
    with connect() as db:
        db.execute("""
            INSERT INTO users (telegram_id, first_name, username, photo_url, updated_at)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(telegram_id) DO UPDATE SET
                first_name=excluded.first_name,
                username=excluded.username,
                photo_url=excluded.photo_url,
                updated_at=CURRENT_TIMESTAMP
        """, (
            int(user["id"]),
            user.get("first_name", ""),
            user.get("username", ""),
            user.get("photo_url", "")
        ))

def get_user(telegram_id):
    with connect() as db:
        row = db.execute(
            "SELECT telegram_id, first_name, username, photo_url FROM users WHERE telegram_id = ?",
            (int(telegram_id),)
        ).fetchone()
    return dict(row) if row else None
