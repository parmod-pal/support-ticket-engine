import csv 
import gc
import time 
import tracemalloc
from pathlib import Path

from ticket_engine.models import Ticket

TOTAL_TICKETS = 100_000
OUTPUT_DIR = Path('data/processed')
OUTPUT_DIR.mkdir(parents=True,exist_ok=True)
def generate_tickets(total:int):
    """Generate synthetic ticket records lazily."""
    for i in range(total):
        yield {
            "ticket_id": f"T{i:06d}",
            "customer_id": f"C{i:06d}",
            "message": "Payment failed",
            "category": "Payment",
        }

def run_list_pipeline(total:int):
    """Create ticket object and retain them in list"""
    tickets = []
    for ticket_data in generate_tickets(total):
        ticket = Ticket(**ticket_data)        
        tickets.append(ticket)
    
    return tickets

def run_streaming_pipeline(total: int, output_path: Path):
    """Create Ticket objects and write them immediately to CSV."""

    fields = [
        "ticket_id",
        "customer_id",
        "message",
        "category",
    ]

    with open(
        output_path,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields,
        )

        writer.writeheader()

        for ticket_data in generate_tickets(total):

            ticket = Ticket(**ticket_data)

            writer.writerow({
                "ticket_id": ticket.ticket_id,
                "customer_id": ticket.customer_id,
                "message": ticket.message,
                "category": ticket.category,
            })
    
    
def measure_memory(func, *args):

    gc.collect()

    tracemalloc.start()

    start_time = time.perf_counter()

    result = func(*args)

    execution_time = time.perf_counter() - start_time

    current, peak = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    return {
        "result": result,
        "current_mb": current / (1024 * 1024),
        "peak_mb": peak / (1024 * 1024),
        "execution_time": execution_time,
    }

def main():
    print(f"Benchmarking {TOTAL_TICKETS:,} tickets\n")
    print("---LIST PIPELINE--")
    list_result = measure_memory(
        run_list_pipeline,
        TOTAL_TICKETS
    )
    print(f"Current memory: {list_result['current_mb']:.2f} MB")
    print(f"Peak memory: {list_result['peak_mb']:.2f} MB")
    print(f"Execution time: {list_result['execution_time']:.2f} seconds")
    
    del list_result
    gc.collect()
    print("\n--- STREAMING PIPELINE ---")

    streaming_result = measure_memory(
        run_streaming_pipeline,
        TOTAL_TICKETS,
        OUTPUT_DIR / "benchmark_tickets.csv",
    )

    print(f"Current memory: {streaming_result['current_mb']:.2f} MB")
    print(f"Peak memory: {streaming_result['peak_mb']:.2f} MB")
    print(f"Execution time: {streaming_result['execution_time']:.2f} seconds")

    print("\nBenchmark completed.")

if __name__ == "__main__":
    main()