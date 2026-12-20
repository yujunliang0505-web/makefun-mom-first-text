"""Mom's first text message, in one line.

All caps she cannot switch off, sent to the whole family group
chat by accident: two classic first-text disasters in one line.
Written to /output/entry.txt, with a local fallback folder.
"""

from pathlib import Path

TEXT = (
    "HI SWEETIE IT'S MOM. WHY IS THE WHOLE FAMILY IN THIS CHAT. "
    "I ONLY WANTED YOU. HOW DO I TURN OFF THE SHOUTING"
)
GATE = 120  # the bounty's stated cap, tighter than the 500 gate


def main():
    length = len(TEXT)
    if not 1 <= length <= GATE:
        raise SystemExit(f"text is {length} chars, gate is 1..{GATE}")
    spots = [Path("/output"), Path(__file__).resolve().parent / "output"]
    for spot in spots:
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(TEXT + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({length} chars): {TEXT}")
        return
    raise SystemExit("no folder would accept the text")


if __name__ == "__main__":
    main()
