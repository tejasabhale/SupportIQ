
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.chat_history import InMemoryChatMessageHistory

from backend.app.llm import get_llm
from backend.app.logger import logger

from backend.app.tools.order_tools import get_order_details
from backend.app.tools.refund_tools import check_refund_eligibility_tool
from backend.app.tools.ticket_tools import create_support_ticket


chat_histories = {}

MAX_ITERATIONS = 5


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

    logger.info("Agent started for session: %s", session_id)

    llm, tools = get_support_agent()

    # Get or create conversation history
    if session_id not in chat_histories:
        chat_histories[session_id] = InMemoryChatMessageHistory()

    history = chat_histories[session_id]

    # Add customer message
    history.add_message(
        HumanMessage(content=customer_message)
    )

    # Execute agent with iteration limit
    for iteration in range(MAX_ITERATIONS):

        logger.info("Invoking LLM")

        response = llm.invoke(history.messages)

        history.add_message(response)

        # Return if no tools are requested
        if not response.tool_calls:
            logger.info(
                "Agent completed for session: %s",
                session_id,
            )
            return response.content

        # Execute requested tools
        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]

            logger.info("Executing tool: %s", tool_name)

            selected_tool = next(
                (
                    tool
                    for tool in tools
                    if tool.name == tool_name
                ),
                None,
            )

            if selected_tool is None:
                tool_result = "Requested tool was not found."

                logger.error(
                    "Tool not found: %s",
                    tool_name,
                )

            else:
                try:
                    tool_result = selected_tool.invoke(
                        tool_call["args"]
                    )

                except Exception:
                    logger.exception(
                        "Tool execution failed: %s",
                        tool_name,
                    )

                    tool_result = (
                        "Tool execution failed. "
                        "Please try again or contact support."
                    )

            # Send tool result back to LLM
            history.add_message(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"],
                )
            )

    logger.error(
        "Agent exceeded maximum iterations for session: %s",
        session_id,
    )

    raise RuntimeError(
        "Agent exceeded the maximum tool execution limit."
    )
