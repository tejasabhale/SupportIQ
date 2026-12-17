
from langchain_core.tools import tool


# Temporary order data for learning
ORDERS = {
    "ORD001": {
        "customer": "Rahul",
        "status": "Shipped",
        "product": "Laptop",
        "estimated_delivery": "2026-12-20",
    },
    "ORD002": {
        "customer": "Amit",
        "status": "Delivered",
        "product": "Headphones",
        "estimated_delivery": "2026-12-15",
    },
}


@tool
def get_order_details(order_id: str) -> str:
    """
    Get order details using an order ID.
    Use this tool when a customer asks about their order status.
    """

    order = ORDERS.get(order_id)

    if not order:
        return f"No order found with ID {order_id}."

    return (
        f"Order ID: {order_id}\n"
        f"Customer: {order['customer']}\n"
        f"Product: {order['product']}\n"
        f"Status: {order['status']}\n"
        f"Estimated Delivery: {order['estimated_delivery']}"
    )
