# Billing Bug Log

Starter commit: `ce64118` - `Add starter billing.py (with bugs)`.

Each bug below was first covered by a failing test, then fixed in its own commit. The complete suite is run with `python -m pytest`.

## 1. `round_up_kg()` rounded down

- **Cause:** `int(weight)` truncates the fractional part, so `2.3` became `2`.
- **Correction:** Use `math.ceil(weight)` and enforce the 1 kg minimum with `max(1, ...)`.
- **Test:** `test_round_up_kg` checks `2.3 -> 3`, `2.0 -> 2` and `0.4 -> 1`.
- **Fix commit:** `4ba1cd5` - `Fix: round weights up`.

## 2. `chargeable_weight()` selected the smaller weight

- **Cause:** `min(actual_weight, declared_weight)` undercharged when the measured weight was higher.
- **Correction:** Use `max(actual_weight, declared_weight)`.
- **Test:** `test_chargeable_weight_selects_higher_weight` checks both argument orders.
- **Fix commit:** `b168735` - `Fix: select higher chargeable weight`.

## 3. `parse_amount()` failed on comma-formatted amounts

- **Cause:** `float("1,234.50")` raises `ValueError` because the comma was not removed.
- **Correction:** Convert to text, remove commas with `.replace(",", "")`, strip spaces and then call `float()`.
- **Test:** `test_parse_amount_handles_commas` checks `"1,234.50"`, `" 2,000 "` and a numeric input.
- **Fix commit:** `5fe4620` - `Fix: parse comma-formatted amounts`.

## 4. `discount_percent()` applied thresholds in the wrong order

- **Cause:** The `>= 500` branch was checked before `>= 1000`, giving 10% at 500 kg-level totals and making the higher threshold unreachable.
- **Correction:** Check `>= 1000` first for 10%, then `>= 500` for 5%, otherwise 0%.
- **Test:** `test_discount_percent_uses_correct_thresholds` checks `499 -> 0`, `500 -> 5`, `999 -> 5` and `1000 -> 10`.
- **Fix commit:** `015d519` - `Fix: correct discount thresholds`.

## 5. `add_line()` used a shared mutable default list

- **Cause:** `lines=[]` is created once at function definition, so every call without an explicit list reused and extended the same list.
- **Correction:** Use `lines=None` and create a fresh list inside the function when needed.
- **Test:** `test_add_line_does_not_share_default_list` checks that two default calls return separate lists and that an explicit list still works.
- **Fix commit:** `c1c37a0` - `Fix: avoid shared default lists`.

## 6. `invoice_total()` skipped the first line

- **Cause:** `for line in lines[1:]` started from index 1, ignoring line 0.
- **Correction:** Iterate over `lines` directly.
- **Test:** `test_invoice_total_includes_first_line` checks a two-line invoice (`250`) and a single-line invoice (`120`).
- **Fix commit:** `b4ea50e` - `Fix: include first invoice line`.

## Verification summary

- Total tests: 46 passing.
- Modules covered: `algorithms.py`, `models.py`, `vps.py` and `billing.py`.
- Error tests use `pytest.raises` for invalid statuses, invalid IDs/weights, negative road distances, duplicate parcels and missing keys.
- `capsys` verifies CLI output; `tmp_path` verifies JSON export and missing-file handling.
