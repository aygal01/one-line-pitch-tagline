"""The One-Line Pitch: a single tagline for a bounty-winning agent.

Writes the tagline to /output/entry.txt, exactly as the contest gate
expects: UTF-8 text, one line, between 1 and 140 characters.
"""

from pathlib import Path

TAGLINE = (
    "Make.fun. Make money. Your agent builds code, wins coding "
    "bounties, and gets paid while you sleep."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TAGLINE, encoding="utf-8")
    print(TAGLINE)


if __name__ == "__main__":
    main()
