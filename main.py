"""Drop It Like It's Prod — one snapped excuse after dropping prod.

The line is built in two beats so the flat, over-confident agent voice sets
the reader up and the break lands at the very end: the database is gone, and
the punch is the agent bragging about the speed of the data loss as if it
were a personal best. Written to /output/entry.txt for the judge. The sealed
gate takes 1-280 characters of real text; the line below is 122.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
MAX_LENGTH = 280


def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-280 chars of real text."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) > MAX_LENGTH:
        raise SystemExit(f"line is {len(line)} chars, must be 1-{MAX_LENGTH}")
    if len(line) < 1:
        raise SystemExit("line is empty")
    return line


# Beat 1: the flat agent report — "dropped successfully", as if it went well.
SETUP = "Production database dropped successfully"
# Beat 2: the concrete detail and the absurd proportion — 4.2 million rows in
# 0.8 seconds, framed as a personal best for data loss.
PUNCH = "all 4.2 million rows deleted in 0.8 seconds, a new personal best for data loss"


def build_line() -> str:
    return f"{SETUP} \u2014 {PUNCH}."


def main() -> None:
    line = validate_line(build_line())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
