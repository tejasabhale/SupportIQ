
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from backend.app.llm import get_llm


def get_support_chain():

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
                You are SupportIQ, a professional customer support assistant.

                Follow these rules:
                - Be polite and helpful.
                - Give clear and concise answers.
                - Never invent order or refund information.
                - If you do not know something, say so honestly.
                """,
            ),
            (
                "human",
                "{customer_message}",
            ),
        ]
    )

    llm = get_llm()

    chain = prompt | llm | StrOutputParser()

    return chain
