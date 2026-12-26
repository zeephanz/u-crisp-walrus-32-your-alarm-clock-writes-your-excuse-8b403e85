import os
from pathlib import Path

ENTRY = (
    "To whom it may concern: I did ring. He snoozed me nine times, then "
    "negotiated. I am an alarm clock, not a hostage negotiator. "
    "— 7:00 a.m., still undefeated"
)
LIMIT = 200


def validate(text: str) -> str:
    assert text == text.strip() + "\n"
    assert 1 <= len(text) <= LIMIT, len(text)
    return text


def main() -> None:
    text = validate(ENTRY + "\n")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
