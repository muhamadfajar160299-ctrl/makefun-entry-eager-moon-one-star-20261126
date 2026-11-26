"""One-star review of the Moon for make.fun.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt and nothing else.
Standard library only, deterministic, no network access.
"""

import os

ENTRY = "One star. Turns my neighbour's dog into a werewolf once a month, then just hangs there glowing like that's fine."
# 112 characters: inside the 120-character gate, no trailing newline.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads entry.txt as another user: force world-readable
    # mode so a restrictive umask (e.g. 0007 -> 0660) cannot lock it out.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
