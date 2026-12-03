from pathlib import Path

from ticket_engine.ingestion import read_tickets


BASE_DIR = Path(__file__).resolve().parent

file_path = (
    BASE_DIR
    / "data"
    / "processed"
    / "schema_tests"
    / "malformed_rows.csv"
)


for result in read_tickets(file_path):

    if result["error"] is not None:
        print(
            f"Rejected row {result['row_number']}: "
            f"{result['error']}"
        )
    else:
        print(
            f"Accepted row {result['row_number']}: "
            f"{result['ticket']}"
        )