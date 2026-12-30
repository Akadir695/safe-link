from app.database import get_connection


def get_total_clicks(code):
    con = get_connection()
    cur = con.cursor()
    count = cur.execute(
        "SELECT COUNT(*) FROM clicks WHERE code = ?", (code,)
    ).fetchone()[0]
    con.close()
    return count


def get_clicks_per_day(code):
    con = get_connection()
    cur = con.cursor()
    rows = cur.execute(
        "SELECT DATE(clicked_at), COUNT(*) FROM clicks WHERE code = ? GROUP BY DATE(clicked_at)",
        (code,),
    ).fetchall()
    con.close()
    return rows


def get_top_browsers(code):
    con = get_connection()
    cur = con.cursor()
    rows = cur.execute(
        "SELECT user_agent, COUNT(*) FROM clicks WHERE code = ? GROUP BY user_agent ORDER BY COUNT(*) DESC",
        (code,),
    ).fetchall()
    con.close()
    return rows


def get_top_referrers(code):
    con = get_connection()
    cur = con.cursor()
    rows = cur.execute(
        "SELECT referrer, COUNT(*) FROM clicks WHERE code = ? GROUP BY referrer ORDER BY COUNT(*) DESC",
        (code,),
    ).fetchall()
    con.close()
    return rows
