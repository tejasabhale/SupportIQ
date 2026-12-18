from langchain_core.tools import tool

from backend.app.services.ticket_service import create_ticket


@tool
def create_support_ticket(issue: str) -> str:
    """
    Create a support ticket for a customer.

    Use this tool when a customer reports a problem
    that requires investigation or human support.

    The customer ID is optional. Do not ask for it
    just to create a ticket.
    """

    ticket = create_ticket(issue=issue)

    return (
        f"Support ticket created successfully.\n"
        f"Ticket ID: {ticket['ticket_id']}\n"
        f"Status: {ticket['status']}\n"
        f"Issue: {ticket['issue']}"
    )