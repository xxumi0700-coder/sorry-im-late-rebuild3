"""One-line excuse for a late reply, for the make.fun bounty."""

import os

OUTPUT_PATH = "/output/entry.txt"

SENTENCE = (
    "Sorry for the late reply — I drafted 4 versions, deleted 3 for "
    "sounding rude, and 1 for sounding honest."
)


def excuse() -> str:
    """Return the exact entry sentence after validating it."""
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text: str) -> None:
    """Write the entry text to the harness output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main() -> None:
    text = excuse()
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
