
from ticket_engine.models import Ticket
from ticket_engine.validation import (
    validate_ticket,
    TicketValidationError,
)


test_cases = [
    (
        "Valid ticket",
        Ticket("T101", "C201", "Payment failed", "Payment"),
    ),
    (
        "Integer message",
        Ticket("T102", "C202", 12345, "Payment"),
    ),
    (
        "Empty message",
        Ticket("T103", "C203", "   ", "Payment"),
    ),
    (
        "Invalid category",
        Ticket("T104", "C204", "Payment failed", "Finance"),
    ),
]


for test_name, ticket in test_cases:

    try:
        validate_ticket(ticket)
        print(f"{test_name}: ACCEPTED")

    except TicketValidationError as error:
        print(f"{test_name}: REJECTED - {error}")
