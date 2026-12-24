"""The Cat Clearly Did Not Knock Over That Mug: validates picture.jpg and copies it to the output folder."""

import os
import shutil
import struct
from pathlib import Path


def jpeg_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG size marker found")


def main() -> None:
    src = Path(__file__).with_name("picture.jpg")
    assert src.stat().st_size < 1048576
    assert jpeg_size(src) == (1024, 1024)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"entry.png written ({src.stat().st_size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
