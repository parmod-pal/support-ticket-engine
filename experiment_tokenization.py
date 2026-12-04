import csv 
from pathlib import Path 


BASE_DIR = Path(__file__).resolve().parent 

INPUT_FILE = (
    BASE_DIR 
    / "data"
    / "processed"
    / "valid_tickets.csv"
)

total_tokens = 0

with open(
    INPUT_FILE,
    "r",
    encoding="utf-8",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:
        message = row['message']
        tokens = message.split()
        total_tokens += len(tokens)

        print("\nOriginal message:", message)
        print("Tokens:", tokens)
        print("Token count:", len(tokens))


    print("\n--- TOKENIZATION SUMMARY ---")
    print("Total tokens:", total_tokens)