import time
import tracemalloc

from pathlib import Path

from ticket_engine.processor import process_tickets


BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "data" / "raw" / "tickets.csv"

OUTPUT_DIR = BASE_DIR / "data" / "processed"

VALID_FILE = OUTPUT_DIR / "profile_valid.csv"
REJECTED_FILE = OUTPUT_DIR / "profile_rejected.csv"


# Start memory tracking.
tracemalloc.start()

# Start execution timer.
start_time = time.perf_counter()

results = process_tickets(
    input_path=INPUT_FILE,
    valid_output_path=VALID_FILE,
    rejected_output_path=REJECTED_FILE,
)

# Stop execution timer.
end_time = time.perf_counter()

# Read memory measurements.
current_memory, peak_memory = tracemalloc.get_traced_memory()

tracemalloc.stop()


execution_time = end_time - start_time

print("\n--- PERFORMANCE REPORT ---")

print("Valid tickets:", results["valid_count"])
print("Rejected tickets:", results["rejected_count"])

print(f"Execution time: {execution_time:.6f} seconds")

print(
    f"Current memory: {current_memory / 1024:.2f} KB"
)

print(
    f"Peak memory: {peak_memory / 1024:.2f} KB"
)