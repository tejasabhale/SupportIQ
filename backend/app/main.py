
from fastapi import FastAPI

from backend.app.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered customer support system",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to SupportIQ",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }
