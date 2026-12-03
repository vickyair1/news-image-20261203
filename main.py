#!/usr/bin/env python3
"""news-image-20261203: copy the front page (entry.png, drawn in code
by draw_frontpage.py) to /output/entry.png. Python 3.13, stdlib only.
Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py"""
import os, shutil, struct, sys
from pathlib import Path

src = Path(__file__).with_name("entry.png")
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"
data = src.read_bytes()
assert len(data) <= 1048576, "entry.png over 1 MiB"
assert data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR", "not a PNG"
w, h = struct.unpack(">II", data[16:24])
assert w <= 1024 and h <= 1024, f"entry.png {w}x{h} over cap"
out.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out)
assert out.read_bytes() == data, "copy mismatch"
print(f"entry.png copied ({len(data)} bytes, {w}x{h})", file=sys.stderr)
