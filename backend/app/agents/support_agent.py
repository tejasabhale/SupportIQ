from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.chat_history import InMemoryChatMessageHistory

from backend.app.llm import get_llm

from backend.app.tools.order_tools import get_order_details
from backend.app.tools.refund_tools import check_refund_eligibility_tool
from backend.app.tools.ticket_tools import create_support_ticket


chat_histories = {}


def get_support_agent():
    llm = get_llm()

    tools = [
        get_order_details,
        check_refund_eligibility_tool,
        create_support_ticket,
    ]

    llm_with_tools = llm.bind_tools(tools)

    return llm_with_tools, tools


def run_support_agent(customer_message: str, session_id: str):
    llm, tools = get_support_agent()

    if session_id not in chat_histories:
        chat_histories[session_id] = InMemoryChatMessageHistory()

    history = chat_histories[session_id]

    history.add_message(
        HumanMessage(content=customer_message)
    )

    while True:
        response = llm.invoke(history.messages)

        history.add_message(response)

        if not response.tool_calls:
            return response.content

        for tool_call in response.tool_calls:
            selected_tool = next(
                tool
                for tool in tools
                if tool.name == tool_call["name"]
            )

            tool_result = selected_tool.invoke(
                tool_call["args"]
            )

            history.add_message(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"],
                )
            )