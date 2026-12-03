import csv 
from pathlib import Path 
from collections import Counter 


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = (
    BASE_DIR
    / 'data'
    / 'processed'
    / 'valid_tickets.csv'
    )

# Common words we want to examine
STOP_WORDS = {
    "my",
    "is",
    "i",
    "a",
    "the",
    "was",
    "where",
    "has",
    "want",
    "please",
}
all_word_counts = Counter()
filtered_word_counts = Counter()

with open(INPUT_FILE,"r",encoding="utf-8",newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        tokens = row['message'].split()
        all_word_counts.update(tokens)
        filtered_tokens =[
            word
            for word in tokens
            if word not in STOP_WORDS
        ]
        filtered_word_counts.update(filtered_tokens)

print("\n--- ORIGINAL WORD FREQUENCY ---")
for word, count in all_word_counts.most_common():
    print(f"{word}: {count}")


print("\n--- FILTERED WORD FREQUENCY ---")
for word, count in filtered_word_counts.most_common():
    print(f"{word}: {count}")


print("\n--- COMPARISON ---")
print("Original total tokens:", sum(all_word_counts.values()))
print("Filtered total tokens:", sum(filtered_word_counts.values()))
print("Original vocabulary:", len(all_word_counts))
print("Filtered vocabulary:", len(filtered_word_counts))