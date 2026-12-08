"""Render selected PDF pages to PNG for visual inspection (no Pillow needed).

Usage: build/.venv/Scripts/python build/render_pages.py english-mastery.pdf 1 3 12 [--scale 1.2]
"""
import struct
import sys
import zlib
from pathlib import Path

import pypdfium2 as pdfium


def write_png(path, width, height, stride, rgb_rows):
    raw = b"".join(b"\x00" + rgb_rows[y * stride: y * stride + width * 3] for y in range(height))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))
    Path(path).write_bytes(png)


args = sys.argv[1:]
scale = 1.0
if "--scale" in args:
    i = args.index("--scale")
    scale = float(args[i + 1])
    del args[i:i + 2]
pdf = pdfium.PdfDocument(args[0])
out = Path(__file__).resolve().parent / "out" / "pages"
out.mkdir(parents=True, exist_ok=True)
for n in args[1:]:
    bm = pdf[int(n) - 1].render(scale=scale, rev_byteorder=True)   # RGB byte order
    buf = bytes(bm.buffer)
    path = out / f"page-{int(n):04d}.png"
    write_png(path, bm.width, bm.height, bm.stride, buf)
    print(path.name, bm.width, bm.height)
