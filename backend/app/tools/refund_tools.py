from langchain_core.tools import tool

from backend.app.services.refund_service import (
    check_refund_eligibility,
)


@tool
def check_refund_eligibility_tool(order_id: str) -> str:
    """
    Check whether an order is eligible for a refund.
    Use this tool when a customer asks about refund eligibility.
    This tool only checks eligibility; it does not issue a refund.
    """

    result = check_refund_eligibility(order_id)

    if result["eligible"]:
        return f"Refund eligible. {result['reason']}"

    return f"Refund not eligible. {result['reason']}"