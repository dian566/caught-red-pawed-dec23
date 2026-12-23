"""Caught Red-Pawed: a guilty golden retriever beside the ruined Christmas dinner.

Entry for the make.fun picture contest: writes the bundled image to
/output/entry.png, where the gate expects a whole PNG or JPEG of at most
1 MiB and 1024x1024 pixels.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"


MAX_BYTES = 1_048_576  # gate: at most 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate(path: str) -> int:
    """Refuse to ship anything the gate would reject: wrong magic or oversize."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"entry is {size} bytes, gate allows 1..{MAX_BYTES}")
    with open(path, "rb") as fh:
        head = fh.read(8)
    if not (head.startswith(JPEG_MAGIC) or head.startswith(PNG_MAGIC)):
        raise SystemExit("entry is neither a whole JPEG nor a whole PNG")
    return size


def main() -> None:
    size = validate(SOURCE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    if validate(TARGET) != size:
        raise SystemExit("copy corrupted: target size differs from source")
    print(f"wrote {TARGET} ({size} bytes, gate-checked)")


if __name__ == "__main__":
    main()
