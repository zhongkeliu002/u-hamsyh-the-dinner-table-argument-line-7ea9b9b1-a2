"""The Dinner Table Argument Line (a2) — an unpopular food opinion.

Writes one sharp, absurd food take to /output/entry.txt.
Standard library only; fully deterministic.
"""

import os

ENTRY = (
    "Ketchup belongs on steak, salt belongs in coffee, and anyone who "
    "salts their pasta water is just seasoning the drain \u2014 fight me "
    "after dessert."
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    """Write atomically so a partial run never leaves a torn entry."""
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


def validate_entry(text: str) -> str:
    """Check the entry against the gate before writing anything."""
    if not text or text.strip() != text:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main() -> None:
    text = validate_entry(ENTRY.strip())
    write_entry(text)


if __name__ == "__main__":
    main()
