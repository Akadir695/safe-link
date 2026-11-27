import sqlite3
def init_db():
    con = sqlite3.connect("safelink.db")
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS links (
            code TEXT PRIMARY KEY NOT NULL,
            long_url TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
            clicks INTEGER NOT NULL DEFAULT 0
        )
    """)
    con.commit()
    con.close()
    

init_db()

if __name__ == "__main__":
    init_db()