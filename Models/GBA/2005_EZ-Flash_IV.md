<a id="20400"></a>
# [20400] EZ-Flash IV

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|                        ___  __     __                        |
|                       |_ _| \ \   / /                        |
|                        | |   \ \ / /                         |
|                        | |    \ V /                          |
|                       |___|    \_\                           |
|                                                              |
|                         EZ-FLASH IV                          |
|                   MODEL REFERENCE [20400]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable Models: EZ-Flash IV; only the revisions identified below.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash III](2005_EZ-Flash_III.md) | [Next Section: EZ-Flash Reform](2017_EZ-Flash_Reform.md)

Each category is evaluated separately. **Unknown** means no reliable value was located; **Unverified** means a claim or compatibility question remains unresolved. No hardware testing was performed for this guide.

Page contents:

- [20401] [Overview](#20401)
- [20402] [Product History](#20402)
- [20403] [Release Date](#20403)
- [20404] [Hardware Revisions](#20404)
- [20405] [Cartridge Identification](#20405)
- [20406] [PCB Identification](#20406)
- [20407] [Supported Consoles](#20407)
- [20408] [Supported Game Systems](#20408)
- [20409] [Technical Specifications](#20409)
- [20410] [Hardware Components](#20410)
- [20411] [Memory Specifications](#20411)
- [20412] [Storage Compatibility](#20412)
- [20413] [Battery Information](#20413)
- [20414] [Power Consumption](#20414)
- [20415] [Real-Time Clock](#20415)
- [20416] [Firmware History](#20416)
- [20417] [Kernel History](#20417)
- [20418] [Official Downloads](#20418)
- [20419] [Required Software](#20419)
- [20420] [Initial Setup](#20420)
- [20421] [Firmware Installation](#20421)
- [20422] [Firmware Recovery](#20422)
- [20423] [Directory Structure](#20423)
- [20424] [Installing Games](#20424)
- [20425] [Launching Games](#20425)
- [20426] [Save Management](#20426)
- [20427] [Save File Formats](#20427)
- [20428] [Save Backup and Restoration](#20428)
- [20429] [Cheat Support](#20429)
- [20430] [Theme Support](#20430)
- [20431] [Thumbnail Support](#20431)
- [20432] [Save State Support](#20432)
- [20433] [Soft Reset Support](#20433)
- [20434] [Sleep Mode Support](#20434)
- [20435] [Rumble Support](#20435)
- [20436] [Link and Multiplayer Compatibility](#20436)
- [20437] [Emulation Support](#20437)
- [20438] [Homebrew Compatibility](#20438)
- [20439] [Additional Features](#20439)
- [20440] [Known Issues](#20440)
- [20441] [Limitations](#20441)
- [20442] [Troubleshooting](#20442)
- [20443] [Hardware Repairs](#20443)
- [20444] [Frequently Asked Questions](#20444)
- [20445] [Related Guides](#20445)
- [20446] [Sources](#20446)
- [20447] [Last Verified Date](#20447)

<a id="20401"></a>
## [20401] Overview

EZ-Flash IV is a removable-storage flash cartridge with GBA execution memory and battery-backed pending saves. Original full-size units use miniSD; later full-size revisions use microSD. [Brakken, EZ-Flash IV review, May 2006](https://www.ds-lite.com/flash/ez-flash-4.htm)

<a id="20402"></a>
## [20402] Product History

IV replaced III's internal NAND library with removable miniSD, removing the PC writer requirement. It originally served both GBA and historical DS-mode configurations; later full-size microSD revisions and 2.x kernels focused on GBA use. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="20403"></a>
## [20403] Release Date

The original Chinese announcement prints **2006-04-15 01:49** and schedules shipments to begin **April 21**, followed by general sale on **April 25**. These are the manufacturer's announced plans; an independently established actual first-sale day remains Unknown. The same article describes the microSD Lite as still in development. [Original IV announcement and planned shipment/sale dates](http://web.archive.org/web/20060615194053id_/http://www.ezflash.cn:80/cn/article.asp?id=34).

The manufacturer's August 31 retrospective confirms an April 2006 debut. Dirtie's independent review was published May 18 and subsequently updated July 13, so its later software details must not all be dated to May. The retained `2005_` URL is a historical path, not a verified release year. [Original manufacturer retrospective](http://web.archive.org/web/20061109073954id_/http://www.ezflash.cn:80/en/article.asp?id=39); [Dirtie's review](https://gbatemp.net/threads/ez-flash-iv-review.32250/).

**Manufacturer lifecycle status, checked January 1, 2027:** the [Products index](https://www.ezflash.cn/products/) and [IV product page](https://www.ezflash.cn/product/ez-flash-iv/) label IV **discontinued**. The latter visibly pictures the later black `MICROSDHC` cartridge and lists MicroSDHC support up to 32 GB, alongside a separately labelled old-white-miniSD upgrade notice. The status therefore includes the later product presentation; it does not establish the last manufacturing day of each PCB, support end or remaining dealer stock.

<a id="20404"></a>
## [20404] Hardware Revisions

| Hardware | Storage | Compatibility note |
| --- | --- | --- |
| Original full-size IV | miniSD | Early loader needs FAT16/standard-capacity update media |
| Later full-size IV | microSD | Later SDHC-capable kernel family |
| IV Lite family | microSD | Separate pages; Compact differs substantially |

Shell colour alone does not identify all internal revisions. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/); [MiniSD update and SDHC discussion, 2021](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/)

<a id="20405"></a>
## [20405] Cartridge Identification

Standard GBA-size IV label. Original cards have a miniSD opening, later versions a microSD opening. A microSD inside a miniSD adapter does not turn an original board into the later microSD revision. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

The [manufacturer’s native-microSD product page](http://web.archive.org/web/20150213041028id_/http://www.ezflash.cn:80/ez-flash-iv-microsd/) advertised 2–32 GB cards and a preinstalled 1.75 kernel by February 13, 2015. Its photographs explicitly label the full-size **MicroSD version**, with `MICROSDHC` on the cartridge. This is an advertisement bound, not an exact first-sale date or a specification for the original miniSD board. [Inspected exterior and packaging references](../../Resources/Images/Legacy.md#1564).

<a id="20406"></a>
## [20406] PCB Identification

A comprehensive official PCB marking/revision cross-reference was not located. Preserve clear photographs of both sides, connector, battery, PSRAM and NOR markings. Use the hardware photographs in [Brakken, EZ-Flash IV review, May 2006](https://www.ds-lite.com/flash/ez-flash-4.htm). A printed PCB date does not by itself establish a manufacturing or launch date.

Asie's [independent notes](https://wiki.asie.pl/doku.php?id=flashcart:ezflash#ez402tf_20140814) report `EZ402TF 2014.08.14`. New paired source evidence now ties that code to one native-microSD unit: [FAST6191's report published February 10, 2015](http://web.archive.org/web/20150212101011id_/http://gbatemp.net:80/threads/new-ez4-sdhc-in-house-at-gbatemp.381182/) identifies a maker-sent sample, and its unchanged [component-side photograph](http://web.archive.org/web/20150505151831id_/http://s2.filetrip.net/p/46/256202-EZ4%20new%20PCB%20Back%201.JPG.big.jpg) clearly shows the blue board code while the [opposite-side photograph](http://web.archive.org/web/20150505140536id_/http://s2.filetrip.net/p/46/256205-EZ4%20new%20PCB%20pins%202.JPG.big.jpg) shows the native microSD socket. Full IC suffixes are faint and remain the reviewer's transcriptions, not independently complete pixel readings.

The [component comparison](http://web.archive.org/web/20150505132217id_/http://s2.filetrip.net/p/46/256200-EZ4%20old%20and%20new%20comp%201.JPG.big.jpg) and [socket/battery comparison](http://web.archive.org/web/20150505150822id_/http://s2.filetrip.net/p/46/256201-EZ4%20old%20and%20new%20comp%202.JPG.big.jpg) place that blue sample above an original green miniSD board marked `EZ402 2006.03`. These are two comparison units, not a complete revision register. The printed board dates, February 2015 report, May 2015 image captures and exact first-sale date are separate; neither marking authenticates the family's launch or every later board's firmware compatibility.

<a id="20407"></a>
## [20407] Supported Consoles

GBA, GBA SP, Game Boy Micro and original DS/DS Lite GBA slots with the appropriate shell. DSi/3DS have no GBA slot. [Brakken, EZ-Flash IV review, May 2006](https://www.ds-lite.com/flash/ez-flash-4.htm)

<a id="20408"></a>
## [20408] Supported Game Systems

Native GBA. Historical DS-mode loading is documented for the early IV/Lite range, requiring its old loader, EZ4Client and a suitable DS boot environment. It does not follow that a modern GBA kernel retains every old DS feature. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="20409"></a>
## [20409] Technical Specifications

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. [Brakken, EZ-Flash IV review, May 2006](https://www.ds-lite.com/flash/ez-flash-4.htm). No RTC is documented for the IV/Reform family. Do not copy the larger Deluxe capacities to standard IV, Lite or Reform.

<a id="20410"></a>
## [20410] Hardware Components

Memory-card interface, loader/control logic, game-execution memory where fitted, battery-backed save memory and GBA/Slot-2 connector. Manufacturer board schematics and a full bill of materials were not located.

<a id="20411"></a>
## [20411] Memory Specifications

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. [Brakken, EZ-Flash IV review, May 2006](https://www.ds-lite.com/flash/ez-flash-4.htm). The original 2007 family manual describes **4 Mbit (512 KiB) SRAM** for its historical save workflow; this is a manufacturer family-level specification, not verification of every later board. Exact loader and revision-specific fitted parts remain gaps. [Original manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip), section 3.3. Mbit values describe bits; divide by eight for the corresponding nominal MiB capacity.

For the identified native-microSD sample, [FAST6191 reports](http://web.archive.org/web/20150212101011id_/http://gbatemp.net:80/threads/new-ez4-sdhc-in-house-at-gbatemp.381182/) **16 MiB PSRAM and 32 MiB usable game NOR**. He transcribes `Spansion 71WS512ND0BFWEP` and `M6MGT321S4TP`; complete suffixes are not independently legible in the source photographs. [Asie's component notes](https://wiki.asie.pl/doku.php?id=flashcart:ezflash#ez402tf_20140814) assign 512 Mbit (64 MiB) NOR plus 128 Mbit (16 MiB) PSRAM to `S71WS512ND0`, and 32 Mbit (4 MiB) NOR plus 4 Mbit (512 KiB) SRAM to the M6M part. Those physical package densities are distinct from the reviewer's usable 32 MiB game-NOR allocation; they are not added into a guessed usable total or extended to every IV/Lite board.

The acquired [Renesas `M6MGB/T321S4TP` datasheet mirror](https://www.radioradar.net/en/files.html?fid=547937), page 1, independently specifies **32 Mbit NOR flash plus 4 Mbit SRAM**. It checks the attributed part's nominal component densities, not an EZ-Flash manufacturer BOM, an independently confirmed fitted suffix or the exact loader allocation. The photograph/reviewer linkage and component-document specification retain those separate evidence limits.

<a id="20412"></a>
## [20412] Storage Compatibility

Original miniSD units booted from FAT16 standard-capacity cards. Community-supported upgrade reports document FAT32 SDHC use after a suitable kernel update. Later microSD boards use the SDHC-capable software family. Original-card update and normal operation are different cases. [MiniSD update and SDHC discussion, 2021](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/)

<a id="20413"></a>
## [20413] Battery Information

Battery-backed pending saves are documented, but exact cell chemistry and mounting vary by board and are not safely inferred from the shell. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/). Inspect the existing cell and circuit before repair. Do not fit a non-rechargeable replacement to an unidentified charging circuit.

In the same [2015 native-microSD review](http://web.archive.org/web/20150212101011id_/http://gbatemp.net:80/threads/new-ez4-sdhc-in-house-at-gbatemp.381182/), the author identifies the sample's cell as `CR2025`. The [unchanged socket-side photo](http://web.archive.org/web/20150505140536id_/http://s2.filetrip.net/p/46/256205-EZ4%20new%20PCB%20pins%202.JPG.big.jpg) shows a Maxell/JAPAN cell under a metal tab, with part of the curved type marking covered. The lower original-miniSD cell in the [comparison](http://web.archive.org/web/20150505150822id_/http://s2.filetrip.net/p/46/256201-EZ4%20old%20and%20new%20comp%202.JPG.big.jpg) clearly reads `Panasonic VL2020`. These are per-unit observations; they do not establish charging circuitry, a safe replacement prescription or the cell fitted to every IV board.

<a id="20414"></a>
## [20414] Power Consumption

Unknown in mA under a documented, comparable test. No measurement was performed for this guide. Product power-saving descriptions do not establish handheld battery runtime; console model, screen modifications, volume and battery condition change the result.

<a id="20415"></a>
## [20415] Real-Time Clock

Unsupported in the documented IV hardware design; Reform retains this limitation. An RTC ROM patch changes game behavior but does not add hardware timekeeping. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="20416"></a>
## [20416] Firmware History

The user-installed EZ4 loader is commonly called kernel or firmware in old documentation. A separately numbered FPGA/firmware update series was not verified. The update filename `ezfla_up.bin` alone does not establish hardware compatibility.

<a id="20417"></a>
## [20417] Kernel History

The 1.x branch used EZ4Client processing. The 2.x branch added onboard patching and later GSS controls. Community documentation identifies 2.05 as the last official release, and the manufacturer Legacy tab read on December 30, 2026 lists 2.05 and 1.78; see the access and inspected-package distinctions below. [Community EZ4 kernel documentation and tooling](https://github.com/pejal-git/ez4-kernel) See [EZ4 software history](Kernel_Updates/2005_EZ-Flash_IV.md).

<a id="20418"></a>
## [20418] Official Downloads

Original entry points: [manufacturer downloads](https://www.ezflash.cn/download/) and [EZ4 tutorial](https://www.ezflash.cn/ez4quicktutorial.html). Earlier automatic requests were blocked; the English Legacy download tab and tutorial were subsequently read through the ordinary browser on **2026-12-30**. The tab lists EZ4 Kernel **2.05** and **1.78**. The [archived tutorial](http://web.archive.org/web/20170726022809/http://www.ezflash.cn:80/ez4quicktutorial.html) and [official-origin 2.05 package](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip) were retrieved separately. A current listing and inspected archive bytes are distinct evidence; the exact first-publication day and full original 2.05 changelog remain Unknown.

The inspected ZIP contains `KEYSET.CFG`, `ez4quicktutorial.html` and `ezfla_up.bin`. The update binary SHA-1 is `2884e3e622f100250660bc2810245ba552b90cdb`; this identifies the reviewed payload, not every archive using the same filename. No update was executed. Use the exact hardware entry and preserve the installed kernel before writing.

<a id="20419"></a>
## [20419] Required Software

A card reader and matching EZ4 kernel. Kernels before 2.00 generally use EZ4Client to patch GBA games before transfer; modern 2.x GBA workflows process clean games on the cartridge. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="20420"></a>
## [20420] Initial Setup

1. Boot the current cartridge once, without skipping any pending save backup.
2. Copy the entire card to a PC and keep a second backup of `SAVER`.
3. Identify the exact board/variant and installed loader version.
4. Use a spare supported card for experiments; do not format the only working card.
5. For 2.x GBA use, choose the documented matching EZ4 package and supported FAT32 media.
6. Add one known-working homebrew program or personal dump, then test launch and save persistence.
7. Restart to the menu and let the pending save backup finish before inspecting files.

Success is a stable browser and a save that survives a complete backup/reload cycle. For Compact, use a compatible historical DS-mode test rather than a GBA game.

<a id="20421"></a>
## [20421] Firmware Installation

**Back up pending saves and the full card first.** Place the matched package's `ezfla_up.bin` at the card root, boot into GBA mode while holding `R`, and keep power stable until the update completes. Confirm the displayed version before removing the installer. Original miniSD update media can need standard-capacity FAT16 even when normal operation after updating uses FAT32 SDHC. Follow the exact package readme, not a generic formatting rule. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/); [MiniSD update and SDHC discussion, 2021](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/)

<a id="20422"></a>
## [20422] Firmware Recovery

If the update loader still runs, a known-good matching installer and a supported spare card may recover a damaged menu. First test contacts, media and the actual variant. An unsuccessful update does not justify cross-flashing another model. If the loader never starts, no universal safe recovery method was verified; retain the failed package/version details and seek board-specific repair evidence.

<a id="20423"></a>
## [20423] Directory Structure

```text
/
|-- ezfla_up.bin       # matched installer, only while updating
|-- KEYSET.CFG        # optional 2.x GSS settings
|-- GBA/              # chosen library folder; not for Compact
|   `-- Example.gba
|-- PATCH/            # generated by supported 2.x kernels
`-- SAVER/
    `-- Example.sav
```

`SAVER` is documented by historical reviews and later setup research. The official 2.05 ZIP's tutorial literally says `SAVE`, while its update binary contains `/SAVER` at byte offset 5996. This is a source conflict, not an instruction to rename a working folder. Static strings support the path but do not replace a hardware test. Preserve both folders if they already exist, identify the installed kernel and confirm where its newest `.sav` actually appears. [Official-origin reviewed package](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip); [setup research](https://gbasp.ru/ezflash4-en.html). Legacy DS and custom-kernel layouts can differ.

<a id="20424"></a>
## [20424] Installing Games

On a verified 2.x GBA kernel, copy clean `.gba` files into a chosen folder. The first launch creates patch data. For game files requiring conversion on older kernels, use the matching EZ4Client and keep the clean source and patched output separate. If replacing a modified ROM under the same filename, back up and remove only its corresponding generated patch so it can be rebuilt. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

**Historical EZ4Client workflow:** transfer both the prepared game and the client's generated `saver/<game-basename>.sav` to the card. Preserve an existing save before processing the same game again. The original manual says this matching file is required for backup and loading; deleting or omitting it can lose progress. This save-stub requirement belongs to the older client/loader workflow, not a requirement to create blank saves manually on 2.x. [Original family manual, sections 2.2 item 6 and 3.3](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

**Compatible homebrew and emulators:** the original family manual directs homebrew, emulator and MoonShell builds to be copied directly, without EZ4Client conversion. Follow the program author's loader/build and supporting-file requirements. This is a separate path from client-prepared games and their generated saves. [Original manual, section 2.2 item 2 and section 2.4.1](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

<a id="20425"></a>
## [20425] Launching Games

Standard IV, Lite and Reform have a 16 MiB PSRAM ceiling; use NOR for larger supported games. In the GBA browser `A` launches to PSRAM and `SELECT` writes to NOR. Do not interrupt NOR writes. Legacy NOR management removes the newest entry first; `START` can erase all NOR contents. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="20426"></a>
## [20426] Save Management

The game updates battery-backed save memory, not a file on the card during gameplay. On the next loader startup, the pending save is copied to `SAVER`. Save in-game, let the game finish, restart into the menu, and wait for backup. In the GBA loader, `L` can skip backup; do not hold it during this step. A battery failure can lose the newest unbacked progress. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/); [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

**Early 2006 loader boundary:** the original May 24 update entry adds long filenames only in NDS mode and warns owners to complete the pending NDS save backup there before switching to GBA mode. The May 25 entry adds long filenames on both sides. Both describe migrating old short-name saves to the complete matching game basename, with a PC backup before renaming. Keep the old filename and untouched copy until the migrated save loads correctly. This warning applies to those historical versions. [Original dated update collection](http://web.archive.org/web/20060615194304id_/http://www.ezflash.cn:80/cn/article.asp?id=42), May 24/25 entries.

<a id="20427"></a>
## [20427] Save File Formats

Normal raw `.sav` files are associated with the game basename under `SAVER`. Original save type may be SRAM, EEPROM or FLASH but is handled by the loader/client patch. Exact padded length depends on the game/client/kernel; preserve the original and compare a newly generated save before conversion. A fixed 128 KiB rule for every game was not verified.

<a id="20428"></a>
## [20428] Save Backup and Restoration

1. Export the current in-game save before changing games, replacing a battery, updating software or repairing storage.
2. Keep an untouched copy and a second dated copy on another device.
3. Associate each file with the exact game and ROM revision.
4. Restore a copy through the correct client or documented save location.
5. Load the game and verify progress before replacing any other backup.

**Never delete or overwrite the only copy of a save.** Save states and normal battery saves are different formats. See [save management](../../Docs/Save.md).

<a id="20429"></a>
## [20429] Cheat Support

The original EZ4Client family manual documents choosing a compatible `.cht` file and patching supported GBA games. This is client-side cheat preparation, distinct from later GSS and a runtime Omega cheat browser. No universal cheat-code conversion accuracy is established. Test clean games and untouched saves while diagnosing compatibility. [Original 2007 manufacturer client/manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip), section 2.2.

<a id="20430"></a>
## [20430] Theme Support

EZ4 custom skins normally modify a complete `ezfla_up.bin`, so installing a skin can also change the loader version. Check the supported board and underlying kernel version before flashing. No verified generic `THEMES` folder or interchangeable Omega theme format. [Community EZ4 kernel documentation and tooling](https://github.com/pejal-git/ez4-kernel)

<a id="20431"></a>
## [20431] Thumbnail Support

Unsupported in the documented stock menu. Omega thumbnail folders and image specifications do not apply to this cartridge.

<a id="20432"></a>
## [20432] Save State Support

Unsupported as a documented stock EZ4 feature. Do not confuse ordinary saves, sleep, soft reset or a GBA emulator's own save states with a cartridge-wide state engine.

<a id="20433"></a>
## [20433] Soft Reset Support

Historical EZ4Client patches use **Up+L+A+B** for GBA reset and **A+B+Select+Start** for supported DS reset, according to the original family manual. GBA keys can be customized up to four buttons; DS keys cannot in that documented client. [Original 2007 manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip), section 2.2.

Later stock 2.02+ GSS has a different GBA default, **L+Up+B**. GSS configuration and modern kernel compatibility must be checked for the exact board. Do not assume that one combination applies to every kernel or already-patched game.

<a id="20434"></a>
## [20434] Sleep Mode Support

GSS provides software sleep on compatible games. Documented defaults: `L + R + Start` enters sleep and `Start + Select` wakes. `KEYSET.CFG` can configure supported kernels. Bypass GSS to diagnose hangs. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="20435"></a>
## [20435] Rumble Support

Unsupported as a built-in cartridge feature. Do not confuse this cartridge with the EZ-Flash 3-in-1 expansion pack.

<a id="20436"></a>
## [20436] Link and Multiplayer Compatibility

GBA link behavior depends on the game and patch; DS/DS Lite cannot provide a GBA cable port. Historical DS Download Play/Wi-Fi compatibility is separate and incomplete. Games dependent on unusual original-cartridge accessories require additional research. The cartridge is not an Omega DE-style Mode B link/rumble expansion.

<a id="20437"></a>
## [20437] Emulation Support

Use standalone GBA emulator compilations for GB/GBC/NES and other systems. Stock IV/Reform does not offer Omega's built-in emulator browser. The compiled file must fit the execution memory. Emulator-specific save behavior needs the emulator readme. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="20438"></a>
## [20438] Homebrew Compatibility

GBA executables generally use the normal GBA loader, subject to save and patch compatibility. Historical DS homebrew may require `.ds.gba` builds and the older DS loader; modern raw `.nds` support must not be assumed. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

The manufacturer released **EZ4FATLIB on 2006-09-15** for DS-homebrew SD access and explicitly named IV, Lite, Deluxe and Compact. This is historical DS-library support, not proof every modern kernel or SDHC mode works on every variant. [Original EZ4FATLIB announcement](http://web.archive.org/web/20070111133911id_/http://www.ezflash.cn:80/en/article.asp?id=40).

<a id="20439"></a>
## [20439] Additional Features

The old GBA loader includes text-viewer and Mines functions. Later kernels add onboard patch caching and configurable GSS. These menu utilities do not imply native GB/GBC or DS compatibility. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="20440"></a>
## [20440] Known Issues

Possible failures include card/adapter detection, old generated patches, optional reset-patch conflicts, lost pending saves and exhausted save batteries. Do not label PSRAM or NOR defective without repeating the failure across clean games, supported cards and another compatible console.

<a id="20441"></a>
## [20441] Limitations

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. No hardware RTC, stock cartridge-wide states, direct-to-card saves or built-in rumble. The pending save depends on battery retention until the next loader backup.

<a id="20442"></a>
## [20442] Troubleshooting

| Symptom | Reversible diagnosis | Safe next action |
| --- | --- | --- |
| Missing Nintendo logo | Test clean contacts and another compatible console | Keep card and saves unchanged |
| Card/FAT error | Confirm card format and revision; test a spare card/adapter | Back up before formatting any original media |
| PSRAM space error | Compare uncompressed file size with this model's capacity | Use NOR only on a GBA-capable variant |
| NOR space error | Inspect existing NOR library | Preserve games and saves before any erase |
| Crash after ROM update | Test clean original and optional patches off | Back up then rebuild only matching generated patch |
| Latest save missing | Restart without skipping backup | Stop launching other games; copy surviving files |
| Settings reset | Inspect save-battery retention | Back up before board-specific battery work |

Repeated failure across cards and consoles raises a hardware possibility, not a confirmed chip diagnosis. For Compact, rejection of ordinary GBA software is expected behavior.

<a id="20443"></a>
## [20443] Hardware Repairs

Start by cleaning accessible contacts with the console off and checking the shell and connectors. Back up saves before opening the cartridge. A board photograph, component marking and measured fault are needed before selecting a replacement part. No complete manufacturer repair schematic was located. Do not treat a blank screen alone as proof that a particular chip has failed.

<a id="20444"></a>
## [20444] Frequently Asked Questions

**Why does the battery not give me a clock?** Save retention and RTC are different functions. This family has pending save memory but no documented hardware RTC.

**Must I return to the menu before powering off?** The battery normally retains the pending save through shutdown. You must still boot the loader and finish its backup before removing the card, changing games or relying on a file backup. A failing battery changes that risk.

**Are all IV variants identical?** No. Deluxe has more execution memory, Compact lacks ordinary GBA support, and the old Lite boards have their own compatibility questions.

<a id="20445"></a>
## [20445] Related Guides

[Setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [directory structures](../../Docs/Directory_Structure.md), [tools](../../Docs/Recommended_Tools.md), [troubleshooting](../../Troubleshooting/README.md), [glossary](../../Docs/Glossary.md).

[Authentic photographs and identification references](../../Resources/Images/Legacy.md#1564). Photograph coverage is specific to the pictured units.

<a id="20446"></a>
## [20446] Sources

- [Original Chinese IV announcement, April 15, 2006, with planned shipment and general-sale dates](http://web.archive.org/web/20060615194053id_/http://www.ezflash.cn:80/cn/article.asp?id=34).
- [Original manufacturer April/May 2006 software update collection](http://web.archive.org/web/20060615194304id_/http://www.ezflash.cn:80/cn/article.asp?id=42).

- [Brakken, EZ-Flash IV review, May 2006](https://www.ds-lite.com/flash/ez-flash-4.htm).
- [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/).
- [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html).
- [Community EZ4 kernel documentation and tooling](https://github.com/pejal-git/ez4-kernel).
- [MiniSD update and SDHC discussion, 2021](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/).
- [Historical EZ4 kernel guide and changelog collection](https://www.elotrolado.net/hilo_nuevo-update-kernel-2-05-para-ez4-y-goomba-color-05-04-2019_2070973).
- [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/).
- [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/).
- [Preserved Deluxe/Compact announcement and specifications](https://www.gameboy-advance.net/ds-lite/ezflash-4-lite-microsd.htm).
- [Preserved manufacturer Reform announcement, 2017-10-22](https://www.elotrolado.net/hilo_anunciado-ez-flash-reform_2254865).
- [Contemporary Reform specifications, 2017-11-08](https://blog.livedoor.jp/n3ds/archives/1907322.html).
- [Manufacturer download directory, browser listing checked 2026-12-30](https://www.ezflash.cn/download/).
- [Manufacturer EZ4/Reform tutorial, browser text checked 2026-12-30](https://www.ezflash.cn/ez4quicktutorial.html).

- [FAST6191, maker-sent native-microSD IV sample report, February 10, 2015](http://web.archive.org/web/20150212101011id_/http://gbatemp.net:80/threads/new-ez4-sdhc-in-house-at-gbatemp.381182/).
- [Original linked FileTrip gallery, paired native-microSD and original-miniSD board photographs](http://web.archive.org/web/20150318085055id_/http://filetrip.net/gallery?FD7M498kBq).
- [Renesas M6MGB/T321S4TP component datasheet, third-party mirror, page 1 density specification](https://www.radioradar.net/en/files.html?fid=547937).

Evidence labels apply to the claim beside the citation. A manufacturer description reproduced by another site is preserved official material, not a newly tested result. Contemporary reviewer tests are attributed to the reviewer. Unsourced earlier guide claims were not carried forward as established facts.

<a id="20447"></a>
## [20447] Last Verified Date

General documentation review: **2026-12-29**. Targeted announcement, early-save history and historical client save-file follow-up: **2026-12-30**. The Chinese manufacturer articles and the original family manual's save-file requirement were actually read. April 21/25 remain announced plans, not verified first customer sales. No cartridge update or hardware test was performed.

Targeted paired-board, component-document and per-unit cell follow-up: **2026-12-31**. Published source photographs and selected datasheet density text were inspected; complete faint IC suffixes remain author-attributed.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash III](2005_EZ-Flash_III.md) | [Next Section: EZ-Flash Reform](2017_EZ-Flash_Reform.md)
