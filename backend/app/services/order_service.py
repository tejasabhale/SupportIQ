
ORDERS = {
    "ORD001": {
        "customer": "Rahul",
        "status": "Shipped",
        "product": "Laptop",
        "estimated_delivery": "2026-12-20",
        "days_since_delivery": None,
        "refund_requested": False,
    },
    "ORD002": {
        "customer": "Amit",
        "status": "Delivered",
        "product": "Headphones",
        "estimated_delivery": "2026-12-15",
        "days_since_delivery": 3,
        "refund_requested": False,
    },
}


def get_order_by_id(order_id: str):
    return ORDERS.get(order_id)
