from app.services.stats import get_browser_name


def test_chrome_is_not_counted_as_safari():
    user_agent = "Mozilla/5.0 Chrome/159.0.0.0 Safari/537.36"
    assert get_browser_name(user_agent) == "Chrome"


def test_missing_user_agent_is_unknown():
    assert get_browser_name(None) == "Unknown"
