#!/usr/bin/env python3
"""Subset the proportional title font to the glyphs the H4 UI uses.

The H4 title font is the largest proportional table (28 px, anti-aliased). Most
titles are rendered with the CJK pixel font, so the only proportional glyphs the
H4 still needs are the brand name "DipStick", the units "MHz"/"dB", digits and
punctuation, the "HI" fallback and the keypad's ".". The H4 Lite build does not
use dt_font_title. This cuts about 4.8 KB from the H4 image.

Run after tools/dtfont.py has regenerated the full tables. The generated table
uses a map (0xff = missing glyph) so the compact glyph array can keep its data
dense. The map is already supported by dt_gfx.c/dtl_ui.c.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
CFILE = ROOT / "vna_modules" / "dt_fonts.c"
HFILE = ROOT / "vna_modules" / "dt_fonts.h"
# H4 simulator usage of dt_font_title, plus the dynamic units and the '?' fallback.
TITLE_KEEP = set(map(ord, " #+-.0123456789?BDHIMScdikptz"))


def parse_title(c):
    m = re.search(
        r"const dt_font_t dt_font_title = \{dt_font_title_g, dt_font_title_b, "
        r"(?:(?:dt_font_title_map|NULL), )?"
        r"(0x[0-9a-fA-F]+), (0x[0-9a-fA-F]+), (\d+), (\d+), (\d+)\};", c)
    if not m:
        raise SystemExit("dt_font_title initializer not found")
    first, last = int(m.group(1), 16), int(m.group(2), 16)
    height, ascent, rle = int(m.group(3)), int(m.group(4)), int(m.group(5))
    gm = re.search(r"static const dt_glyph_t dt_font_title_g\[\] = \{(.*?)\n\};", c, re.S)
    bm = re.search(r"static const uint8_t dt_font_title_b\[(\d+)\] = \{(.*?)\n\};", c, re.S)
    if not gm or not bm:
        raise SystemExit("dt_font_title glyph/data arrays not found")
    entries = re.findall(r"\{\s*(\d+),\s*(\d+),\s*(\d+),\s*(-?\d+),\s*(-?\d+),\s*(\d+)\s*\}", gm.group(1))
    offs = [int(e[0]) for e in entries]
    data = bytes(int(x, 16) for x in re.findall(r"0x([0-9a-fA-F]{1,2})", bm.group(2)))
    if len(data) != int(bm.group(1)):
        raise SystemExit("title bitmap length does not match its declaration")
    return first, last, height, ascent, rle, entries, offs, data


def rebuild_title(c):
    first, last, height, ascent, rle, entries, offs, data = parse_title(c)
    # A glyph has data if it has a non-empty bitmap. The first such glyph can
    # have offset 0, so do not treat offset 0 as "missing".
    real = [i for i, e in enumerate(entries) if int(e[1]) > 0 or int(e[2]) > 0]
    sizes = {}
    for k, i in enumerate(real):
        end = offs[real[k + 1]] if k + 1 < len(real) else len(data)
        sizes[i] = end - offs[i]
    keep = {c - first for c in TITLE_KEEP if first <= c <= last}
    new_glyphs, new_data, maparr = [], bytearray(), [0xFF] * (last - first + 1)
    for idx in sorted(keep):
        e = entries[idx]
        code = first + idx
        new_index = len(new_glyphs)
        maparr[idx] = new_index
        if idx in sizes:
            start, size = offs[idx], sizes[idx]
            new_off = len(new_data)
            new_data.extend(data[start:start + size])
        else:
            new_off = 0
        new_glyphs.append((new_off, *map(int, e[1:])))
    c_lines = ["static const dt_glyph_t dt_font_title_g[] = {"]
    for i, g in enumerate(new_glyphs):
        c_lines.append("  {%5d,%3d,%3d,%3d,%3d,%3d}," % g)
    c_lines.append("};")
    c_lines.append("static const uint8_t dt_font_title_b[%d] = {" % len(new_data))
    d = bytes(new_data)
    for i in range(0, len(d), 24):
        c_lines.append("  " + ",".join("0x%02x" % b for b in d[i:i + 24]) + ",")
    c_lines.append("};")
    c_lines.append("static const uint8_t dt_font_title_map[%d] = {" % len(maparr))
    for i in range(0, len(maparr), 16):
        c_lines.append("  " + ",".join("0x%02x" % b for b in maparr[i:i + 16]) + ",")
    c_lines.append("};")
    c_lines.append("const dt_font_t dt_font_title = {dt_font_title_g, dt_font_title_b, dt_font_title_map, "
                   "0x%02x, 0x%02x, %d, %d, %d};" % (first, last, height, ascent, rle))
    block = "\n".join(c_lines)
    start = c.index("static const dt_glyph_t dt_font_title_g[] = {")
    end_m = re.search(r"const dt_font_t dt_font_title = \{.*?\};", c[start:])
    if not end_m:
        raise SystemExit("title initializer end not found")
    end = start + end_m.end()
    return c[:start] + block + c[end:]


def main():
    h = HFILE.read_text(encoding="utf8")
    if "const uint8_t *map;" not in h:
        h = h.replace(
            "typedef struct { const dt_glyph_t *g; const uint8_t *bits; uint8_t first, last, height, ascent, rle; } dt_font_t;",
            "typedef struct { const dt_glyph_t *g; const uint8_t *bits; const uint8_t *map; uint8_t first, last, height, ascent, rle; } dt_font_t;")
        HFILE.write_text(h, encoding="utf8")
    c = CFILE.read_text(encoding="utf8")
    if "#include <stddef.h>" not in c:
        c = c.replace('#include "dt_fonts.h"', '#include <stddef.h>\n#include "dt_fonts.h"', 1)
    # Every font now has a map field. The title gets its real map; all others NULL.
    c = re.sub(r"(const dt_font_t dt_font_(\w+) = \{dt_font_\2_g, dt_font_\2_b, )(0x[0-9a-fA-F]+,)",
               r"\1NULL, \3", c)
    if "dt_font_title_map" not in c:
        c = rebuild_title(c)
    CFILE.write_text(c, encoding="utf8")
    print("title font subset: %d glyphs" % len(TITLE_KEEP))


if __name__ == "__main__":
    main()
