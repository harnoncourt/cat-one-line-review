"""Write a cat's one-line review of its human's life choices.

Running this program writes exactly one line of text (with no trailing
newline) to /output/entry.txt.
"""

from pathlib import Path

LINE = "He sells his sunlit hours to a glowing screen, spends the wages on my salmon, eats noodles over the sink himself — then calls me the one who contributes nothing."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not LINE or len(LINE) > 199:
        raise SystemExit(
            f"Entry line must be 1-199 characters, got {len(LINE)}."
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
