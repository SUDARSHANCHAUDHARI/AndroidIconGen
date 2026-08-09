# AndroidIconGen

Generates Android launcher + adaptive-icon assets from one source image into a `res/mipmap-*/` tree.
Requires Pillow.

```bash
python3 android_icon_gen.py <source_image> [--out DIR]
```
Per density (mdpi→xxxhdpi): `ic_launcher.png` (48–192px) + `ic_launcher_foreground.png` (108–432px),
plus `ic_launcher-web.png` (512×512 Play hi-res).
