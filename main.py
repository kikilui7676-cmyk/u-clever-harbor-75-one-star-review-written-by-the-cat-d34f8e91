"""One-star review, written by the cat, of its owner's work-from-home setup.

Writes the winning review line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "One star. Every meeting starts with 'sorry, that's my cat.' Sorry? I AM the meeting. I run this house. He types."

# Competition gate: entry.txt must hold one line of 1-130 characters.
assert 1 <= len(ENTRY) <= 130, f"entry is {len(ENTRY)} chars, gate is 1-130"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # The file must hold exactly one line: the entry plus a newline.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "entry.txt content mismatch"


if __name__ == "__main__":
    main()
