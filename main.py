"""Write the GPS entry line to /output/entry.txt.

Reads nothing from disk, makes no network calls, and always produces
the exact same bytes.
"""

import os

ENTRY_TEXT = (
    "In 200 metres, turn left at the petrol station that closed in 2019, "
    "then carry straight on for what I believe is a road."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the entry text meets the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry text must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            "entry text must be 1-200 characters, got %d" % len(text)
        )
    encoded = text.encode("utf-8")
    if not 1 <= len(encoded) <= 200:
        raise ValueError(
            "entry text must be 1-200 bytes when encoded as UTF-8, "
            "got %d bytes" % len(encoded)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line (no newline characters)")
    return encoded


def verify(path, expected):
    """Re-read the written file and confirm it matches byte for byte."""
    with open(path, "rb") as handle:
        actual = handle.read()
    if actual != expected:
        raise RuntimeError(
            "verification failed: %s does not match expected bytes" % path
        )


def main():
    data = validate(ENTRY_TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    verify(OUTPUT_PATH, data)
    print("Wrote %d bytes to %s" % (len(data), OUTPUT_PATH))


if __name__ == "__main__":
    main()
