# Lab 6 - Generators and Streaming Data

## What is a generator?

A generator is a function that produces values **lazily**, one at a time. It
uses `yield` instead of `return`. Each time the next value is requested, the
function runs until it hits `yield`, hands the value back, and **pauses with
its local state intact**. The next request resumes it where it stopped.

```python
def count_up(n):
    for i in range(n):
        yield i

gen = count_up(3)
next(gen)   # 0
next(gen)   # 1
```

## How generators differ from other approaches

| | Regular function (`return`) | List / list comprehension | Generator (`yield`) |
|---|---|---|---|
| Output | One value, then it ends | Whole collection in memory | One value at a time, on demand |
| Memory | Small | Grows with data size | Roughly constant |
| State between calls | Lost | n/a | Kept (paused, then resumed) |
| Reusable | Yes | Yes | **No**, exhausted after one pass |
| `len()` / indexing | n/a | Yes | No |

- Every generator is an iterator, but `yield` saves you from writing a class
  with `__iter__` and `__next__`.
- A generator expression `(x*x for x in data)` is the one-line form. A list
  comprehension `[x*x for x in data]` builds the whole list.

## When not to use one

- You need to loop over the data more than once.
- You need `len()`, indexing or slicing.
- The data is small and a list is simpler.

## Files

| File | Purpose |
|------|---------|
| `generators_basics.py` | `yield`, exhaustion, generator expressions, infinite generators, `yield from`, `send()`, chunking |
| `lab6_assignment.py` | The assignment: `data_string` plus a small streaming pipeline |

## Assignment

**Question:** Explain Python generators and how they differ from other
approaches. Write a generator function `data_string` that yields records one at
a time from a large list of records, simulating memory-efficient data
streaming in a data science pipeline.

**Solution:**

```python
def data_string(records):
    for record in records:
        yield record
```

**Pipeline extension:** stages are chained so only one record is in flight at a
time.

```python
pipeline = keep_even_ids(parse(data_string(records)))
total = sum(value for _, value in pipeline)
```

**Real-world link:** `pd.read_csv("big.csv", chunksize=10_000)` returns an
iterator of DataFrame chunks, and file objects yield one line at a time. Both
use the same lazy idea.

## Run it

```powershell
python LabFolder/LabSix/generators_basics.py
python LabFolder/LabSix/lab6_assignment.py
```
