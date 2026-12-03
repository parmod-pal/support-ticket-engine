import csv
import time
import tracemalloc

from pathlib import Path

from ticket_engine.processor import process_tickets


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

INPUT_FILE = OUTPUT_DIR / "benchmark_tickets.csv"
VALID_FILE = OUTPUT_DIR / "benchmark_valid.csv"
REJECTED_FILE = OUTPUT_DIR / "benchmark_rejected.csv"

TOTAL_TICKETS = 100_000


# STEP 1: Generate synthetic CSV data.
# Dataset generation is excluded from profiling.

with open(
    INPUT_FILE,
    "w",
    newline="",
    encoding="utf-8",
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "ticket_id",
        "customer_id",
        "message",
        "category",
    ])

    for i in range(1, TOTAL_TICKETS + 1):

        writer.writerow([
            f"T{i:06}",
            f"C{i:06}",
            "<p>MY PAYMENT failed &amp; Please Help</p>",
            "Payment",
        ])


# STEP 2: Start profiling.

tracemalloc.start()

start_time = time.perf_counter()

results = process_tickets(
    input_path=INPUT_FILE,
    valid_output_path=VALID_FILE,
    rejected_output_path=REJECTED_FILE,
)

end_time = time.perf_counter()

current_memory, peak_memory = tracemalloc.get_traced_memory()

tracemalloc.stop()


# STEP 3: Display benchmark results.

execution_time = end_time - start_time

print("\n--- LARGE DATASET PERFORMANCE REPORT ---")

print("Total tickets:", TOTAL_TICKETS)
print("Valid tickets:", results["valid_count"])
print("Rejected tickets:", results["rejected_count"])

print(f"Execution time: {execution_time:.4f} seconds")

print(f"Current memory: {current_memory / 1024:.2f} KB")

print(f"Peak memory: {peak_memory / 1024:.2f} KB")

print(
    f"Average processing time per ticket: "
    f"{(execution_time / TOTAL_TICKETS) * 1000:.4f} ms"
)