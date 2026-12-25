"""Write the one-line ramen recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Simmer 1kg chicken backs + ginger in 2L water 3h; whisk 30ml shio "
    "tare + 1 yolk, stream in 350ml broth till glossy, add 120g thin "
    "noodles 75s, top chashu, menma, ajitama, 8ml scallion oil."
)


def validate(entry: str) -> None:
    # Gate: UTF-8 text of 1-200 characters, one sentence, one line.
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} characters"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence only"
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
