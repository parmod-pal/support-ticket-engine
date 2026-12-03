
from pathlib import Path

from ticket_engine.processor import process_tickets


BASE_DIR = Path(__file__).resolve().parent

TEST_DIR = (
    BASE_DIR
    / "data"
    / "processed"
    / "schema_tests"
)

INPUT_FILE = TEST_DIR / "malformed_rows.csv"

VALID_FILE = TEST_DIR / "experiment_valid.csv"
REJECTED_FILE = TEST_DIR / "experiment_rejected.csv"


results = process_tickets(
    input_path=INPUT_FILE,
    valid_output_path=VALID_FILE,
    rejected_output_path=REJECTED_FILE,
)

print("Processing summary:", results)

print("\n--- VALID RECORDS ---")

with open(VALID_FILE, "r", encoding="utf-8") as file:
    print(file.read())

print("--- REJECTED RECORDS ---")

with open(REJECTED_FILE, "r", encoding="utf-8") as file:
    print(file.read())
