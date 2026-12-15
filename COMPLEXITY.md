# Complexity Notes

## `binary_search(items, target)`

- Time: `O(log n)` because the search interval halves on every iteration.
- Space: `O(1)` because only `low`, `high` and `mid` are stored.
- The input must already be sorted. The function returns the matching index or `-1`.
- It uses no `sorted()`, `.sort()` or `.index()`.

## `merge_sort(items, key=None)`

- Time: `O(n log n)` in the best, average and worst cases.
- Space: `O(n)` for the copied halves and merged lists.
- The original list is never modified; a new list is returned.
- Sorting is stable: when two keys are equal, the item from the left half is appended first.
- An optional `key` function allows sorting parcel records by weight, ID or any other field.

## `find_duplicates(items)`

- Time: `O(n)` average case; each ID is looked up in hash sets.
- Space: `O(n)` for the `seen` and `repeated` sets and the result list.
- Each repeated ID is returned once, in the order in which its duplicate first appears.

## `top_k_heaviest(parcels, k, key=None)`

- Time: `O(n log k)` because a bounded min-heap of size `k` is maintained.
- Space: `O(k)` for the heap.
- `heapq.nlargest` keeps a bounded heap internally, returns heaviest parcels first and is stable for equal weights.
- `k <= 0` returns an empty list.

## `build_graph(roads)`

- Time: `O(r)`, where `r` is the number of road records.
- Space: `O(V + E)` for the adjacency lists; each road is stored in both directions.
- Town names are trimmed, distances become floats and negative distances raise `ValueError`.

## `shortest_route(graph, start, end)`

- Time: `O((V + E) log V)` using Dijkstra's algorithm with `heapq`.
- Space: `O(V + E)` for distances, previous-town links, visited towns and the priority queue.
- Returns `(path, distance)` when a route exists and `None` when towns are disconnected.
- `start == end` returns `([start], 0)`.

## Timing benchmark

Run:

```powershell
python bench.py --size 1000000 --runs 3
```

Sample result on this machine:

```text
Searching 5 targets in 1,000,000 sorted items, 3 runs
binary_search   0.000085 seconds
linear_search   0.817966 seconds
list.index      0.233154 seconds
```

This confirms the practical effect of `O(log n)` binary search versus linear `O(n)` scanning.
