<a id="40800"></a>
# [40800] Hardware data and provenance

[Hardware catalog](README.md) | [Identify a cartridge](Identify.md) | [Compare hardware](Compare.md) | [Timeline](Timeline.md)

The catalog enriches the existing family summaries rather than maintaining a second set of technical claims. Reviewed classification, chronology, host relationships, visual traits and exact photo IDs live in the family Catalog inputs. Generated records share their identifiers across the catalog, galleries, comparison and timeline.

- [Models, revisions, accessories and comparison fields](../Resources/Data/hardware.json)
- [Revision and variant relationships](../Resources/Data/revisions.json)
- [Image origin, verification and reuse permissions](../Resources/Data/image-sources.json)
- [Native software versus conditional console hosts](../Resources/Data/compatibility.json)
- [Firmware and kernel references](../Resources/Data/firmware.json)
- [Date evidence and chronology](../Resources/Data/timeline.json)
- [Source URL registry](../Resources/Data/sources.json)

<a id="40801"></a>
## [40801] Maintenance and validation

Run `scripts/build_hardware_catalog.py` with Pillow/WebP support after reviewed catalog or image changes, then regenerate the reference and text editions. `--check` compares generated files and thumbnail bytes without changing originals. The source ledgers retain access methods and limitations. Data validation checks relationships and required evidence; it does not create physical qualification or image permissions.

<a id="40802"></a>
## [40802] Unknown values and historical compatibility

A null complete revision count means the manufacturing inventory is not established. Zero separately documented entries is not proof of a single revision. Historical host compatibility and a manufacturer listing do not authenticate current production. Platform filters keep native software separate from backward, Slot-2 and conditional host support.
