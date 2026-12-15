import csv
from pathlib import Path

import pytest

from algorithms import (
    binary_search,
    build_graph,
    find_duplicates,
    merge_sort,
    shortest_route,
    top_k_heaviest,
)

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "algorithms.py",
    "COMPLEXITY.md",
    "bench.py",
    "models.py",
    "vps.py",
    "billing.py",
    "BUGS.md",
    "README.md",
    "requirements.txt",
    ".gitignore",
    "data/roads.csv",
    "data/bookings.csv",
    ".github/workflows/tests.yml",
]


def load_roads():
    with (ROOT / "data" / "roads.csv").open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_project_layout():
    missing = [name for name in REQUIRED_FILES if not (ROOT / name).exists()]
    assert missing == []


def test_binary_search_finds_target():
    assert binary_search([3, 8, 15, 21, 34], 21) == 3


def test_binary_search_returns_minus_one_when_missing():
    assert binary_search([3, 8, 15, 21, 34], 20) == -1


def test_binary_search_handles_empty_list():
    assert binary_search([], 5) == -1


def test_merge_sort_returns_new_stable_list():
    records = [
        {"parcel_id": "VPS1002", "weight_kg": 2},
        {"parcel_id": "VPS1001", "weight_kg": 2},
        {"parcel_id": "VPS1003", "weight_kg": 1},
    ]
    sorted_records = merge_sort(records, key=lambda record: record["weight_kg"])
    assert [record["weight_kg"] for record in sorted_records] == [1, 2, 2]
    assert [record["parcel_id"] for record in sorted_records[1:]] == [
        "VPS1002",
        "VPS1001",
    ]
    assert records[0]["parcel_id"] == "VPS1002"


def test_merge_sort_empty_and_single_item():
    assert merge_sort([]) == []
    assert merge_sort([7]) == [7]


def test_find_duplicates_reports_each_id_once():
    parcel_ids = [
        "VPS1001",
        "VPS1002",
        "VPS1001",
        "VPS1003",
        "VPS1002",
        "VPS1001",
    ]
    assert find_duplicates(parcel_ids) == ["VPS1001", "VPS1002"]


def test_top_k_heaviest_uses_weight_key():
    parcels = [
        {"parcel_id": "A", "weight_kg": 2},
        {"parcel_id": "B", "weight_kg": 9},
        {"parcel_id": "C", "weight_kg": 5},
        {"parcel_id": "D", "weight_kg": 9},
    ]
    result = top_k_heaviest(parcels, 2)
    assert [parcel["parcel_id"] for parcel in result] == ["B", "D"]


def test_top_k_heaviest_keeps_input_order_for_equal_weights():
    parcels = [{"weight_kg": 4, "name": "first"}, {"weight_kg": 4, "name": "second"}]
    assert [parcel["name"] for parcel in top_k_heaviest(parcels, 2)] == [
        "first",
        "second",
    ]


def test_top_k_heaviest_handles_zero_k():
    assert top_k_heaviest([{"weight_kg": 3}], 0) == []


def test_build_graph_is_undirected():
    graph = build_graph([{"from": "A", "to": "B", "km": "10"}, ("B", "C", 5)])
    assert ("B", 10.0) in graph["A"]
    assert ("A", 10.0) in graph["B"]
    assert ("C", 5.0) in graph["B"]


def test_build_graph_rejects_negative_distance():
    with pytest.raises(ValueError):
        build_graph([("A", "B", -1)])


def test_shortest_route_matches_expected_distance():
    graph = build_graph(load_roads())
    assert shortest_route(graph, "Tiruchirappalli", "Madurai") == (
        ["Tiruchirappalli", "Dindigul", "Madurai"],
        165,
    )


def test_shortest_route_with_no_connection():
    graph = build_graph(load_roads())
    assert shortest_route(graph, "Tiruchirappalli", "Rameswaram") is None


def test_shortest_route_same_town():
    graph = build_graph(load_roads())
    assert shortest_route(graph, "Karur", "Karur") == (["Karur"], 0)
