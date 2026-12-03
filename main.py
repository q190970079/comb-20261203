"""Sell-a-comb entry: writes one sales line to the output file."""

import os

LINE = (
    "It's not for your hair, sir — it's so that when someone asks "
    "for a comb, you're the man who has one."
)


def check_line(line):
    """Mirror the gate locally: one line, 1-199 chars, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8").decode("utf-8")


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
