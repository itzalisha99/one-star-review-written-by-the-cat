"""One-Star Review, Written by the Cat.

Writes the cat's one-star review of its owner's work-from-home setup
to /output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "One star. He bought an ergonomic chair and still sits in my sunny "
    "spot all day. I slept on his keyboard. He called it a typo."
)


def validate(text):
    """Gate: 1-130 chars of UTF-8 text, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 130):
        raise ValueError("entry must be 1-130 chars, got {}".format(len(text)))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return True


def verify_written(path, expected):
    """Read back entry.txt and prove it is byte-identical to LINE."""
    with open(path, "rb") as f:
        data = f.read()
    if data != expected.encode("utf-8"):
        raise ValueError("entry.txt on disk differs from LINE")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_written(path, LINE)
    print("wrote {} bytes to {}".format(len(LINE.encode("utf-8")), path))


if __name__ == "__main__":
    main()
