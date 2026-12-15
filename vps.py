import argparse
import csv
import json
import sys
from pathlib import Path

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel

BASE_DIR = Path(__file__).resolve().parent
ROADS_PATH = BASE_DIR / "data" / "roads.csv"


def load_bookings(path):
    hub = Hub()
    rejected = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row_number, row in enumerate(reader, start=2):
            if not row or all(not str(value or "").strip() for value in row.values()):
                continue
            cleaned = {
                key: str(value or "").strip()
                for key, value in row.items()
                if key is not None
            }
            try:
                for field in ("parcel_id", "sender", "destination", "weight_kg", "service"):
                    if not cleaned.get(field):
                        raise ValueError(f"missing {field}")
                parcel = make_parcel(
                    cleaned["parcel_id"],
                    cleaned["sender"],
                    cleaned["destination"],
                    cleaned["weight_kg"],
                    cleaned["service"],
                )
                hub.add_parcel(parcel)
            except ValueError as error:
                rejected.append(
                    {"row": row_number, "reason": str(error), "data": cleaned}
                )
    return hub, rejected


def print_summary(hub, rejected):
    counts = hub.count_by_service()
    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_charge()}")
    print(
        "By service: "
        + ", ".join(f"{service}={counts[service]}" for service in sorted(counts))
    )


def export_report(hub, rejected, output_path):
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "summary": {
            "valid_bookings": len(hub),
            "rejected_rows": len(rejected),
            "total_charge": hub.total_charge(),
        },
        "valid_parcels": [parcel.to_dict() for parcel in hub.all_parcels()],
        "rejected_rows": rejected,
    }
    output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Wrote report: {output}")


def print_route(start, end, roads_path=ROADS_PATH):
    with open(roads_path, newline="", encoding="utf-8") as handle:
        roads = list(csv.DictReader(handle))
    graph = build_graph(roads)
    result = shortest_route(graph, start, end)
    if result is None:
        print(f"No route found from {start} to {end}")
        return 0
    path, distance = result
    print(" -> ".join(path) + f" ({distance} km)")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(description="Vaigai Parcel Service CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("bookings")

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")

    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.command == "summary":
            hub, rejected = load_bookings(args.bookings)
            print_summary(hub, rejected)
        elif args.command == "export":
            hub, rejected = load_bookings(args.bookings)
            export_report(hub, rejected, args.output)
        elif args.command == "route":
            return print_route(args.start, args.end)
    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename or error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
