from app import database
from app.services.stats import get_browser_name, get_last_7_days


def test_chrome_is_not_counted_as_safari():
    user_agent = "Mozilla/5.0 Chrome/159.0.0.0 Safari/537.36"
    assert get_browser_name(user_agent) == "Chrome"


def test_missing_user_agent_is_unknown():
    assert get_browser_name(None) == "Unknown"


def test_last_7_days_includes_days_without_clicks():
    database.init_db()
    result = get_last_7_days("abc123")
    assert len(result) == 7
