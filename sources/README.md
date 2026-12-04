# Font Sources

This directory will hold the UFO source files, designspace files, and `config.yaml` for building the fonts with `gftools builder`.

## Current build workflow

Currently, the TrueType fonts in [`fonts/ttf/`](../fonts/ttf/) are generated directly from the stroke data of the Tap viet chu dep web application using the generator scripts at:

https://github.com/luyenchudep/luyenchudep.github.io/tree/main/tools/font

To rebuild the fonts, run the build commands documented in the top-level [`README.md`](../README.md) from a local clone of the application repository placed alongside this repository:

```sh
npm install --prefix tools/font
node tools/font/sinh-font.js --ra ../tap-viet-fonts/fonts/ttf
node tools/font/sinh-font-vd.js --ra ../tap-viet-fonts/fonts/ttf
```
