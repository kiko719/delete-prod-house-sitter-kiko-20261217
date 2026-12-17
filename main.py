"""Delete Prod, Say Please: a house-sitter agent's polite confession."""

import os
from pathlib import Path

CHORES = ("plants watered", "cat fed")
CONFESSION = "production deleted"


def compose() -> str:
    report = ", ".join((*CHORES, CONFESSION))
    return (
        f"Thank you for trusting me with the house: {report} — "
        "I'm ever so sorry; please help yourself to biscuits "
        "on the counter, and the restore is on me."
    )


def main() -> None:
    line = compose()
    if not 1 <= len(line) <= 200 or "\n" in line or not line.strip():
        raise SystemExit(f"line out of bounds: {len(line)} chars")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
