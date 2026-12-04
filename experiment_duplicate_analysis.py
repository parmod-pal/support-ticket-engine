import csv 
from pathlib import Path 
from collections import Counter 

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = (
    BASE_DIR
    /"data"
    /"processed"
    /"valid_tickets.csv"
)

with open(
    INPUT_FILE,
    "r",
    encoding="utf-8",
    newline=""
) as file:

    messages = Counter()
    total_tickets = 0

    reader = csv.DictReader(file)

    for row in reader:
        total_tickets +=1
        messages[row['message']] +=1


    duplicate_messages = {
        message:count
        for message,count in messages.items()
        if count > 1
    }

    print("\n--- DUPLICATE MESSAGE ANALYSIS ---")
    print("Total tickets:", total_tickets)
    print("Unique messages:", len(messages))
    print("Duplicate message groups:", len(duplicate_messages))
    print("\n--- DUPLICATE DETAILS ---")
    if duplicate_messages:
        for message, count in duplicate_messages.items():
            print(f"{message!r}: {count} occurrences")
        else:
            print("No duplicate messages found.")
