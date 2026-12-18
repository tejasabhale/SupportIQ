
from backend.app.services.order_service import get_order_by_id


def check_refund_eligibility(order_id: str) -> dict:
    order = get_order_by_id(order_id)

    if not order:
        return {
            "eligible": False,
            "reason": "Order not found.",
        }

    if order["status"] != "Delivered":
        return {
            "eligible": False,
            "reason": "Only delivered orders can be refunded.",
        }

    if order["refund_requested"]:
        return {
            "eligible": False,
            "reason": "A refund has already been requested.",
        }

    if order["days_since_delivery"] > 7:
        return {
            "eligible": False,
            "reason": "The refund window of 7 days has expired.",
        }

    return {
        "eligible": True,
        "reason": "Order is within the 7-day refund window.",
    }
