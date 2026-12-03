
import html
import re
from dataclasses import replace 
from ticket_engine.models import Ticket


def is_missing_value(value: object) -> bool:
    """
    Determine whether a value represents missing data.

    Policy:
    - None is missing.
    - Empty strings are missing.
    - Whitespace-only strings are missing.
    - Other values are not interpreted as missing.
    """

    if value is None:
        return True

    if isinstance(value, str) and not value.strip():
        return True

    return False


def normalize_text(text: str) -> str:
    """
    Normalize text by trimming whitespace,
    converting to lowercase, and collapsing
    consecutive whitespace.
    """

    if not isinstance(text, str):
        raise TypeError(
            f"Expected text to be a string, "
            f"received {type(text).__name__}"
        )

    text = text.strip()
    text = text.lower()
    text = " ".join(text.split())

    return text


def decode_html_entities(text: str) -> str:
    """
    Decode HTML entities into their corresponding characters.
    """

    if not isinstance(text, str):
        raise TypeError(
            f"Expected text to be a string, "
            f"received {type(text).__name__}"
        )

    return html.unescape(text)


def remove_html_tags(text: str) -> str:
    """
    Remove simple HTML tags while preserving text boundaries.

    This implementation is intended for controlled HTML fragments,
    not arbitrary HTML documents.
    """

    if not isinstance(text, str):
        raise TypeError(
            f"Expected text to be a string, "
            f"received {type(text).__name__}"
        )
    
    text = re.sub(
        r"<\s*(br|/p|/div|/li)\b[^>]*>",
        " ",
        text,
        flags=re.IGNORECASE,
    )

    return re.sub(r"<[^>]+>", "", text)

def remove_consecutive_duplicate_lines(text:str)->str:
    """
    Remove exact consecutive duplicate lines.

    Non-consecutive repetitions are preserved.
    Original line order and content are preserved.
    """
    
    if not isinstance(text,str):
        raise TypeError(
            f"Text must be string"
            f"received{type(text).__name__}"
            )
    
    lines = text.splitlines()
    cleaned_lines = []
    previous_line = None
    
    for line in lines:
        if line == previous_line:
            continue 
    
        cleaned_lines.append(line)
        previous_line = line 
    
    return "\n".join(cleaned_lines)


def clean_ticket(ticket:Ticket)->Ticket:
    """
    Clean validated ticket and return new Ticket 
    Only the message field will transformed
    Original ticket will remain unchanged
    """    
    
    #Step 1 Decode the html entities 
    message = decode_html_entities(ticket.message)
    
    #Step 2 Remove html tags 
    message = remove_html_tags(message)
    
    #Step 3 normalize whitespace and letter case 
    message = normalize_text(message)
    
    #Step 4 create new immutable object 
    cleaned_ticket = replace(
        ticket, 
        message=message
    )
    
    return cleaned_ticket
    
    
    
    
