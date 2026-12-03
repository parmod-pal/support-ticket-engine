from pathlib import Path

from ticket_engine.processor import process_tickets


BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "data" / "raw" / "tickets.csv"

OUTPUT_DIR = BASE_DIR / "data" / "processed"

VALID_FILE = OUTPUT_DIR / "valid_tickets.csv"
REJECTED_FILE = OUTPUT_DIR / "rejected_tickets.csv"


def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results = process_tickets(
        input_path=INPUT_FILE,
        valid_output_path=VALID_FILE,
        rejected_output_path=REJECTED_FILE,
    )

    print("\n--- STREAMING PROCESSING SUMMARY ---")

    print("Valid tickets:", results["valid_count"])
    print("Rejected tickets:", results["rejected_count"])

    print("\nOutput files:")
    print(VALID_FILE)
    print(REJECTED_FILE)


if __name__ == "__main__":
    main()