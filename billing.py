"""Billing helpers for Vaigai Parcel Service."""

import math


def round_up_kg(weight):
    return max(1, math.ceil(weight))


def chargeable_weight(actual_weight, declared_weight):
    return max(actual_weight, declared_weight)


def parse_amount(amount):
    return float(str(amount).replace(",", "").strip())


def discount_percent(total):
    if total >= 1000:
        return 10
    elif total >= 500:
        return 5
    return 0


def add_line(description, quantity=1, rate=0, lines=None):
    if lines is None:
        lines = []
    lines.append({"description": description, "quantity": quantity, "rate": rate})
    return lines


def invoice_total(lines):
    total = 0
    for line in lines[1:]:
        total += line["quantity"] * line["rate"]
    return total
