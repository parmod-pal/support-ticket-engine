
import tracemalloc


def create_data():
    tickets = []

    for i in range(100_000):
        ticket = {
            "ticket_id": f"T{i:06d}",
            "customer_id": f"C{i:06d}",
            "message": "Payment failed",
            "category": "Payment",
        }

        tickets.append(ticket)

    return tickets


tracemalloc.start()

snapshot_before = tracemalloc.take_snapshot()

tickets = create_data()

snapshot_after = tracemalloc.take_snapshot()

stats = snapshot_after.compare_to(
    snapshot_before,
    "lineno"
)

print("\n--- TOP 10 MEMORY ALLOCATIONS ---")

for stat in stats[:10]:
    print(stat)

tracemalloc.stop()
