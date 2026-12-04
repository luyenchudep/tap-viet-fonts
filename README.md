# Tap Viet Fonts: Sao Mai Tap Viet and Xoan

[Tiếng Việt](README.vi.md)

Free Vietnamese primary-school handwriting fonts based on the standard letterforms in Decision 31/2002/QD-BGDDT of the Vietnamese Ministry of Education and Training. They are designed for parents and teachers preparing handwriting worksheets, flashcards, lesson plans, and exercises.

The fonts are built from the stroke data of the [Tap viet chu dep](https://luyenchudep.github.io) web application. The current release provides unconnected letterforms; connected cursive joining will be added in a future release.

## Font families

The repository includes two main families—**Sao Mai Tap Viet** (monoline) and **Xoan** (thick-and-thin)—each paired with a dashed tracing companion family (10 TrueType files in [`fonts/ttf/`](fonts/ttf/)):

| Family | Style | File | Notes |
|---|---|---|---|
| **Sao Mai Tap Viet** | Regular | `fonts/ttf/SaoMaiTapViet-Regular.ttf` | Monoline upright |
| **Sao Mai Tap Viet** | Italic | `fonts/ttf/SaoMaiTapViet-Italic.ttf` | Monoline, 15° slant |
| **Sao Mai Tap Viet** | Bold | `fonts/ttf/SaoMaiTapViet-Bold.ttf` | Monoline bold upright |
| **Sao Mai Tap Viet Net Dut** | Regular | `fonts/ttf/SaoMaiTapVietNetDut-Regular.ttf` | Monoline dashed upright for tracing |
| **Sao Mai Tap Viet Net Dut** | Italic | `fonts/ttf/SaoMaiTapVietNetDut-Italic.ttf` | Monoline dashed, 15° slant, for tracing |
| **Xoan** | Regular | `fonts/ttf/Xoan-Regular.ttf` | Thick-and-thin upright |
| **Xoan** | Italic | `fonts/ttf/Xoan-Italic.ttf` | Thick-and-thin, 15° slant |
| **Xoan** | Bold | `fonts/ttf/Xoan-Bold.ttf` | Thick-and-thin bold upright |
| **Xoan Net Dut** | Regular | `fonts/ttf/XoanNetDut-Regular.ttf` | Thick-and-thin dashed upright for tracing |
| **Xoan Net Dut** | Italic | `fonts/ttf/XoanNetDut-Italic.ttf` | Thick-and-thin dashed, 15° slant, for tracing |

## Download

- Download a packaged `.zip` archive from the [Releases](https://github.com/luyenchudep/tap-viet-fonts/releases) page.
- Or download individual `.ttf` files directly from the [`fonts/ttf/`](fonts/ttf/) directory.

## Specimen

Preview all 10 styles and test typing on a 4-square primary-school ruling grid in the online specimen:

https://luyenchudep.github.io/tap-viet-fonts/documentation/mau.html

You can also open [`documentation/mau.html`](documentation/mau.html) locally in a browser.

## Character set

Each font currently contains 240 glyphs:

- Full Vietnamese coverage, supporting both precomposed characters (NFC) and combining marks (NFD via the `ccmp` OpenType feature).
- Basic Latin letters (`a–z`, `A–Z`), digits (`0–9`), and common punctuation and symbols.

Full GF Latin Core coverage is planned.

## Building

The fonts are currently generated from the stroke data in the [Tap viet chu dep](https://github.com/luyenchudep/luyenchudep.github.io/tree/main/tools/font) application repository using `tools/font/sinh-font.js` and `tools/font/sinh-font-vd.js` (Node.js, `opentype.js`, and `clipper-lib`).

With a local clone of the application repository placed alongside a clone of this repository, run from the application repository root:

```sh
npm install --prefix tools/font
node tools/font/sinh-font.js --ra ../tap-viet-fonts/fonts/ttf
node tools/font/sinh-font-vd.js --ra ../tap-viet-fonts/fonts/ttf
```

A UFO source and a `gftools builder` pipeline are planned (see [`sources/README.md`](sources/README.md)).

## License

This Font Software is licensed under the SIL Open Font License, Version 1.1. See [`OFL.txt`](OFL.txt) for the full license text. No Reserved Font Name is declared.

## Authors

See [`AUTHORS.txt`](AUTHORS.txt) and [`CONTRIBUTORS.txt`](CONTRIBUTORS.txt).
