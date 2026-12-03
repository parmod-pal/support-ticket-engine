import csv 
from pathlib import Path 

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = (
    BASE_DIR
    / 'data'
    / 'processed'
    / 'valid_tickets.csv'
    )

all_tokens = []
total_tokens = 0

with open(INPUT_FILE,"r",encoding="utf-8",newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        tokens = row['message'].split()
        all_tokens.extend(tokens)
        total_tokens +=len(tokens)
    
vocabulary = set(all_tokens)

print("\n--- VOCABULARY ANALYSIS ---")

print("Total tokens:", total_tokens)
print("Vocabulary size:", len(vocabulary))

print("\n--- UNIQUE WORDS ---")

for word in sorted(vocabulary):
    print(word)