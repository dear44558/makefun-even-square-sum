"""First-to-pass even-square sum (make.fun program/v1).

Reads the single /input/<id>.in file (one line of space-separated
integers, each up to 1,000 digits) and writes the sum of the squares of
the even integers to /output/<id>.out. Python's exact integers handle
the huge values; parity is the low bit, which is right for negatives
too (-4 & 1 == 0, -3 & 1 == 1). No even integers means the answer 0.
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the folders for testing.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        tokens = fh.read().split()
    total = sum(x * x for x in map(int, tokens) if not x & 1)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-2] + "out"), "w") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
