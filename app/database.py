import sqlite3

DB_PATH = "safelink.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS links (
            code TEXT PRIMARY KEY NOT NULL,
            long_url TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
            clicks INTEGER NOT NULL DEFAULT 0
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS clicks (
            id INTEGER PRIMARY KEY,
            code TEXT NOT NULL REFERENCES links(code),
            clicked_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
            user_agent TEXT,
            referrer TEXT
        )
    """)
    con.commit()
    con.close()


if __name__ == "__main__":
    init_db()
