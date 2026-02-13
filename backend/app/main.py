from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Sentiment Analysis Microservice")

app.include_router(router)

@app.get("/")
async def health():
    return {"status": "running"}
