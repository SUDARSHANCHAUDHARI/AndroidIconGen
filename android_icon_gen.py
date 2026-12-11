#!/usr/bin/env python3
"""
android_icon_gen.py — AndroidIconGen (SudarshanTechLabs)

Generates Android launcher + adaptive-icon assets from one source image:
  ic_launcher.png            legacy launcher (48dp): 48/72/96/144/192
  ic_launcher_foreground.png adaptive foreground (108dp): 108/162/216/324/432
  ic_launcher-web.png        Play hi-res 512x512
  mipmap-anydpi-v26/ic_launcher.xml  <adaptive-icon> tying foreground + background
  values/ic_launcher_background.xml  background colour (--background, default #FFFFFF)
into a res/-style tree. Requires Pillow.

Usage:
  python3 android_icon_gen.py <source_image> [--out DIR] [--background #RRGGBB]
  python3 android_icon_gen.py --about
"""
import re
import sys
import argparse
import warnings
from pathlib import Path

# density -> (legacy launcher px @48dp, adaptive foreground px @108dp)
DENSITIES = {
    "mdpi":    (48, 108),
    "hdpi":    (72, 162),
    "xhdpi":   (96, 216),
    "xxhdpi":  (144, 324),
    "xxxhdpi": (192, 432),
}
ABOUT = ("\n  AndroidIconGen v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")
ADAPTIVE_XML = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
"""
BACKGROUND_XML = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">{}</color>
</resources>
"""


def fit_square(im, size, art=None):
    """Centre im on a transparent size x size canvas, scaled to fit within art px (default: size)."""
    from PIL import Image
    art = art or size
    c = im.copy()
    c.thumbnail((art, art), Image.LANCZOS)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(c, ((size - c.width) // 2, (size - c.height) // 2), c)
    return canvas


def main():
    if "--about" in sys.argv:
        print(ABOUT)
        return
    ap = argparse.ArgumentParser(description="AndroidIconGen — launcher + adaptive icons")
    ap.add_argument("source")
    ap.add_argument("--out", default=None)
    ap.add_argument("--background", default="#FFFFFF",
                    help="adaptive-icon background colour, #RRGGBB or #AARRGGBB (default #FFFFFF)")
    a = ap.parse_args()
    if not re.fullmatch(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})", a.background):
        ap.error(f"--background must be #RRGGBB or #AARRGGBB, got {a.background!r}")

    try:
        from PIL import Image
    except ImportError:
        print("Pillow required:  python3 -m pip install --user Pillow")
        sys.exit(1)

    src = Path(a.source)
    if not src.is_file():
        print(f"not a file: {src}")
        sys.exit(1)
    out = Path(a.out) if a.out else src.parent / "android-icons"

    # Refuse oversized images outright instead of only warning (decompression bombs).
    warnings.simplefilter("error", Image.DecompressionBombWarning)
    try:
        with Image.open(src) as im:
            im = im.convert("RGBA")
    except (OSError, Image.DecompressionBombError, Image.DecompressionBombWarning) as e:
        print(f"cannot read image {src}: {e}")
        sys.exit(1)

    n = 0
    for density, (legacy, fg) in DENSITIES.items():
        d = out / f"mipmap-{density}"
        d.mkdir(parents=True, exist_ok=True)
        fit_square(im, legacy).save(d / "ic_launcher.png")
        # Android only guarantees the central 66 of 108 dp survives every mask shape
        fit_square(im, fg, fg * 66 // 108).save(d / "ic_launcher_foreground.png")
        n += 2
    fit_square(im, 512).save(out / "ic_launcher-web.png")
    n += 1

    for sub, name, text in (("mipmap-anydpi-v26", "ic_launcher.xml", ADAPTIVE_XML),
                            ("values", "ic_launcher_background.xml", BACKGROUND_XML.format(a.background))):
        (out / sub).mkdir(parents=True, exist_ok=True)
        (out / sub / name).write_text(text, encoding="utf-8")

    print(f"  ✓ {n} icons written to {out}/")
    for density, (legacy, fg) in DENSITIES.items():
        print(f"    mipmap-{density:<8} launcher {legacy}px · foreground {fg}px")
    print("    ic_launcher-web.png  512x512")
    print(f"    mipmap-anydpi-v26/ic_launcher.xml · values/ic_launcher_background.xml ({a.background})")


if __name__ == "__main__":
    main()
