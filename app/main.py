from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import init_db
from app.routes.links import router  as links_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield
app = FastAPI(lifespan=lifespan)
app.include_router(links_router)
@app.get("/")
def read_root():
    return {"message": "SafeLink is running"}
@app.get("/hello/{name}")
def hello_name(name: str):
     return {"message": f"{name}"} # FastAPI converts dict to JSON automatically.

    