from fastapi import FastAPI, HTTPException

from backend.app.config import settings
from backend.app.schemas.chat_schema import ChatRequest, ChatResponse
from backend.app.agents.support_agent import run_support_agent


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


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        response = run_support_agent(
            customer_message=request.message,
            session_id=request.session_id,
        )

        return ChatResponse(
            session_id=request.session_id,
            response=response,
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to process your message.",
        ) from error
