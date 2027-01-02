# Font Sources

This directory holds the UFO source files and `config.yaml` for building the fonts with `gftools builder`.

## Building

The UFO directories in `sources/` are exported from the stroke data of the [Tap viet chu dep](https://github.com/luyenchudep/luyenchudep.github.io/tree/main/tools/font) application repository. Do not edit the UFO files by hand.

To regenerate the UFO sources from a local clone of the application repository placed alongside this repository:

```sh
npm install --prefix tools/font
node tools/font/sinh-font.js --ufo ../tap-viet-fonts/sources
node tools/font/sinh-font-vd.js --ufo ../tap-viet-fonts/sources
node tools/font/thien-ly/sinh_font.js --day-du
node tools/font/thien-ly/xuat_ufo.js ../tap-viet-fonts/sources
```

To build the static TrueType fonts into [`fonts/ttf/`](../fonts/ttf/) and run Font Bakery checks locally from the root of this repository:

```sh
make venv build
make test
```

GitHub Actions (`.github/workflows/build.yaml`) automatically builds the fonts with `gftools builder` and runs Font Bakery on every pull request (as well as pushes to `main`).
