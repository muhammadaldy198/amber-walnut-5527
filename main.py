from pathlib import Path

LINE = (
    "It printed the grocery list in four seconds, "
    "then deleted my 9am deadline page from the queue."
)
MAX_CHARS = 155


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip() and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
