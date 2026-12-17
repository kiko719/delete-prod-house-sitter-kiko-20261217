"""Delete Prod, Say Please - one polite line after a catastrophic mistake.

The house-sitter framing keeps the apology small and courteous:
biscuits by the empty chair, and staying until the rows come home.
"""

import os

LINE = (
    "Thank you for trusting me with the house: plants watered, "
    "cat fed, production deleted — I'm ever so sorry; please "
    "help yourself to biscuits on the counter, and the restore "
    "is on me."
)


def main() -> None:
    assert "\n" not in LINE and LINE.strip(), "one non-blank line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
