
import tracemalloc


tracemalloc.start()

data = [i for i in range(100_000)]

current, peak = tracemalloc.get_traced_memory()

print(f"Current memory: {current / 1024:.2f} KB")
print(f"Peak memory: {peak / 1024:.2f} KB")

del data

current_after_delete, peak_after_delete = (
    tracemalloc.get_traced_memory()
)

print("\nAfter deleting list:")
print(f"Current memory: {current_after_delete / 1024:.2f} KB")
print(f"Peak memory: {peak_after_delete / 1024:.2f} KB")

tracemalloc.stop()
