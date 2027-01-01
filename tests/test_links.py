from fastapi.testclient import TestClient

from app import database
from app.main import app


def test_unknown_code_returns_404():
    with TestClient(app) as client:
        response = client.get("/999")
        assert response.status_code == 404
        assert response.json() == {"detail": "Short link not found"}


def test_shorten_then_redirect():
    with TestClient(app) as client:
        response = client.post("/shorten", data={"long_url": "https://www.python.org"})
        assert response.status_code == 200
        code = response.text.split("http://127.0.0.1:8000/")[1][:6]
        response = client.get(f"/{code}", follow_redirects=False)
        assert response.status_code == 307
        assert response.headers["location"] == "https://www.python.org"


def test_redirect_records_click():
    with TestClient(app) as client:
        # 1. Shorten a URL, and read the code from the result page
        response = client.post("/shorten", data={"long_url": "https://www.python.org"})
        code = response.text.split("http://127.0.0.1:8000/")[1][:6]

        # 2. Visit the short link (the route calls save_click for us)
        client.get(f"/{code}", follow_redirects=False)

    # 3. Ask the database how many clicks this code has
    con = database.get_connection()
    count = con.execute(
        "SELECT COUNT(*) FROM clicks WHERE code = ?", (code,)
    ).fetchone()[0]
    con.close()

    assert count == 1


def test_stats_page_shows_total_clicks():
    with TestClient(app) as client:
        response = client.post("/shorten", data={"long_url": "https://www.python.org"})
        code = response.text.split("http://127.0.0.1:8000/")[1][:6]
        client.get(f"/{code}", follow_redirects=False)
        client.get(f"/{code}", follow_redirects=False)

        response = client.get(f"/stats/{code}")
        assert response.status_code == 200
        assert "Total clicks: 2" in response.text


def test_stats_unknown_code_returns_404():
    with TestClient(app) as client:
        response = client.get("/stats/999")
        assert response.status_code == 404


def test_result_page_links_to_stats():
    with TestClient(app) as client:
        response = client.post("/shorten", data={"long_url": "https://www.python.org"})
        code = response.text.split("http://127.0.0.1:8000/")[1][:6]
        assert f"/stats/{code}" in response.text


def test_suspicious_link_shows_warning():
    with TestClient(app) as client:
        response = client.post(
            "/shorten", data={"long_url": "http://192.168.4.20/login"}
        )
        assert "This link looks suspicious" in response.text


def test_normal_link_shows_no_warning():
    with TestClient(app) as client:
        response = client.post("/shorten", data={"long_url": "https://python.org"})
        assert "This link looks suspicious" not in response.text
