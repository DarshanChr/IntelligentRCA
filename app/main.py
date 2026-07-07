from fastapi import FastAPI
from app.api.routes import rca

app = FastAPI()
app.include_router(rca.router)

@app.get("/")
def root():
    return {"message": "API Running"}