"""Write a one-line excuse for eating the last Christmas cookie.

Family-friendly, at most 120 characters, with the twist saved for the end:
the cookie was eaten as an act of chimney-related public service.
"""

import os


LINE = (
    "I ate the last cookie to protect Santa: one more helping "
    "and that chimney was going to need a rescue team."
)

MAX_CHARS = 120


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
