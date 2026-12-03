from ticket_engine.models import Ticket 
from ticket_engine.validation import (
    TicketValidationError,
    validate_ticket
)
valid_ticket = Ticket(
    ticket_id="T001",
    customer_id="C101",
    message="My payment failed",
    category="Payment"
)

invalid_ticket = Ticket(
    ticket_id="T002",
    customer_id="C102",
    message="   ",
    category="Payment"
)


# Test 1: Valid ticket
try:
    result = validate_ticket(valid_ticket)
    print("Valid ticket:", result.ticket_id)

except TicketValidationError as error:
    print("Validation failed:", error)

# Test 2: Invalid ticket
try:
    result = validate_ticket(invalid_ticket)
    print("Valid ticket:", result.ticket_id)

except TicketValidationError as error:
    print("Validation failed:", error)