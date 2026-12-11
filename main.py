"""3-ingredient home recipe: cacio e pepe that tastes expensive.

Writes one recipe line (at most 160 characters) to
<output_dir>/entry.txt. Standard library only; deterministic,
no input files, no network.
"""

import os
import sys

LINE = "Spaghetti, Pecorino Romano, cracked black pepper: toast the pepper in a dry pan, toss off the heat with starchy pasta water until silkily glossy."

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 160


def build_text():
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"recipe length {len(line)} outside 1..{MAX_CHARS}")
    return line + "\n"


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    data = build_text().encode("utf-8")
    path = os.path.join(out_dir, OUTPUT_NAME)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)
    if os.stat(path).st_mode & 0o777 != 0o644:
        raise OSError(f"{path} mode is not 0o644")


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
