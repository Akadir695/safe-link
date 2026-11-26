from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def read_root():
    return {"message": "SafeLink is running"}
@app.get("/hello/{name}")
def hello_name(name: str):
     return {"message": f"{name}"} # FastAPI converts dict to JSON automatically.