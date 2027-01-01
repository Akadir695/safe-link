from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.services.safety import find_warnings
from app.services.shortener import generate_code, get_link, save_click, save_link
from app.services.stats import (
    get_clicks_per_day,
    get_last_7_days,
    get_top_browsers,
    get_top_referrers,
    get_total_clicks,
)

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(request, "index.html")


@router.post("/shorten")
def shorten_link(request: Request, long_url: Annotated[str, Form()]):
    code = generate_code()
    save_link(code, long_url)
    short_url = f"http://127.0.0.1:8000/{code}"
    return templates.TemplateResponse(
        request,
        "result.html",
        {"short_url": short_url, "code": code, "warnings": find_warnings(long_url)},
    )


@router.get("/{code}")
def redirect_to_url(code: str, request: Request):
    long_url = get_link(code)
    if long_url is None:
        raise HTTPException(status_code=404, detail="Short link not found")
    save_click(
        code,
        user_agent=request.headers.get("user-agent"),
        referrer=request.headers.get("referer"),
    )
    return RedirectResponse(long_url)


@router.get("/stats/{code}")
def show_stats(code: str, request: Request):
    if get_link(code) is None:
        raise HTTPException(status_code=404, detail="Short link not found")
    return templates.TemplateResponse(
        request,
        "stats.html",
        {
            "code": code,
            "total_clicks": get_total_clicks(code),
            "clicks_per_day": get_clicks_per_day(code),
            "top_browsers": get_top_browsers(code),
            "top_referrers": get_top_referrers(code),
            "last_7_days": get_last_7_days(code),
        },
    )
