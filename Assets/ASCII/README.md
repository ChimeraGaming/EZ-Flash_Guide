<a id="1540"></a>
# [1540] Original text-art title cards

[Return to Index](../../README.md) | [Previous Section: Sources](../../Resources/README.md) | [Next Section: Contributions](../../CHANGELOG.md)

Applicable models: the 19 actual cartridge model pages in the model data. Related: [model directory](../../Models/README.md), [complete section index](../../Resources/Section_Index.md). Reviewed 2026-12-29.

<a id="1541"></a>
## [1541] Design and attribution

The guide's main title and each device's title card are original text art made for this repository. They use large conventional outline capitals drawn with slashes, backslashes, underscores and vertical strokes inside simple boxes. No game-logo art, third party ASCII composition, external font or uploaded image was copied or converted.

The lettering and borders are decorative. They are not PCB diagrams, dimensional drawings or pinouts. Device names remain ordinary text in the page heading. All technical identification and specifications belong in the sourced model sections below the artwork.

<a id="1542"></a>
## [1542] Readability and accessibility

Every title card uses printable ASCII. Cards target 64 columns, expanding only when a longer readable word needs it, with a hard limit of 76 columns. Main and device cards take 12-13 rows. Fenced `text` blocks preserve spacing on GitHub and MkDocs; narrow screens may scroll the block horizontally. The page title, numbered contents and navigation remain usable independently of the artwork.

Original source text is stored in [main.txt](main.txt) and one numbered text file for each model, such as [20600.txt](20600.txt) for OMEGA. The ordinary page heading gives the complete product name even when the large lettering uses a shorter label such as OMEGA DE or OMEGA B.

<a id="1543"></a>
## [1543] Regenerate the artwork

The source is [scripts/add_banners.py](../../scripts/add_banners.py). It reads the four reviewed model datasets and inserts one fenced banner immediately after the existing level-one title. The `banner:start` and `banner:end` comments identify the generated block. Re-running the command replaces that block rather than duplicating it.

```text
python scripts/build_reference.py
python scripts/add_banners.py
python scripts/add_banners.py --check
```

The banner script writes only the main README, actual model pages and this folder's generated `.txt` artwork. Kernel histories, the historical source archive and ambiguous-name disambiguation pages receive no device title card. Add an explicit title/family entry to the script when a new actual model is added to the datasets.

<a id="1544"></a>
## [1544] Sources and maintenance

The artwork was composed directly in this repository; no external artwork source is required. Model names and page IDs come from [legacy data](../../Resources/Data/legacy.json), [modern data](../../Resources/Data/modern.json), [GB/DS data](../../Resources/Data/ds_gb.json) and [additional historical data](../../Resources/Data/additional.json). Those records link the technical evidence. The repository's [license](../../LICENSE) applies to this contribution.

Keep text art within the width limit, retain the plain-text product heading and avoid inserting release, compatibility or completion claims into decorative art. A documentary review date does not certify hardware testing or complete research coverage.
