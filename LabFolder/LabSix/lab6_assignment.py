"""Lab 6 Assignment - data_string: stream records from a large list.

Task: write a generator function data_string that yields records one at a
time from a large list of records, simulating memory-efficient streaming in a
data science pipeline.
"""
import tracemalloc


def data_string(records):
    """Yield records one at a time instead of returning the whole list."""
    for record in records:
        yield record


def parse(stream):
    """Pipeline stage 1: 'id=3,value=6' -> (3, 6)."""
    for line in stream:
        id_part, value_part = line.split(",")
        yield int(id_part.split("=")[1]), int(value_part.split("=")[1])


def keep_even_ids(stream):
    """Pipeline stage 2: filter records lazily."""
    for rec_id, value in stream:
        if rec_id % 2 == 0:
            yield rec_id, value


def peak_memory(func):
    """Return peak memory (bytes) allocated while func runs."""
    tracemalloc.start()
    func()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


if __name__ == "__main__":
    N = 200_000
    records = [f"id={i},value={i * 2}" for i in range(N)]

    # --- Part A: basic streaming ---
    stream = data_string(records)
    print(next(stream))     # id=0,value=0
    print(next(stream))     # id=1,value=2

    # --- Part B: chained pipeline ---
    pipeline = keep_even_ids(parse(data_string(records)))
    total = sum(value for _, value in pipeline)
    print("Sum of values for even ids:", total)

    # --- Part C: memory comparison (eager list vs lazy generator) ---
    eager = peak_memory(lambda: sum(len(r) for r in [r.upper() for r in records]))
    lazy = peak_memory(lambda: sum(len(r.upper()) for r in records))
    print(f"Peak memory  eager list: {eager / 1024:,.0f} KB")
    print(f"Peak memory  generator : {lazy / 1024:,.0f} KB")

    # --- Self-check ---
    assert list(data_string(["a", "b"])) == ["a", "b"]
    assert total == sum(i * 2 for i in range(0, N, 2))
    print("All checks passed.")
