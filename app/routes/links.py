from fastapi import APIRouter, FastAPI, Form, HTTPException
from fastapi.responses import RedirectResponse
from app.services.shortener import generate_code, save_link, get_link
from typing import Annotated
import sqlite3
router = APIRouter()
@router.post("/shorten")
def shorten_link(long_url: Annotated[str, Form()]):
    code = generate_code()
    save_link(code, long_url)
    return {"short_url": f"http://127.0.0.1:8000/{code}"}
@router.get("/{code}")
def redirect_to_url(code: str):
    long_url = get_link(code)
    if long_url is None:
        raise HTTPException(status_code=404, detail="Short link not found")
    return RedirectResponse(long_url)
  