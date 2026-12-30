from collections import Counter
from datetime import UTC, datetime, timedelta

from app.database import get_connection


def get_browser_name(user_agent):
    if user_agent is None:
        return "Unknown"
    if "Edg/" in user_agent:
        return "Edge"
    if "Chrome/" in user_agent:
        return "Chrome"
    if "Firefox/" in user_agent:
        return "Firefox"
    if "Safari/" in user_agent:
        return "Safari"
    return "Other"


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
        "SELECT DATE(clicked_at), COUNT(*) FROM clicks WHERE code = ? GROUP BY DATE(clicked_at) ORDER BY DATE(clicked_at)",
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
    counts = Counter()
    for user_agent, count in rows:
        counts[get_browser_name(user_agent)] += count
    return counts.most_common()


def get_top_referrers(code):
    con = get_connection()
    cur = con.cursor()
    rows = cur.execute(
        "SELECT referrer, COUNT(*) FROM clicks WHERE code = ? GROUP BY referrer ORDER BY COUNT(*) DESC",
        (code,),
    ).fetchall()
    con.close()
    return rows


def get_last_7_days(code):
    counts = dict(get_clicks_per_day(code))
    today = datetime.now(UTC).date()
    days = [str(today - timedelta(days=n)) for n in range(6, -1, -1)]
    return [(day, counts.get(day, 0)) for day in days]
