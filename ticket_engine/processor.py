
import csv
from pathlib import Path

from ticket_engine.ingestion import read_tickets
from ticket_engine.models import Ticket
from ticket_engine.validation import (
    validate_ticket,
    TicketValidationError,
)
from ticket_engine.cleaning import clean_ticket


def process_tickets(
    input_path: Path,
    valid_output_path: Path,
    rejected_output_path: Path,
) -> dict[str, int]:

    valid_count = 0
    rejected_count = 0

    valid_fields = [
        "ticket_id",
        "customer_id",
        "message",
        "category",
    ]

    rejected_fields = valid_fields + [
        "row_number",
        "rejection_reason",
    ]

    with (
        open(valid_output_path, "w", newline="", encoding="utf-8") as valid_file,
        open(rejected_output_path, "w", newline="", encoding="utf-8") as rejected_file,
    ):

        valid_writer = csv.DictWriter(
            valid_file,
            fieldnames=valid_fields,
        )

        rejected_writer = csv.DictWriter(
            rejected_file,
            fieldnames=rejected_fields,
        )

        valid_writer.writeheader()
        rejected_writer.writeheader()

        for result in read_tickets(input_path):

            # Step 1: Handle structural rejection.
            if result["error"] is not None:

                raw_data = result["raw_data"] or {}

                # Keep only fields supported by the rejection CSV.
                rejected_data = {
                    key: value
                    for key, value in raw_data.items()
                    if key in valid_fields
                }

                rejected_writer.writerow({
                    **rejected_data,
                    "row_number": result["row_number"],
                    "rejection_reason": result["error"],
                })

                rejected_count += 1
                continue

            # Step 2: Construct the domain object.
            ticket_data = result["ticket"]

            ticket = Ticket(
                ticket_id=ticket_data["ticket_id"],
                customer_id=ticket_data["customer_id"],
                message=ticket_data["message"],
                category=ticket_data["category"],
            )

            # Step 3: Perform business validation.
            try:
                validate_ticket(ticket)
                cleaned_ticket = clean_ticket(ticket)

                valid_writer.writerow({
                    "ticket_id": cleaned_ticket.ticket_id,
                    "customer_id": cleaned_ticket.customer_id,
                    "message": cleaned_ticket.message,
                    "category": cleaned_ticket.category,
                })

                valid_count += 1

            except TicketValidationError as error:

                rejected_writer.writerow({
                    "ticket_id": ticket.ticket_id,
                    "customer_id": ticket.customer_id,
                    "message": ticket.message,
                    "category": ticket.category,
                    "row_number": result["row_number"],
                    "rejection_reason": str(error),
                })

                rejected_count += 1

    return {
        "valid_count": valid_count,
        "rejected_count": rejected_count,
    }
