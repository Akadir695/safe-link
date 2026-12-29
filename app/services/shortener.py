import secrets
import string

from app.database import get_connection

ALPHABET = string.ascii_letters + string.digits


def generate_code(length=6):
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


def save_link(code, long_url):
    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO links (code, long_url) VALUES (?, ?)",
        (code, long_url),
    )
    con.commit()
    con.close()


def save_click(code, user_agent, referrer):
    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO clicks (code, user_agent,  referrer) VALUES (?, ?, ?)",
        (code, user_agent, referrer),
    )
    con.commit()
    con.close()


def get_link(code):
    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "SELECT long_url FROM links WHERE code = ?",
        (code,),
    )
    row = cur.fetchone()
    con.close()
    if row is None:
        return None
    return row[0]
