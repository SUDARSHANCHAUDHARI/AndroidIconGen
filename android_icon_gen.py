#!/usr/bin/env python3
"""
android_icon_gen.py — AndroidIconGen (SudarshanTechLabs)

Generates Android launcher + adaptive-icon assets from one source image:
  ic_launcher.png            legacy launcher (48dp): 48/72/96/144/192
  ic_launcher_foreground.png adaptive foreground (108dp): 108/162/216/324/432
  ic_launcher-web.png        Play hi-res 512x512
into a res/mipmap-<density>/ tree. Requires Pillow.

Usage:
  python3 android_icon_gen.py <source_image> [--out DIR]
  python3 android_icon_gen.py --about
"""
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


def fit_square(im, size):
    from PIL import Image
    c = im.copy()
    c.thumbnail((size, size), Image.LANCZOS)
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
    a = ap.parse_args()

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
        fit_square(im, fg).save(d / "ic_launcher_foreground.png")
        n += 2
    fit_square(im, 512).save(out / "ic_launcher-web.png")
    n += 1

    print(f"  ✓ {n} icons written to {out}/")
    for density, (legacy, fg) in DENSITIES.items():
        print(f"    mipmap-{density:<8} launcher {legacy}px · foreground {fg}px")
    print("    ic_launcher-web.png  512x512")


if __name__ == "__main__":
    main()
