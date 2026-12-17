"""The Pillow's Alibi: One Funny Line.

Writes one funny line in English, up to 160 characters, to
/output/entry.txt (and prints it): the pillow defending itself for
making you late. Standard library only.
"""

import os

# The pillow pleads innocence with the one pun only a pillow can make,
# then produces the real culprit: nine snoozes dressed as five minutes.
LINE = (
    "I didn't make you late; I was framed — literally, in a pillowcase — "
    "while you hit snooze nine times and called it 'five more minutes.'"
)


def validate(line):
    """One line, at most 160 characters, nothing hidden in it."""
    if "\n" in line or not line.strip():
        raise ValueError("alibi must be a single non-empty line")
    if len(line) > 160:
        raise ValueError(f"alibi is {len(line)} characters, over the 160 cap")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("alibi contains control characters")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass  # stdout still carries the line if /output is unavailable
    print(line)


if __name__ == "__main__":
    main()
