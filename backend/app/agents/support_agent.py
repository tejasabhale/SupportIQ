
from langchain_core.messages import HumanMessage

from backend.app.llm import get_llm
from backend.app.tools.order_tools import get_order_details


def get_support_agent():
    llm = get_llm()

    tools = [get_order_details]

    llm_with_tools = llm.bind_tools(tools)

    return llm_with_tools, tools


def run_support_agent(customer_message: str):
    llm, tools = get_support_agent()

    messages = [
        HumanMessage(content=customer_message)
    ]

    response = llm.invoke(messages)

    if response.tool_calls:
        for tool_call in response.tool_calls:
            selected_tool = next(
                tool
                for tool in tools
                if tool.name == tool_call["name"]
            )

            tool_result = selected_tool.invoke(
                tool_call["args"]
            )

            messages.append(response)

            messages.append(
                {
                    "role": "tool",
                    "content": tool_result,
                    "tool_call_id": tool_call["id"],
                }
            )

        response = llm.invoke(messages)

    return response.content
