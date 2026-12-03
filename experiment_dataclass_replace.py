
from dataclasses import replace

from ticket_engine.models import Ticket
from ticket_engine.cleaning import normalize_text


# Step 1: Create the original Ticket.
ticket = Ticket(
    ticket_id="T101",
    customer_id="C201",
    message="   MY PAYMENT FAILED   ",
    category="Payment",
)


# Step 2: Normalize the original message.
cleaned_message = normalize_text(ticket.message)


# Step 3: Create a new Ticket with the cleaned message.
cleaned_ticket = replace(
    ticket,
    message=cleaned_message,
)


# Step 4: Inspect both objects.
print("Original message:", repr(ticket.message))
print("Cleaned message:", repr(cleaned_ticket.message))

print("\nOriginal ticket:", ticket)
print("Cleaned ticket:", cleaned_ticket)


# Step 5: Compare object identity.
print("\nSame object:", ticket is cleaned_ticket)
print("Same ticket ID:", ticket.ticket_id == cleaned_ticket.ticket_id)
