import csv 
from pathlib import Path 
from statistics import mean,median

BASE_DIR = Path(__file__).resolve().parent 

INPUT_FILE = (
    BASE_DIR 
    /"data"
    /"processed"
    /"valid_tickets.csv"
)

message_lengths = []

with open(INPUT_FILE,"r",encoding="utf-8",newline="") as file:
    
    reader = csv.DictReader(file)

    for row in reader:
        message = row['message']
        message_lengths.append(len(message))


    if not message_lengths:
        print("No valid messages found")

    else:
        print("\n--- MESSAGE LENGTH STATISTICS ---")
        print("Total messages:", len(message_lengths))
        print("Minimum:", min(message_lengths))
        print("Maximum:", max(message_lengths))
        print("Mean:", round(mean(message_lengths), 2))
        print("Median:", median(message_lengths))