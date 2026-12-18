TICKETS = []


def create_ticket(
    issue: str,
    customer_id: str = "GUEST",
) -> dict:

    ticket = {
        "ticket_id": f"TICKET{len(TICKETS) + 1:03d}",
        "customer_id": customer_id,
        "issue": issue,
        "status": "Open",
    }

    TICKETS.append(ticket)

    return ticket