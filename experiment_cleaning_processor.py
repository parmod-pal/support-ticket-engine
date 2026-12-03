from pathlib import Path

from ticket_engine.processor import process_tickets


BASE_DIR = Path(__file__).resolve().parent

TEST_DIR = BASE_DIR / "data" / "processed" / "schema_tests"

results = process_tickets(
    input_path=TEST_DIR / "cleaning_integration.csv",
    valid_output_path=TEST_DIR / "cleaning_valid.csv",
    rejected_output_path=TEST_DIR / "cleaning_rejected.csv",
)

print("Processing summary:", results)

print("\n--- CLEANED OUTPUT ---")

with open(
    TEST_DIR / "cleaning_valid.csv",
    "r",
    encoding="utf-8",
) as file:
    print(file.read())