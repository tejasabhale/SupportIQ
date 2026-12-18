
from backend.app.services.ticket_service import create_ticket


def test_ticket_creation():
    ticket = create_ticket(
        issue="Payment deducted twice."
    )

    assert ticket["ticket_id"].startswith("TICKET")
    assert ticket["customer_id"] == "GUEST"
    assert ticket["issue"] == "Payment deducted twice."
    assert ticket["status"] == "Open"


def test_ticket_with_customer_id():
    ticket = create_ticket(
        issue="Damaged product received.",
        customer_id="CUST001",
    )

    assert ticket["customer_id"] == "CUST001"
    assert ticket["issue"] == "Damaged product received."


def test_unique_ticket_ids():
    first_ticket = create_ticket(
        issue="First issue"
    )

    second_ticket = create_ticket(
        issue="Second issue"
    )

    assert first_ticket["ticket_id"] != second_ticket["ticket_id"]
