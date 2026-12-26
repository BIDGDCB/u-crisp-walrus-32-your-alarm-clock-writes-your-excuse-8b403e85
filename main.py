import os
from pathlib import Path

ENTRY = 'To whom it may concern: I screamed at 7:00, he hit snooze like it owed him money, and I refuse to be the only adult in this bedroom.'
LIMIT = 200
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
