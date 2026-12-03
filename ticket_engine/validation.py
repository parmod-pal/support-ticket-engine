
from ticket_engine.models import Ticket


VALID_CATEGORIES = frozenset({
    "Payment",
    "Delivery",
    "Refund",
    "Technical"
})


class TicketValidationError(ValueError):
    """Raised when a ticket violates validation rules."""


def validate_ticket(ticket: Ticket) -> Ticket:
    """
    Validate a support ticket.

    Returns:
        The original ticket if validation succeeds.

    Raises:
        TypeError: If the input is not a Ticket object.
        TicketValidationError: If ticket fields are invalid.
    """

    if not isinstance(ticket, Ticket):
        raise TypeError("Expected a Ticket object")

    expected_types = {
        "ticket_id": str,
        "customer_id": str,
        "message": str,
        "category": str,
    }

    # Step 1: Validate runtime field types.
    for field_name, expected_type in expected_types.items():

        value = getattr(ticket, field_name)

        if not isinstance(value, expected_type):
            raise TicketValidationError(
                f"{field_name} must be a string"
            )

    # Step 2: Validate business rules.
    if not ticket.ticket_id.strip():
        raise TicketValidationError("Ticket ID cannot be empty")

    if not ticket.customer_id.strip():
        raise TicketValidationError("Customer ID cannot be empty")

    if not ticket.message.strip():
        raise TicketValidationError("Ticket message cannot be empty")

    if ticket.category not in VALID_CATEGORIES:
        raise TicketValidationError(
            f"Unsupported category: {ticket.category}"
        )

    return ticket
