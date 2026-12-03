from dataclasses import replace 
from ticket_engine.models import Ticket 


ticket = Ticket(
    ticket_id="T001",
    customer_id="C101",
    message="  MY PAYMENT Failed  ",
    category="Payment"
)

#Create new Object with cleaned message 
cleaned_ticket = replace(
    ticket,
    message = ticket.message.strip().lower()
)

print("Original:", ticket.message)
print("Cleaned:", cleaned_ticket.message)

print("Same object:", ticket is cleaned_ticket)
print("Original unchanged:", ticket.message == "  MY PAYMENT Failed  ")