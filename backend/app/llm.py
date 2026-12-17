
from langchain_groq import ChatGroq

from backend.app.config import settings


def get_llm() -> ChatGroq:
    return ChatGroq(
        model=settings.GROQ_MODEL,
        api_key=settings.GROQ_API_KEY,
        temperature=0,
        max_retries=2,
        timeout=30,
    )
