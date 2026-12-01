from typing import Annotated
from fastapi import APIRouter, Form, HTTPException, Request        
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates                      
from app.services.shortener import generate_code, get_link, save_link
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
    return templates.TemplateResponse(request, "result.html", {"short_url": short_url})
  
@router.get("/{code}")
def redirect_to_url(code: str):
    long_url = get_link(code)
    if long_url is None:
        raise HTTPException(status_code=404, detail="Short link not found")
    return RedirectResponse(long_url)