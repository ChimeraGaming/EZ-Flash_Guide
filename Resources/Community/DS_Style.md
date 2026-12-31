<a id="1524"></a>
# [1524] DS Style, slot. advance and companion tools

[Return to Index](../../README.md#0000) | [Community Directory](README.md) | [Previous Section: Simple](Simple.md) | [Next Section: DSSMM](DSSMM.md)

Applicable Models: exact original Omega/original Omega DE builds and the separately qualified experimental BLUE port below. Kernel source, release metadata and save-layout guidance rechecked 2026-12-30; companion-tool observations retain the dates stated below.

[1525 Kernel builds](#1525) | [1526 Tools and related launcher](#1526) | [1527 Installation and evidence](#1527)

<a id="1525"></a>
## [1525] DS Style kernel builds

Author: **FrankieT19**, with EZ-FLASH, Sterophonick/SimpleLight and other contributors credited in the original source. DS Style replaces the launcher with a DS-inspired interface; it is a custom kernel rather than a stock theme file.

| Exact hardware | Original source and release documentation | Update file |
| --- | --- | --- |
| Original Omega | [Original-Omega source](https://github.com/FrankieT19/omega-ds-style-kernel), [v8.2 release](https://github.com/FrankieT19/omega-ds-style-kernel/releases/tag/v8.2) | `ezkernel.bin` |
| Original Omega DE Rev A/B | [Original-DE source](https://github.com/FrankieT19/omega-de-ds-style-kernel), [v8.2 release](https://github.com/FrankieT19/omega-de-ds-style-kernel/releases/tag/v8.2) | `ezkernelnew.bin` |
| Separate blue DE B / `EZODE-B` | Excluded by the original Omega/DE builds; the author's separate [BLUE Test 7 project](https://github.com/FrankieT19/omega-blue-ds-style-kernel) is experimental | `ezbluekernel.bin` from the separate BLUE release only |
| Air | Not a supported target in the original project documentation reviewed | Do not use an Omega/DE build |

Current original READMEs describe v8.2. Both model-specific release pages were published on **November 13, 2026**, while their currently listed standard ZIP assets were created on **December 22**. The edited release notes attribute that later update to licensing clarification and state that kernel behaviour did not change. These are author-published metadata and statements; the ZIPs were not downloaded, independently hashed or compared in this recheck. [Original-Omega release](https://github.com/FrankieT19/omega-ds-style-kernel/releases/tag/v8.2), [original-DE release](https://github.com/FrankieT19/omega-de-ds-style-kernel/releases/tag/v8.2).

**Separate experimental BLUE port:** FrankieT19's [v8.2 Blue Test 7](https://github.com/FrankieT19/omega-blue-ds-style-kernel/releases/tag/v8.2-blue-test.7) targets the blue PCB marked `EZODE-B`, excluding original Omega and original DE Rev.A/Rev.B. Its [pinned README](https://github.com/FrankieT19/omega-blue-ds-style-kernel/blob/8c9b2258ae1313b24617ff74bbeeae2c78ac74ef/README.md#L1) still requests hardware testing. The release was published **November 13, 2026 at 20:32:53 UTC**; both currently listed ZIP assets retain November 13 metadata. The December 22 note edit describes licensing clarification and no kernel-behaviour change. Source/release metadata was inspected; the BLUE archives were not downloaded or compared with source.

Historical [Blue Test 4](https://github.com/FrankieT19/omega-blue-ds-style-kernel/releases/tag/v8.1-blue-test.4) is marked superseded and explicitly warns that it contains an obsolete firmware updater. The [Test 5 changelog](https://github.com/FrankieT19/omega-blue-ds-style-kernel/blob/8c9b2258ae1313b24617ff74bbeeae2c78ac74ef/CHANGELOG.md#L13) says that updater was removed, and current [Test 7 installation notes](https://github.com/FrankieT19/omega-blue-ds-style-kernel/blob/8c9b2258ae1313b24617ff74bbeeae2c78ac74ef/INSTALL.md#L5) say no firmware updater is included. These are developer-documented distinctions, not compiled-payload inspection or proof of safe transitions between test versions.

Documented features include artwork/carousel views, favourites/recents, language and presentation options, and rebindable supported in-game shortcuts. The original Omega's smaller kernel limit affects customisation options. [The full user guide](https://frankiet19.github.io/omega-de-ds-style-kernel/) controls setup and per-feature requirements.

<a id="1526"></a>
## [1526] Tools and slot. advance

| Project | Original author/source | Exact role |
| --- | --- | --- |
| DS Style Manager | [FrankieT19 browser manager](https://frankiet19.github.io/omega-de-ds-style-kernel/manager/) | Guided installation/preferences/artwork and installed-style management |
| DS Style Customiser | [Source and releases](https://github.com/FrankieT19/ds-style-customiser) | Windows personalised builds; requires its documented Python/devkitPro tools and target-specific source templates |
| DS Style Thumbnail Scraper | [Source and releases](https://github.com/FrankieT19/ds-style-thumbnail-scraper) | Windows artwork generation; DS Style title/box/custom output is separate from the stock thumbnail procedure |
| slot. advance | [FrankieT19 original repository](https://github.com/FrankieT19/slot-advance) | A separate launcher based on slot. and DS Style, with cartridge-label shelves, colours and artwork |

slot. advance's reviewed README documents v1.4.1 with distinct Omega and original-DE packages and explicitly excludes blue DE B. Other cartridge-family ports are documented upstream but do not make those files EZ-FLASH-compatible. Preserve exact filenames and follow the selected package's instructions. Its source was updated through 2026-12-24; this does not certify every feature on every board.

<a id="1527"></a>
## [1527] Installation, maintenance and rollback

Use the package for the identified cartridge. Back up first, copy the contents of its supplied card folder to the card root, then follow its exact updater instructions. Current DS Style release notes explain that existing NOR games with addons may need rewriting for new shortcuts. Back up their saves before doing so.

For **original Omega/original DE**, the original guide's installation section moves existing `IMGS`, `SAVER`, `RTS`, `CHEAT`, `PATCH` and `BACKUP` folders into `SYSTEM`, merging rather than nesting another `SYSTEM` folder. Its troubleshooting section explicitly requires **`SYSTEM/SAVER`**; a root-level `SAVER` folder is not used by DS Style. Optional backups are at **`SYSTEM/BACKUP`**. Finish any pending save operation before making the external copy. [Original guide source, installation, folder tree and save troubleshooting](https://github.com/FrankieT19/omega-de-ds-style-kernel/blob/f28111b64d1e27e3f68ca0aa07ae027bea5ccbf7/docs/index.html).

Keep the previous kernel and save layout. For reverting, the guide first backs up the current **`SYSTEM/SAVER`** and other newer files, then restores the stock layout using the pre-installation backup and installs the exact model's official kernel. Preserve personal files when merging or removing custom support files. Artwork/settings migration and low-level firmware are separate; restoring the launcher does not establish a firmware downgrade. [Original guide, Uninstall DS Style](https://frankiet19.github.io/omega-de-ds-style-kernel/#uninstall), [common migration steps](README.md#1516).

For **BLUE Test 7**, finish the stock pending save backup and preserve the complete card externally first. Its own INSTALL places `ezbluekernel.bin` and `SYSTEM/` side by side at the card root, using Mode A and R at power-on. It tells users to **copy** a stock ordinary save from `SAVER/` to `SYSTEM/SAVER/`, retaining the original. On return to stock, preserve newer `SYSTEM/SAVER/` progress before restoring backups; install the official BLUE kernel and restore the stock card layout. Reflashing does not undo NOR changes or establish a firmware downgrade. Historical Test 1/2 notes explicitly requested working stock K1.02/FW3 first; the shorter current INSTALL does not prove a universal installed-version minimum or older-firmware compatibility. [Current BLUE INSTALL](https://github.com/FrankieT19/omega-blue-ds-style-kernel/blob/8c9b2258ae1313b24617ff74bbeeae2c78ac74ef/INSTALL.md), [historical Test 2 requirements and rollback limits](https://github.com/FrankieT19/omega-blue-ds-style-kernel/releases/tag/v8.1-blue-test.2).

**Community Reported:** [Lelisvaldo's December 4 issue](https://github.com/FrankieT19/omega-blue-ds-style-kernel/issues/1) describes Test 7 launcher artwork failures on an identified BLUE cartridge and GBA SP; the prior stock firmware was explicitly unknown. A [December 7 commenter](https://github.com/FrankieT19/omega-blue-ds-style-kernel/issues/1#issuecomment-7483244747) reports GBA-only versus DS behaviour without a complete version/console matrix. These are launcher-use reports, not validation of saves, RTS, Mode B RAM, installation/rollback safety or stock-kernel behaviour.

The original repositories' observed 2026-12-22 commits clarify licensing; they do not establish a new functional release. Developer documentation is primary evidence for supported targets, features and requirements. This guide did not install the kernels, run companion applications or verify physical hardware. Project bugs belong in the author's reporting channels linked from the [homepage](https://frankiet19.github.io/omega-de-ds-style-kernel/project/).
