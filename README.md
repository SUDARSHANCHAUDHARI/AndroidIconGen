<h1 align="center">AndroidIconGen</h1>

<p align="center">Generates Android launcher + adaptive-icon assets from one source image</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Generates Android launcher and adaptive-icon assets from one source image — legacy mipmaps (48–192 px), adaptive foregrounds (108–432 px), and a 512 px Play hi-res icon. Requires Pillow.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="AndroidIconGen screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/AndroidIconGen.git
cd AndroidIconGen
```

## Usage

```bash
python3 android_icon_gen.py <source_image> [--out DIR]
python3 android_icon_gen.py --about
```

## Requirements

- Pillow — `python3 -m pip install --user Pillow`

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**AndroidIconGen** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
