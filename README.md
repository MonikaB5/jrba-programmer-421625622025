# JRBA Software Programmer Assessment

Vaigai Parcel Service (VPS) parcel-booking, billing and routing application.

## Project layout

- `algorithms.py` - search, sort, duplicate detection and shortest-route algorithms
- `models.py` - parcel classes, custom exception and factory
- `vps.py` - CSV loader and command-line interface
- `billing.py` - billing helpers debugged in Task 4
- `data/` - road and booking CSV files
- `tests/` - pytest suite
- `.github/workflows/tests.yml` - GitHub Actions CI

## Setup

```powershell
python -m pip install -r requirements.txt
```

## Commands

```powershell
python vps.py summary data/bookings.csv
python vps.py export data/bookings.csv out/report.json
python vps.py route Tiruchirappalli Madurai
python -m pytest
```

Student details, completed implementation and submission links will be added before final submission.
