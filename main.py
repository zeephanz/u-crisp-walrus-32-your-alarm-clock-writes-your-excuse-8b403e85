import os
from pathlib import Path

LINE = (
    "I rang at 7:00 sharp. He hit me nine times, whispered "
    "'five more minutes,' and by 8:15 I'd gone from alarm clock to accomplice."
)
MAX_LEN = 200


def checked_line(text):
    assert 1 <= len(text) <= MAX_LEN, len(text)
    assert text.strip() == text and "\n" not in text
    assert "  " not in text and text.endswith(".")
    return text


def main():
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(checked_line(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
