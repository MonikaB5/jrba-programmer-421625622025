# SP_421625622025_Report

## Project Summary

This project implements a small Python application for Vaigai Parcel Service (VPS). It loads parcel bookings from a CSV file, validates them, calculates delivery charges, manages parcel statuses and finds the shortest road route between towns. Repository: https://github.com/MonikaB5/jrba-programmer-421625622025. CI: https://github.com/MonikaB5/jrba-programmer-421625622025/actions/runs/49567593071. Tests: 46 passing. A green CI screenshot is in `docs/ci_green.svg`.

## Algorithms and Complexity

`algorithms.py` provides binary search, stable merge sort, duplicate-ID detection, a bounded heap for the heaviest parcels, an undirected road graph and Dijkstra's shortest path. Binary search is O(log n) time and O(1) space. Merge sort is O(n log n) time and O(n) space, does not mutate the input and keeps equal keys in their original order. Duplicate detection is O(n), `top_k_heaviest` is O(n log k) and Dijkstra with `heapq` is O((V + E) log V). The benchmark confirms binary search is much faster than linear scanning over one million sorted values. See `docs/benchmark_timing.svg` and `COMPLEXITY.md`.

## Class Design

`models.py` defines a `Parcel` base class with validation, billable-weight rounding, status transitions and `to_dict()`. `StandardParcel` and `ExpressParcel` inherit from it; `FragileParcel` inherits from `StandardParcel` and adds the fragile surcharge. `InvalidStatusError` reports invalid status changes, and `Hub` stores parcels by ID with add, get, remove, total-charge and service-count methods. `make_parcel()` selects the correct subclass. The class diagram is in `docs/class_diagram.drawio` and `docs/class_diagram.md`.

## Bug Fix Summary

Task 4 started with a committed buggy `billing.py`. Six failing tests were added first, then each bug was corrected in its own commit: round weights up, choose the higher chargeable weight, parse comma-formatted amounts, order discount thresholds correctly, avoid a shared default list and include the first invoice line. `BUGS.md` records the cause and correction for each bug.

## Next Improvements

Future work could add a graphical dashboard, volumetric-weight rules, persistent storage, route caching and property-based tests. The CLI could also support CSV export and configurable road files.

## AI Use Declaration

AI was used to explain algorithms, OOP inheritance, CSV validation and mutable default arguments, and to review the six billing defects. Every AI suggestion was checked against the PDF examples, the benchmark output and pytest. No assessment data was invented; all CSV rows came from the supplied PDF data. See `docs/AI_Log.md` for the full log.
