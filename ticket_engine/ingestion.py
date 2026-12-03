import csv 
from pathlib import Path
from collections.abc import Iterator
from typing import TypedDict

REQUIRED_FIELDS = {
    "ticket_id",
    "customer_id",
    "message",
    "category"
}

class TicketSchemaError(ValueError):
    """Raised when CSV schema is invalid"""

class TicketStructureError(ValueError):
    """Raised when a CSV record has an invalid structure."""

class IngestionResult(TypedDict):
    row_number:int
    ticket:dict[str,str] | None 
    raw_data: dict | None
    error:str | None


def read_tickets(file_path: str | Path) -> Iterator[IngestionResult]:
    """
    Read CSV records incrementally and return one outcome per record.
    """

    with open(file_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        actual_fields = set(reader.fieldnames or [])
        missing_fields = REQUIRED_FIELDS - actual_fields

        if missing_fields:
            raise TicketSchemaError(
                f"Missing required CSV columns: {sorted(missing_fields)}"
            )

        for row_number, row in enumerate(reader, start=2):

            # Detect extra values.
            if None in row:
                yield {
                    "row_number": row_number,
                    "ticket": None,
                    "raw_data": row,
                    "error": "Row contains extra values",
                }
                continue

            # Detect missing values.
            missing_values = [
                field
                for field in REQUIRED_FIELDS
                if row.get(field) is None
            ]

            if missing_values:
                yield {
                    "row_number": row_number,
                    "ticket": None,
                    "raw_data": row,
                    "error": (
                        f"Missing values: {sorted(missing_values)}"
                    ),
                }
                continue

            # Valid record.
            yield {
                "row_number": row_number,
                "ticket": row,
                "raw_data": row,
                "error": None,
            }

                 