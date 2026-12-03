
from sys import getsizeof
from ticket_engine.models import Ticket


ticket = Ticket(
    ticket_id="T001",
    customer_id="C101",
    message="My payment failed",
    category="Payment"
)

# Experiment 1: Read attributes
print(ticket.message)

# Experiment 2: Attempt modification
try:
    ticket.message = "Payment failed"
except Exception as error:
    print(type(error).__name__)

# Experiment 3: Attempt dynamic attribute
try:
    ticket.priority = "High"
except Exception as error:
    print(type(error).__name__)

# Experiment 4: Inspect object
print("Object size:", getsizeof(ticket), "bytes")

# Experiment 5: Inspect instance dictionary
print("Has __dict__:", hasattr(ticket, "__dict__"))
