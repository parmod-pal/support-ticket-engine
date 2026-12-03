from ticket_engine.models import Ticket
from ticket_engine.cleaning import clean_ticket


# Create an original Ticket.
ticket = Ticket(
    ticket_id="T101",
    customer_id="C201",
    message="  <p>MY PAYMENT failed &amp; Please Help</p>  ",
    category="Payment",
)

# Clean the Ticket.
cleaned_ticket = clean_ticket(ticket)


print("--- ORIGINAL TICKET ---")
print(ticket)

print("\n--- CLEANED TICKET ---")
print(cleaned_ticket)

print("\n--- VERIFICATION ---")

print("Same object:", ticket is cleaned_ticket)

print("Original message:", repr(ticket.message))

print("Cleaned message:", repr(cleaned_ticket.message))

print("Ticket ID preserved:", ticket.ticket_id == cleaned_ticket.ticket_id)

print("Customer ID preserved:", ticket.customer_id == cleaned_ticket.customer_id)

print("Category preserved:", ticket.category == cleaned_ticket.category)