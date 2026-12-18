from langchain_core.tools import tool

from backend.app.services.order_service import get_order_by_id


@tool
def get_order_details(order_id: str) -> str:
    """
    Get order details using an order ID.
    Use this tool when a customer asks about their order status.
    """

    order = get_order_by_id(order_id)

    if not order:
        return f"No order found with ID {order_id}."

    return (
        f"Order ID: {order_id}\n"
        f"Customer: {order['customer']}\n"
        f"Product: {order['product']}\n"
        f"Status: {order['status']}\n"
        f"Estimated Delivery: {order['estimated_delivery']}"
    )
