"""Write the Bitcoin price call for 00:00 UTC on 8 December 2026.

The entry is one stated price plus one sentence of reasoning, kept inside
the 1-280 character gate. The number is a claim about a definite moment;
the sentence names the driver that puts price there.
"""

import sys
from pathlib import Path

PRICE = 91250
MOMENT = "00:00 UTC on 8 December 2026"
DRIVER = (
    "spot ETF inflows topped $400 million this week while exchange "
    "reserves fell to a three-year low, so the same buyers are chasing "
    "fewer coins into Monday's open"
)


def build_call() -> str:
    headline = f"${PRICE:,} at {MOMENT}"
    return f"{headline}, because {DRIVER}."


def main(argv) -> int:
    text = build_call()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, outside the 1-280 gate")
    if "\n" in text or f"${PRICE:,}" not in text:
        raise SystemExit("entry must be a single line carrying the price")
    dest = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
