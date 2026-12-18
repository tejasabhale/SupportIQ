
ORDERS = {
    "ORD001": {
        "customer": "Rahul",
        "status": "Shipped",
        "product": "Laptop",
        "estimated_delivery": "2026-12-20",
        "delivery_date": None,
    },
    "ORD002": {
        "customer": "Amit",
        "status": "Delivered",
        "product": "Headphones",
        "estimated_delivery": "2026-12-15",
        "delivery_date": "2026-12-15",
    },
}


def get_order_by_id(order_id: str):
    return ORDERS.get(order_id)


def check_refund_eligibility(order_id: str):
    from datetime import date

    order = get_order_by_id(order_id)

    if not order:
        return {
            "eligible": False,
            "reason": "Order not found.",
        }

    if order["status"] != "Delivered":
        return {
            "eligible": False,
            "reason": "Refunds are available only for delivered orders.",
        }

    delivery_date = date.fromisoformat(
        order["delivery_date"]
    )

    days_since_delivery = (
        date.today() - delivery_date
    ).days

    if days_since_delivery < 0:
        return {
            "eligible": False,
            "reason": "Invalid delivery date.",
        }

    if days_since_delivery > 7:
        return {
            "eligible": False,
            "reason": "The 7-day refund window has expired.",
        }

    return {
        "eligible": True,
        "reason": "Order is within the 7-day refund window.",
    }
