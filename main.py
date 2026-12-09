"""Lazy one-liner entry: writes entry.txt and prints it.

One line about being lazy, 106 chars, inside the 1-200 gate.
"""

import os

ENTRY = "My productivity system is a to-do list I rewrite every morning so it looks like I did something yesterday."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
