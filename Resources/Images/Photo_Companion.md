<a id="1690"></a>
# [1690] Photo reference companion

[Image directory](README.md) | [Text guide](../../README.md) | [Local photo manifest](manifest.json)

The optional photo companion places **20 local photographs with documented reuse terms** on large, uncropped pages beside their captions, revision descriptions, evidence limits, credits and original source links. Its clickable index and PDF outline lead to individual photographs. Where a **Guide lookup** number is shown, search that number in the text guide to find the matching model.

[Download the photo reference PDF](../../output/pdf/Chimera_EZ_Flash_Photo_Reference.pdf) - 22 pages, 60.02 MB. For smaller downloads, use the individual full-resolution photographs in the [image directory](README.md).

The validation build dated **2026-12-30** contains **22 A4 portrait pages** and is **60,024,983 bytes** (about 60.02 MB or 57.24 MiB). The size comes from losslessly embedded decoded RGB photographs. No lossy conversion was used to reduce it. The PDF is built separately; its default destination is `output/pdf/Chimera_EZ_Flash_Photo_Reference.pdf`.

[1691 Rights and evidence limits](#1691) | [1692 Reproduce the companion](#1692) | [1693 Validation](#1693)

<a id="1691"></a>
## [1691] Rights and evidence limits

Photo rights remain separate from the [guide text license](../../LICENSE). The included GBASP photographs have [documented noncommercial reuse terms](https://gbasp.ru/rules-en.html) requiring an active link to the original page. Each PDF photo page retains the manifest's exact credit, rights text, permission link, source-page link and image link. Unknown-rights linked references are excluded.

Original files in `Assets/Reference` remain unchanged. Their manifest alterations statements are retained verbatim. The PDF contains losslessly decoded RGB image samples and the six original ICC profile streams, rather than the original WebP containers as attachments. Display scaling changes printed size without adding detail; the lower-resolution Junior photograph remains soft. Camera dates remain Unknown. A photograph documents its particular sample and does not establish a complete revision inventory, fitted parts on every board, hardware health or a successful repair.

<a id="1692"></a>
## [1692] Reproduce the companion

Run from the repository root:

```text
python scripts/build_photo_companion.py --date 2026-12-30
```

The [builder](../../scripts/build_photo_companion.py) imports ordinary installed **PyMuPDF** and **pypdf** packages. The separate [decoder](../../scripts/photo_decode.py) requires **Pillow with WebP support**. These optional packages are separate from the documentation/site build and `requirements-docs.txt`; neither the text guide nor the normal website build requires them. No dependencies are downloaded or installed by either script.

The decoder normally uses the builder's Python. If another interpreter provides Pillow/WebP support, select it explicitly:

```text
python scripts/build_photo_companion.py --decoder-python /path/to/python --date 2026-12-30
```

Use `--output` to choose another PDF destination and `--work-dir` to choose the private working directory. By default, decoded PNGs, 150 dpi page renders and verification receipts stay under `.guide-tools/photo-companion-public/`. Both scripts expose `--help`. Run without Python's `-O` option so preservation checks remain enabled. The build compares originals against manifest hashes and dimensions and checks the 20-record scope and reuse-term entry points. Review changes to the manifest and source material before rebuilding.

The local validation used Python **3.15.2**, PyMuPDF **2.3** and pypdf **7.4.2**, with Python **3.12.16** / Pillow **13.0.0** for decoding. These are observed local versions, not supported-version pins or compatibility guarantees.

<a id="1693"></a>
## [1693] Validation

The builder checks source hashes before and after the build, all 20 source/PDF decoded-pixel pairs, all six original ICC streams, required manifest text, source/permission URLs, internal index targets, PDF outline destinations, A4 page geometry, text bounds and a 10 pt minimum authored font size. It writes `build-report.json` and `decoder-report.json` in the working directory and renders all 22 pages for visual review. Automated checks do not replace inspecting those latest renders.

Fourteen guide lookup labels match a single model record by name. Six mixed-family or writer-comparison photographs retain their descriptive captions without an assigned model number.

The companion has not been certified for physical printing, PDF/A, tagged accessibility or screen readers. URI strings are checked structurally during the build; this does not perform a new network availability check. The scripts do not execute historical cartridge software or access hardware.
