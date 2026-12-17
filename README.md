# Cube of Metatron

Nine procedural studies of Metatron’s Cube in dark glitch.

- Gallery: https://invisiblemonsters.github.io/cube-of-metatron/
- Companion coin on Zora: https://zora.co/coin/base:0xa08bb06ec0b4261764ec973f17b10b71617d133a
- Base contract: `0xa08BB06ec0b4261764Ec973f17B10b71617D133a`

The gallery is static HTML with no JavaScript or build step. Open `index.html` locally or serve the repository root as static files. Each image links to its full-size original. `art/` contains the nine published 1024 × 1024 PNGs, preserved byte-for-byte from the original gallery.

`gen.py` is the original seeded Pillow generator. It contains a machine-specific output path; point `OUT` at a scratch directory before running it. Re-encoded PNG files can differ in bytes even when the generated pixels match. Keep the originals in `art/` for the gallery.
