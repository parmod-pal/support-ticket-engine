
import csv
from pathlib import Path

from ticket_engine.ingestion import (
    read_tickets,
    TicketSchemaError,
)


BASE_DIR = Path(__file__).resolve().parent
TEST_DIR = BASE_DIR / "data" / "processed" / "schema_tests"

TEST_DIR.mkdir(parents=True, exist_ok=True)


def create_csv(file_path, headers, rows):

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(headers)
        writer.writerows(rows)


def test_schema(test_name, headers):

    file_path = TEST_DIR / f"{test_name}.csv"

    create_csv(
        file_path,
        headers,
        [["T101", "C201", "Payment failed", "Payment"]],
    )

    try:
        tickets = list(read_tickets(file_path))

        print(f"{test_name}: ACCEPTED")
        print("Records:", len(tickets))

    except TicketSchemaError as error:
        print(f"{test_name}: REJECTED - {error}")


def main():

    test_schema(
        "valid_schema",
        ["ticket_id", "customer_id", "message", "category"],
    )

    test_schema(
        "missing_category",
        ["ticket_id", "customer_id", "message"],
    )

    test_schema(
        "extra_column",
        ["ticket_id", "customer_id", "message", "category", "priority"],
    )

    test_schema(
        "renamed_category",
        ["ticket_id", "customer_id", "message", "ticket_category"],
    )


if __name__ == "__main__":
    main()
