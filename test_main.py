from pathlib import Path

import main as entry

EXPECTED = (
    "It printed the grocery list in four seconds, "
    "then deleted my 9am deadline page from the queue."
)


def test_gate_and_clean_run() -> None:
    line = entry.LINE
    assert line == EXPECTED
    assert 1 <= len(line) <= 155
    assert line.strip() == line
    assert "\n" not in line
    assert line.endswith("queue.")
    assert "9am deadline page" in line
    assert len(line.encode("utf-8")) == 94
    for banned in ("jam", "toner", "error code", "séance", "seance", "ghost"):
        assert banned not in line.lower()
    entry.main()
    out = Path("/output/entry.txt")
    text = out.read_text(encoding="utf-8")
    assert text == EXPECTED
    assert len(text) == len(EXPECTED)


if __name__ == "__main__":
    test_gate_and_clean_run()
    print("test_main ok")
