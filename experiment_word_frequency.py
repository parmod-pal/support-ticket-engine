import csv 
from pathlib import Path 
from collections import Counter


BASE_DIR = Path(__file__).resolve().parent 

INPUT_FILE = (
    BASE_DIR 
    / "data"
    / "processed"
    / "valid_tickets.csv"
)

word_counts = Counter()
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
        word_counts.update(tokens)
        total_tokens +=len(tokens)

    print("\n--- WORD FREQUENCY ANALYSIS ---")
    print("Total tokens:", total_tokens)
    print("Unique words:", len(word_counts))
    print("\n--- TOP 10 FREQUENT WORDS ---")
    for word, count in word_counts.most_common(10):
        print(f"{word}: {count}") 

