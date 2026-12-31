# Chimera EZ-Flash Guide

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                  C H I M E R A G A M I N G                   |
|                                                              |
|  ____   _____        ____   _         _      ____    _   _   |
| | ___| |__  /       | ___| | |       / \    / ___|  | | | |  |
| | |_     / /   ___  | |_   | |      / _ \   \___ \  | |_| |  |
| | |__   / /_  |___| |  _|  | |__   / ___ \   ___) | |  _  |  |
| |____| /____|       |_|    |____| /_/   \_\ |____/  |_| |_|  |
|                                                              |
|          C A R T R I D G E   F I E L D   G U I D E           |
|                  Compiled by ChimeraGaming                   |
|                Documentary review: 2026-12-30                |
+--------------------------------------------------------------+
```
<!-- banner:end -->

**Research in progress.** The first rewrite is a working draft, not a completed reference. Claim-by-claim checking, historical recovery, hardware revision research, and the visual reference library are active. See the [research status](RESEARCH_STATUS.md).

A model-by-model reference for identification, setup, software, saves, features, and repairs. Start by identifying the cartridge. Similar names do not imply compatible update files.

Read the [complete plain-text edition](Resources/Chimera_EZ_Flash_Guide.txt) for a traditional FAQ with boxed titles and a dotted contents list. Browse [community projects](Resources/Community/README.md) for unofficial kernels, themes, tools, and hardware research.

GitHub and the text edition retain the classic ASCII presentation. The website edition uses a separate reading layout with a prominent homepage search across all guide pages. See [local preview instructions](CONTRIBUTING.md#1609).

Use the [photographs and visual references](Resources/Images/README.md) for full-resolution shell, label, PCB, battery and switch comparisons. Captions explain exactly which hardware is shown and which details remain uncertain.

Browse the [visual hardware catalog](Hardware/README.md), narrow down a cartridge with the [identification tool](Hardware/Identify.md), or [compare models and revision entries](Hardware/Compare.md). The [product timeline](Hardware/Timeline.md), [per-model galleries](Hardware/Galleries/README.md), [accessory references](Hardware/Accessories/README.md) and [image credits](Hardware/Image_Credits.md) share reviewed structured records. Historical hardware and unresolved details remain visible.

<a id="0000"></a>
## [0000] Master index

Click a section, or search its bracketed number with Ctrl+F. Model pages have their own numbered contents. The [complete section index](Resources/Section_Index.md) includes every numbered subsection across the reference.

| ID | Section |
| --- | --- |
| [0100](#0100) | Introduction and Getting Started |
| [0200](Models/README.md#0200) | EZ-Flash Model Directory |
| [0300](Docs/Comparisons.md#0300) | Model Comparisons |
| [0400](Docs/Setup.md#0400) | Setup and First Use |
| [0500](Docs/Firmware.md#0500) | Firmware and Kernels |
| [0600](Docs/Directory_Structure.md#0600) | microSD Cards and File Structure |
| [0700](Docs/Save.md#0700) | Saves and Backups |
| [0800](Docs/Gameplay.md#0800) | Gameplay and Features |
| [0900](Tutorials/Cheats.md#0900) | Cheats and Patching |
| [1000](Docs/Theme_Files.md#1000) | Themes and Thumbnails |
| [1100](Docs/Recommended_Tools.md#1100) | Software, Tools and Utilities |
| [1200](Troubleshooting/README.md#1200) | Troubleshooting |
| [1300](FAQ.md#1300) | Frequently Asked Questions |
| [1400](Docs/Glossary.md#1400) | Technical Reference and Glossary |
| [1500](Resources/README.md#1500) | Sources and Resources |
| [1600](CHANGELOG.md#1600) | Revision History and Contributions |

<a id="0100"></a>
## [0100] Introduction and getting started

Applicable models: all. Research window: 2026-12-29 to 2026-12-30. Evidence and access limitations are recorded in the [coverage checklist](Resources/Research/Coverage.md). This is documentary research; no cartridge hardware testing was performed for this revision.

<a id="0101"></a>
### [0101] Choose the correct starting point

1. Open the [model directory](Models/README.md). Compare the shell, cartridge slot, PCB markings, and installed software. A replacement sticker alone cannot identify hardware.
2. Read that model's storage, battery, setup, and save sections. Save timing differs substantially between models.
3. Finish the model's pending save backup. Export I/II/III data with the matching writer/client; for removable-card models, copy the card and saves to another device before changing them.
4. Follow [first use](Docs/Setup.md) and the model-specific update procedure. Never rename another model's firmware to force compatibility.
5. Start with one supported game or a developer's homebrew build. Confirm a save survives a restart before adding a larger library.

| Your question | Where to look |
| --- | --- |
| Which cartridge is this? | [Identification and timeline](Models/README.md), [reference photographs](Resources/Images/README.md) |
| Which card format or kernel file? | [Storage](Docs/Directory_Structure.md), [software directory](Docs/Firmware.md) |
| Can I turn the console off after saving? | [Model-specific save behavior](Docs/Save.md#0702) |
| Does it run GB/GBC or DS games? | [Native and emulated systems](Docs/Gameplay.md#0801) |
| Missing logo, white screen, lost save? | [Symptom index](Troubleshooting/README.md) |
| Where is an unresolved detail recorded? | [Research coverage](Resources/Research/Coverage.md) |

<a id="0102"></a>
### [0102] Reading the evidence

**Officially Documented** means manufacturer or original-developer documentation. **Independently Verified** means documented independent testing with its scope identified. Static source, package and photograph checks establish only the inspected facts; they do not demonstrate physical operation. **Community Reported** is a report without sufficient corroboration. **Unverified**, **Unknown**, and **Not Applicable** remain visible instead of being filled with guesses. [Full definitions](Resources/README.md#1501).

Availability of a download page does not prove that its archive can be retrieved or that its payload matches the label. Manufacturer access failures, retailer-only release information, undated releases, and missing chip specifications are called out explicitly. An exact release day is not inferred from a filename, review date, or old guide title.

<a id="0103"></a>
### [0103] Scope, credits, and maintenance

ChimeraGaming consolidates information created by EZ-FLASH, software developers, hardware researchers, and community contributors. Credit remains with those authors. Each model has its own source list; topic guides cite their technical basis. The [original guide archive](Resources/Archive/README.md) preserves prior writing and remote image references, including material now corrected.

This repository's [custom license](LICENSE) governs its guide text. The former MIT badge contradicted that license and has been removed. Linked software and third-party images retain their own licenses.

Existing document paths are retained wherever possible, including paths containing incorrect historical year labels. The main ChimeraGaming website and its deployment are outside this change. See [contribution rules](CONTRIBUTING.md) and the [research report](Resources/Research/Repository_Review.md).

[Return to Index](#0000) | [Previous Section: revisions](CHANGELOG.md) | [Next Section: model directory](Models/README.md) | [Related Guides](Docs/README.md) | [Sources](Resources/README.md)
