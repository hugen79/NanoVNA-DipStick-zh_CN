#!/usr/bin/env python3
"""Re-cut the 12 px Fusion Pixel subset from every Chinese string in the UI.

Run after adding or changing a Chinese literal, then run dtcjk.py (and
dtcjk.py --lite) to rebuild the 1-bit glyph tables. The full font is not kept
in this repository; point FULL_FONT at your copy of
fusion-pixel-12px-proportional-zh_hans.ttf.
"""
from pathlib import Path
import os

from fontTools import subset

ROOT = Path(__file__).resolve().parent.parent
FULL_FONT = Path(os.environ.get(
    "FUSION_FULL_FONT",
    r"C:/Users/zeenko/Documents/deepseek-harness/default-workspace/"
    r"tinySA-firmware/tools/localize/fonts/fusion12/"
    r"fusion-pixel-12px-proportional-zh_hans.ttf"))
OUT = ROOT / "tools" / "fusion-pixel-12px-subset.ttf"

chars = {chr(c) for c in range(0x20, 0x7f)}
for name in ("dt_screens.c", "dtl_ui.c", "dt_i18n.c", "dt_ui.c"):
    for ch in (ROOT / "vna_modules" / name).read_text(encoding="utf8"):
        if ord(ch) > 0x7f:
            chars.add(ch)
chars |= set("·×Ω℃±≤≥≠→←↑↓…—“”‘’（）【】《》、，。；：！？％★☆")
chars |= set("……Ω·°–★了层第屏道错蔽")
text = "".join(sorted(chars))

opts = subset.Options()
opts.layout_features = []
opts.name_IDs = ["*"]
opts.name_legacy = True
opts.notdef_outline = True
opts.recalc_bounds = True
font = subset.load_font(str(FULL_FONT), opts)
subsetter = subset.Subsetter(options=opts)
subsetter.populate(text=text)
subsetter.subset(font)
subset.save_font(font, str(OUT), opts)
print(f"chars {len(chars)}, subset {OUT.stat().st_size} bytes")
