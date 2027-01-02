# Tap Viet Fonts: Sao Mai Tap Viet and Xoan

[Tiếng Việt](README.vi.md)

Free Vietnamese primary-school handwriting fonts based on the standard letterforms in Decision 31/2002/QD-BGDDT of the Vietnamese Ministry of Education and Training. They are designed for parents and teachers preparing handwriting worksheets, flashcards, lesson plans, and exercises.

![Xoan, Sao Mai Tap Viet and the dashed tracing style set in Vietnamese](documentation/readme-1.png)

The fonts are built from the stroke data of the [Tap viet chu dep](https://luyenchudep.github.io) web application. The current release provides unconnected letterforms; connected cursive joining will be added in a future release. For a fuller overview of the project, see [`documentation/ARTICLE.en_us.html`](documentation/ARTICLE.en_us.html).

## Font families

The repository includes two main families—**Sao Mai Tap Viet** (monoline) and **Xoan** (thick-and-thin)—each paired with a dashed tracing companion family (12 TrueType files in [`fonts/ttf/`](fonts/ttf/)):

| Family | Style | File | Notes |
|---|---|---|---|
| **Sao Mai Tap Viet** | Regular | `fonts/ttf/SaoMaiTapViet-Regular.ttf` | Monoline upright |
| **Sao Mai Tap Viet** | Italic | `fonts/ttf/SaoMaiTapViet-Italic.ttf` | Monoline, 15° slant |
| **Sao Mai Tap Viet** | Bold | `fonts/ttf/SaoMaiTapViet-Bold.ttf` | Monoline bold upright |
| **Sao Mai Tap Viet** | Bold Italic | `fonts/ttf/SaoMaiTapViet-BoldItalic.ttf` | Monoline bold, 15° slant |
| **Sao Mai Tap Viet Net Dut** | Regular | `fonts/ttf/SaoMaiTapVietNetDut-Regular.ttf` | Monoline dashed upright for tracing |
| **Sao Mai Tap Viet Net Dut** | Italic | `fonts/ttf/SaoMaiTapVietNetDut-Italic.ttf` | Monoline dashed, 15° slant, for tracing |
| **Xoan** | Regular | `fonts/ttf/Xoan-Regular.ttf` | Thick-and-thin upright |
| **Xoan** | Italic | `fonts/ttf/Xoan-Italic.ttf` | Thick-and-thin, 15° slant |
| **Xoan** | Bold | `fonts/ttf/Xoan-Bold.ttf` | Thick-and-thin bold upright |
| **Xoan** | Bold Italic | `fonts/ttf/Xoan-BoldItalic.ttf` | Thick-and-thin bold, 15° slant |
| **Xoan Net Dut** | Regular | `fonts/ttf/XoanNetDut-Regular.ttf` | Thick-and-thin dashed upright for tracing |
| **Xoan Net Dut** | Italic | `fonts/ttf/XoanNetDut-Italic.ttf` | Thick-and-thin dashed, 15° slant, for tracing |

### Thien Ly

![Thien Ly specimen: Vietnamese alphabet, tone marks and digits](documentation/thien-ly-1.png)

**Thien Ly** (*Thiên Lý*, named after the Tonkin jasmine flower) is a connected pointed-pen script in one style, Regular (`fonts/ttf/ThienLy-Regular.ttf`). It is separate from the primary-school families above and is meant for adults practising ornamental handwriting and for invitations, titles and certificates.

- Drawn from original stroke centerlines; the letters slant 37 degrees and use 2000 units per em.
- Letters join automatically, including after `o`, `b`, `v` and `w` (`calt`), with pair spacing (`kern`) and combining-mark positioning (`mark`, `mkmk`).
- Full Vietnamese in both precomposed and combining Unicode, and the GF Latin Core character set.

## Download

- Download a packaged `.zip` archive from the [Releases](https://github.com/luyenchudep/tap-viet-fonts/releases) page.
- Or download individual `.ttf` files directly from the [`fonts/ttf/`](fonts/ttf/) directory.

## Specimen

Preview all 12 styles and test typing on a 4-square primary-school ruling grid in the online specimen:

https://luyenchudep.github.io/tap-viet-fonts/documentation/mau.html

You can also open [`documentation/mau.html`](documentation/mau.html) locally in a browser.

## Character set

Each font contains 432 glyphs with full Google Fonts **GF Latin Core** coverage (version 1.000):

- Full Vietnamese coverage and accented letters for most European Latin-script languages (French, German, Spanish, Portuguese, Italian, Polish, Czech, Turkish, Romanian, Nordic and Baltic languages, and more).
- Basic Latin letters (`a–z`, `A–Z`), digits (`0–9`), common punctuation, and extended letters and symbols: `ß ẞ Æ æ Œ œ Þ þ ð Ø ø Ł ł`, `« » ‹ › „ ‚ • · ¡ ¿`, `€ £ ¥ ¢ ₫`, `§ ¶ © ® ™ ° × ÷ −`, `ª º`.
- OpenType shaping (`ccmp` and `locl`): combining-mark input (NFD) composes into precomposed characters alongside NFC, `i` and `j` automatically drop their dot under top accents, and Catalan middle dot (`l·l`, `L·L`) is supported.

## Building

The static TrueType fonts in [`fonts/ttf/`](fonts/ttf/) are built from the UFO sources in [`sources/`](sources/) using `gftools builder` and checked with Font Bakery in CI. See [`sources/README.md`](sources/README.md) for instructions on building locally and regenerating the UFO sources from the application stroke data.

## Changelog

- **Thien Ly 1.000 (2 January 2027):** new connected pointed-pen script family. The other families are unchanged.
- **1.000 (5 December 2026):** first complete release. 12 static styles built from UFO sources, GF Latin Core coverage, Bold Italic styles added to both main families.
- **0.200 (5 December 2026):** fonts moved from the web application to this repository; corrected copyright string and vertical metrics.

## Acknowledgments

- Letterforms follow the Vietnamese primary-school handwriting model in Decision 31/2002/QD-BGDDT.
- Built with [gftools](https://github.com/googlefonts/gftools), checked with [Font Bakery](https://github.com/fonttools/fontbakery) and [Fontspector](https://github.com/fonttools/fontspector).
- AI tools (Claude and Gemini) assisted in writing the font-building scripts and in drafting stroke centerlines for the additional Latin characters.

## License

This Font Software is licensed under the SIL Open Font License, Version 1.1. See [`OFL.txt`](OFL.txt) for the full license text. No Reserved Font Name is declared.

## Authors

See [`AUTHORS.txt`](AUTHORS.txt) and [`CONTRIBUTORS.txt`](CONTRIBUTORS.txt).
