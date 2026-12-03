from dataclasses import dataclass

@dataclass(frozen=True,slots=True)
class Ticket:
    ticket_id:str
    customer_id:str 
    message:str 
    category:str