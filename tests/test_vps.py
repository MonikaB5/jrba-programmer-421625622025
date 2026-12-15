from pathlib import Path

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


def test_project_layout():
    missing = [name for name in REQUIRED_FILES if not (ROOT / name).exists()]
    assert missing == []
