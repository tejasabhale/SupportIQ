
from backend.app.tools.order_tools import get_order_details
from backend.app.tools.refund_tools import check_refund_eligibility_tool
from backend.app.tools.ticket_tools import create_support_ticket


def test_order_details_tool():
    result = get_order_details.invoke(
        {"order_id": "ORD002"}
    )

    assert "Headphones" in result
    assert "Delivered" in result


def test_refund_eligibility_tool():
    result = check_refund_eligibility_tool.invoke(
        {"order_id": "ORD002"}
    )

    assert "Refund eligible" in result


def test_ticket_creation_tool():
    result = create_support_ticket.invoke(
        {"issue": "Payment deducted twice."}
    )

    assert "Support ticket created successfully" in result
    assert "TICKET" in result
