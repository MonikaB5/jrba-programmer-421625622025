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

## Student and submission details

- Name: Monika B
- Register number: 421625622025
- GitHub repository: https://github.com/MonikaB5/jrba-programmer-421625622025
- Green Actions run: https://github.com/MonikaB5/jrba-programmer-421625622025/actions/runs/49567593071
- Tests: 46 passing
- Report draft: `docs/Report.md`
- AI usage log: `docs/AI_Log.md` and `docs/AI_Log.csv`
- Class diagram: `docs/class_diagram.drawio`
- Demo script: `docs/Demo_Script.md`

College code and the Google Drive folder link must be added when the final form is submitted.
