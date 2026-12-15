import argparse
import time

from algorithms import binary_search


def linear_search(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


def index_search(items, target):
    try:
        return items.index(target)
    except ValueError:
        return -1


def benchmark(size, runs):
    items = list(range(size))
    targets = [0, size // 4, size // 2, size - 1, -1]
    searches = (
        ("binary_search", binary_search),
        ("linear_search", linear_search),
        ("list.index", index_search),
    )
    print(f"Searching {len(targets)} targets in {size:,} sorted items, {runs} runs")
    for name, search in searches:
        started = time.perf_counter()
        for _ in range(runs):
            for target in targets:
                search(items, target)
        elapsed = time.perf_counter() - started
        print(f"{name:<15} {elapsed:.6f} seconds")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare parcel search timings")
    parser.add_argument("--size", type=int, default=1_000_000)
    parser.add_argument("--runs", type=int, default=3)
    arguments = parser.parse_args()
    benchmark(arguments.size, arguments.runs)
