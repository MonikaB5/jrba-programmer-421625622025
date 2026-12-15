import csv
import json
from pathlib import Path

import pytest

import billing
from algorithms import (
    binary_search,
    build_graph,
    find_duplicates,
    merge_sort,
    shortest_route,
    top_k_heaviest,
)
from models import (
    ExpressParcel,
    FragileParcel,
    Hub,
    InvalidStatusError,
    StandardParcel,
    make_parcel,
)
from vps import export_report, load_bookings, main, print_route, print_summary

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


def test_make_parcel_returns_correct_subclasses():
    standard = make_parcel("VPS1001", "Sender", "Madurai", 2, " STANDARD ")
    express = make_parcel("VPS1002", "Sender", "Karur", 2, "Express")
    fragile = make_parcel("VPS1003", "Sender", "Karur", 2, "fragile")
    assert isinstance(standard, StandardParcel)
    assert isinstance(express, ExpressParcel)
    assert isinstance(fragile, FragileParcel)
    assert isinstance(fragile, StandardParcel)


def test_make_parcel_rejects_unknown_service():
    with pytest.raises(ValueError):
        make_parcel("VPS1001", "Sender", "Madurai", 2, "overnight")


def test_billable_weight_rounds_up_and_has_minimum():
    assert make_parcel("VPS1001", "Sender", "Madurai", 2.5, "standard").billable_weight == 3
    assert make_parcel("VPS1002", "Sender", "Madurai", 0.4, "standard").billable_weight == 1
    assert make_parcel("VPS1003", "Sender", "Madurai", 30, "standard").billable_weight == 30


@pytest.mark.parametrize("parcel_id", ["VP1010", "", "VPS100", "VPS10011"])
def test_parcel_rejects_invalid_ids(parcel_id):
    with pytest.raises(ValueError):
        make_parcel(parcel_id, "Sender", "Madurai", 1, "standard")


@pytest.mark.parametrize("weight", [0, -2, 31, "abc", None])
def test_parcel_rejects_invalid_weights(weight):
    with pytest.raises(ValueError):
        make_parcel("VPS1001", "Sender", "Madurai", weight, "standard")


def test_standard_charge_uses_round_up_weight():
    assert make_parcel("VPS1001", "Sender", "Madurai", 2.5, "standard").calculate_charge() == 100
    assert make_parcel("VPS1002", "Sender", "Madurai", 0.4, "standard").calculate_charge() == 60


def test_express_charge_uses_round_up_weight():
    assert make_parcel("VPS1001", "Sender", "Madurai", 0.8, "express").calculate_charge() == 90
    assert make_parcel("VPS1002", "Sender", "Madurai", 5, "express").calculate_charge() == 210


def test_fragile_charge_adds_surcharge_to_standard_rate():
    assert make_parcel("VPS1001", "Sender", "Madurai", 2, "fragile").calculate_charge() == 105
    assert make_parcel("VPS1002", "Sender", "Karur", 12, "fragile").calculate_charge() == 305


def test_status_changes_and_rejects_unknown_status():
    parcel = make_parcel("VPS1001", "Sender", "Madurai", 2, "standard")
    assert parcel.status == "BOOKED"
    assert parcel.set_status("in_transit") == "IN_TRANSIT"
    parcel.set_status("OUT_FOR_DELIVERY")
    parcel.set_status("delivered")
    assert parcel.status == "DELIVERED"
    with pytest.raises(InvalidStatusError):
        parcel.set_status("LOST")


def test_hub_add_get_remove_and_duplicate_handling():
    hub = Hub()
    parcel = make_parcel("VPS1001", "Sender", "Madurai", 2, "standard")
    assert hub.add_parcel(parcel) is parcel
    assert hub.get_parcel("VPS1001") is parcel
    assert len(hub) == 1
    with pytest.raises(ValueError):
        hub.add_parcel(make_parcel("VPS1001", "Other", "Karur", 3, "express"))
    assert hub.remove_parcel("VPS1001") is parcel
    assert len(hub) == 0
    with pytest.raises(KeyError):
        hub.remove_parcel("VPS1001")


def test_hub_totals_and_service_counts():
    hub = Hub()
    hub.add_parcel(make_parcel("VPS1001", "Sender", "Madurai", 2.5, "standard"))
    hub.add_parcel(make_parcel("VPS1002", "Sender", "Karur", 0.8, "express"))
    hub.add_parcel(make_parcel("VPS1003", "Sender", "Karur", 12, "fragile"))
    assert hub.total_charge() == 495
    assert hub.count_by_service() == {"standard": 1, "express": 1, "fragile": 1}


def test_parcel_to_dict_contains_charge_and_status():
    parcel = make_parcel("VPS1001", "Sender", "Madurai", 2.5, "standard")
    data = parcel.to_dict()
    assert data["parcel_id"] == "VPS1001"
    assert data["billable_weight"] == 3
    assert data["charge"] == 100
    assert data["status"] == "BOOKED"


def test_summary_output_matches_expected(capsys):
    hub, rejected = load_bookings(ROOT / "data" / "bookings.csv")
    print_summary(hub, rejected)
    assert capsys.readouterr().out == (
        "Valid bookings: 11\n"
        "Rejected rows: 7\n"
        "Total charge: Rs 2085\n"
        "By service: express=4, fragile=3, standard=4\n"
    )


def test_load_bookings_rejects_specific_invalid_rows():
    hub, rejected = load_bookings(ROOT / "data" / "bookings.csv")
    assert len(hub) == 11
    assert len(rejected) == 7
    rejected_ids = [row["data"].get("parcel_id") for row in rejected]
    assert "VPS1004" in rejected_ids
    assert "VPS1007" in rejected_ids
    assert "VPS1009" in rejected_ids
    assert "VP1010" in rejected_ids
    assert "VPS1015" in rejected_ids
    assert "VPS1017" in rejected_ids
    assert rejected_ids.count("VPS1002") == 1
    assert any("exceed" in row["reason"] for row in rejected)


def test_export_report_writes_json(tmp_path):
    hub, rejected = load_bookings(ROOT / "data" / "bookings.csv")
    target = tmp_path / "nested" / "report.json"
    export_report(hub, rejected, target)
    report = json.loads(target.read_text(encoding="utf-8"))
    assert report["summary"] == {
        "valid_bookings": 11,
        "rejected_rows": 7,
        "total_charge": 2085,
    }
    assert len(report["valid_parcels"]) == 11
    assert len(report["rejected_rows"]) == 7


def test_route_output_matches_expected(capsys):
    assert print_route("Tiruchirappalli", "Madurai") == 0
    assert capsys.readouterr().out.strip() == (
        "Tiruchirappalli -> Dindigul -> Madurai (165 km)"
    )


def test_route_with_no_connection(capsys):
    assert print_route("Tiruchirappalli", "Rameswaram") == 0
    assert capsys.readouterr().out.strip() == (
        "No route found from Tiruchirappalli to Rameswaram"
    )


def test_missing_file_error_returns_one(capsys, tmp_path):
    missing = tmp_path / "missing.csv"
    assert main(["summary", str(missing)]) == 1
    captured = capsys.readouterr()
    assert "Error: file not found" in captured.err
    assert captured.out == ""


def test_round_up_kg():
    assert billing.round_up_kg(2.3) == 3
    assert billing.round_up_kg(2.0) == 2
    assert billing.round_up_kg(0.4) == 1


def test_chargeable_weight_selects_higher_weight():
    assert billing.chargeable_weight(3.2, 5) == 5
    assert billing.chargeable_weight(7, 2.4) == 7


def test_parse_amount_handles_commas():
    assert billing.parse_amount("1,234.50") == 1234.5
    assert billing.parse_amount(" 2,000 ") == 2000.0
    assert billing.parse_amount(99.5) == 99.5


def test_discount_percent_uses_correct_thresholds():
    assert billing.discount_percent(499) == 0
    assert billing.discount_percent(500) == 5
    assert billing.discount_percent(999) == 5
    assert billing.discount_percent(1000) == 10


def test_add_line_does_not_share_default_list():
    first = billing.add_line("Parcel A", 1, 100)
    second = billing.add_line("Parcel B", 2, 50)
    assert first == [{"description": "Parcel A", "quantity": 1, "rate": 100}]
    assert second == [{"description": "Parcel B", "quantity": 2, "rate": 50}]
    assert first is not second

    lines = []
    billing.add_line("Parcel C", 3, 20, lines)
    billing.add_line("Parcel D", 1, 80, lines)
    assert len(lines) == 2


def test_invoice_total_includes_first_line():
    lines = []
    billing.add_line("Parcel A", 2, 100, lines)
    billing.add_line("Parcel B", 1, 50, lines)
    assert billing.invoice_total(lines) == 250
    assert billing.invoice_total(
        [{"description": "Only line", "quantity": 3, "rate": 40}]
    ) == 120
