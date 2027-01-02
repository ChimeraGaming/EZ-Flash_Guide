<a id="20600"></a>
# [20600] EZ-FLASH OMEGA

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|            ___    __  __   ____    ____      _               |
|           / _ \  |  \/  | | ___|  / ___|    / \              |
|          | | | | | |\/| | | |_   | |  _    / _ \             |
|          | |_| | | |  | | | |__  | |_| |  / ___ \            |
|           \___/  |_|  |_| |____|  \____| /_/   \_\           |
|                                                              |
|                        EZ-FLASH OMEGA                        |
|                   MODEL REFERENCE [20600]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

[Return to Index](../../README.md) | [Previous Section: Reform](2017_EZ-Flash_Reform.md) | [Next Section: Omega Definitive Edition](2021_EZ-Flash_Omega_Definitive_Edition.md)

Applicable Models: original OMEGA, with GBA or DS Lite shell. Other OMEGA-named products use different software.

Evidence labels refer to cited documentation and published tests. No hardware testing was performed for this guide.

**Contents**

- [20601 Overview](#20601)
- [20602 Product History](#20602)
- [20603 Release Date](#20603)
- [20604 Hardware Revisions](#20604)
- [20605 Cartridge Identification](#20605)
- [20606 PCB Identification](#20606)
- [20607 Supported Consoles](#20607)
- [20608 Supported Game Systems](#20608)
- [20609 Technical Specifications](#20609)
- [20610 Hardware Components](#20610)
- [20611 Memory Specifications](#20611)
- [20612 Storage Compatibility](#20612)
- [20613 Battery Information](#20613)
- [20614 Power Consumption](#20614)
- [20615 Real-Time Clock](#20615)
- [20616 Firmware History](#20616)
- [20617 Kernel History](#20617)
- [20618 Official Downloads](#20618)
- [20619 Required Software](#20619)
- [20620 Initial Setup](#20620)
- [20621 Firmware Installation](#20621)
- [20622 Firmware Recovery](#20622)
- [20623 Directory Structure](#20623)
- [20624 Installing Games](#20624)
- [20625 Launching Games](#20625)
- [20626 Save Management](#20626)
- [20627 Save File Formats](#20627)
- [20628 Save Backup and Restoration](#20628)
- [20629 Cheat Support](#20629)
- [20630 Theme Support](#20630)
- [20631 Thumbnail Support](#20631)
- [20632 Save State Support](#20632)
- [20633 Soft Reset Support](#20633)
- [20634 Sleep Mode Support](#20634)
- [20635 Rumble Support](#20635)
- [20636 Link and Multiplayer Compatibility](#20636)
- [20637 Emulation Support](#20637)
- [20638 Homebrew Compatibility](#20638)
- [20639 Additional Features](#20639)
- [20640 Known Issues](#20640)
- [20641 Limitations](#20641)
- [20642 Troubleshooting](#20642)
- [20643 Hardware Repairs](#20643)
- [20644 Frequently Asked Questions](#20644)
- [20645 Related Guides](#20645)
- [20646 Sources](#20646)
- [20647 Last Verified Date](#20647)

<a id="20601"></a>
## [20601] Overview

OMEGA loads GBA software from microSD into PSRAM or persistent NOR. Its direct-to-SD saving differs from the later Definitive Edition's FRAM backup design. Follow this model's shutdown instructions. [Manufacturer manual][manual], [independent review][review].

<a id="20602"></a>
## [20602] Product History

OMEGA followed Reform, removing the normal requirement for the older PC patching client. EZ-FLASH published its kernel under Apache-2.0. Air later replaced it in the retailer lineup but uses NOR-only game loading. [Original source][code], [Air listing][air].

As observed January 1, 2027, the [manufacturer Products page](https://www.ezflash.cn/products/) labels original OMEGA **discontinued**. This dated label does not establish the exact production-end day, software-support end or remaining retailer stock.

<a id="20603"></a>
## [20603] Release Date

The manufacturer's product page records publication at **2018-03-23 02:20:41 UTC** in its OpenGraph metadata; a full March 26 capture is preserved. This establishes public product documentation by that date, not every retailer's first shipment. Kuwanger's review separately lists March 29 in its regional release fields. Keep the two date types distinct. [Archived manufacturer page][archive-product], [contemporary review][launch].

<a id="20604"></a>
## [20604] Hardware Revisions

**Unknown:** complete revision-to-component matrix. Supplied GBA and DS Lite shells are form factors, not evidence of different capacities. Record PCB/chip markings and installed versions for diagnosis. Original OMEGA has no Mode A/B switch. [Board inspection][hardware].

<a id="20605"></a>
## [20605] Cartridge Identification

Compare the board and OMEGA branding with the [review photographs][review]. The shorter shell fits DS Lite Slot-2; the full shell fits GBA-family systems and original DS. Replacement labels alone cannot establish identity.

<a id="20606"></a>
## [20606] PCB Identification

The manufacturer's programming document identifies `XC3S200A`, `S71GL064A08`, `S98WS512PE0`, `W25Q16` and `PCF8563` on its photographed board. It labels the RTC crystal 32.768 kHz and another clock component 24.545 MHz. These are **Officially Documented sample markings**, not a universal repair bill of materials. The document's PCB is blue too, so blue color alone cannot identify the later blue Definitive Edition B. [Official programming document, page 1][hardware-primary].

<a id="20607"></a>
## [20607] Supported Consoles

GBA, GBA SP, Game Boy Micro, Nintendo DS and DS Lite in GBA mode. DSi/3DS lack Slot-2. Original GB/GBC systems cannot accept this GBA cartridge. Third party hosts require separate compatibility evidence. [Independent tests][review].

<a id="20608"></a>
## [20608] Supported Game Systems

Native GBA `.gba`; GB/GBC/NES through embedded emulators. No native Nintendo DS game execution. A GB file selected on a DS runs through a GBA emulator, not the DS's native GB hardware. [Kernel source][code].

<a id="20609"></a>
## [20609] Technical Specifications

| Component | Published specification |
| --- | --- |
| PSRAM | 256 Mbit = 32 MiB |
| Game NOR | 512 Mbit = 64 MiB |
| microSD | Advertised 128 MB-128 GB |
| File systems | FAT16, FAT32, exFAT |
| RTC | Supported |
| Stock save folder | `/SAVER/` |

Specifications are reproduced in the contemporary [hardware review][review]. Product literature commonly writes MB for these binary memory capacities. Eight bits equal one byte.

<a id="20610"></a>
## [20610] Hardware Components

FPGA cartridge control, RAM game storage, game NOR, serial flash and RTC are present in the inspected sample. A blank screen does not identify which component failed. [Board inspection][hardware].

<a id="20611"></a>
## [20611] Memory Specifications

| Physical device in the official sample | Documented memory | Role |
| --- | --- | --- |
| `S71GL064A08` MCP | 64 Mbit NOR + 8 Mbit SRAM | Loader/settings NOR and working buffers |
| `S98WS512PE0` MCP | 512 Mbit NOR + 256 Mbit PSRAM | Game NOR and game-loading RAM |

Eight Mbit of SRAM equals **1 MiB**, not 8 MiB. This working memory includes save/state buffers; its physical density does not mean normal saves require a battery. Game saves use the direct-SD design. The official allocation tables use 16-bit addresses and byte-size columns; do not interchange those units. [Programming document, pages 1-3][hardware-primary].

<a id="20612"></a>
## [20612] Storage Compatibility

A genuine 4-32 GB FAT32 card with 32 KiB allocation units is a straightforward baseline. The documented larger-card configuration is exFAT, allocation units at least 32 KiB, up to 128 GB. FAT16 is supported for small cards. Back up before formatting; advertised limits do not verify larger cards. [Manual][manual], [retailer rendering][retailmanual].

<a id="20613"></a>
## [20613] Battery Information

**Independently Verified:** tabbed, soldered CR1220, used for RTC. It is not a socketed cell. Normal SD save retention does not depend on it. Makho documents replacement with a matching tabbed cell; do not tape tabs to a bare replacement. [Repair demonstration][battery].

<a id="20614"></a>
## [20614] Power Consumption

Firmware 5's history records power optimization and an in-game RTC disable option. A complete comparable cartridge-only current dataset by revision was not found. Console/backlight/card/workload differences prevent a universal runtime figure. [Changelog][downloads].

Makho's separately published [measurement sheet][power-3v-sheet], tab `Sheet1`, `gid=0`, lists the original `EZ OMEGA` row at **265-309 mA for the whole system at 3 V**. Its original-cartridge row is 195-222 mA. The [written test description][power-3v-method] specifies fixed maximum volume, a modified power switch and soldered power leads. The written material does not identify the physical console/display, exact kernel/firmware, SD card, game scene or sampling window. The sheet calls 5-8 mA within its error margin; its battery percentages are linear estimates, not measured runtimes. Do not subtract these totals into a cartridge-only rating or combine them directly with the later 3.7 V AGS-001 test.

<a id="20615"></a>
## [20615] Real-Time Clock

Set time in System Settings and enable `GAME RTC` for compatible games. If time resets after shutdown, distinguish a depleted cell from settings or ROM modifications. The option does not add RTC support to games that never implemented it. [Manual][manual], [repair][battery].

<a id="20616"></a>
## [20616] Firmware History

The checked listing pairs firmware 9.0 with kernel 1.10. Firmware 8 addressed random freezing. Earlier releases and version-specific limitations are retained in the [release reference](Kernel_Updates/2018_EZ-Flash_Omega.md). [Changelog][downloads].

<a id="20617"></a>
## [20617] Kernel History

Kernel 1.10 adds Jagoomba Color 0.5, Goodboy Galaxy 1.2 addon support and FatFs 0.15. Official source commit `ea5cc4efd23fb03d7bc718dbbc471b85b50ca457`, labeled `k1.10`, is dated **2024-09-06**. That source-history date is separate from the package's `20240905` filename and does not establish the first binary release time. [Pinned official source][pinned-code], [archived manufacturer changelog][archived-downloads].

Earlier replays now cover literal K1.00–K1.07, with archive-index mismatches and a separately recorded GZIP wrapper. Read the [early package identity notes](Kernel_Updates/2018_EZ-Flash_Omega.md#50691) before interpreting these as authenticated first releases or firmware transitions.

The actual older `omegakernel20210711.zip` and `omegakernel20210824.zip` archives were recovered separately. The original July 15, 2021 manufacturer page labels the former **1.08/FW8** and publishes its matching kernel SHA1; the later listing identifies the latter **1.09/FW9**, also with matching SHA1. Both contain bilingual update readmes; the latter additionally includes a version-specific UI colour/resource-offset reference. The separate historical **1.08/FW9** row is not collapsed into the inspected 1.08/FW8 archive. [Contemporary 1.08 listing][historical108-listing], [later 1.09 listing][historical109-listing], [actual package records](../../Resources/Research/Claims/modern_packages.json).

<a id="20618"></a>
## [20618] Official Downloads

Start with the [manufacturer directory][officialdownloads]. The exact manufacturer package `omegakernel20240905.zip` was also recovered from its [2026-06-02 archive capture][archived-package]. Its members are `ezkernel.bin`, `user manual.html`, and a Chinese manual. The inspected `ezkernel.bin` is 1,400,972 bytes, SHA-1 `ecbcddbde9e398103b47844e6c5d3c23167afc6d`, matching the archived manufacturer's listing.

This verifies the retrieved package's identity and contents, **not successful hardware installation**. No binary was executed or flashed. Earlier automated requests for the live manufacturer ZIP returned HTTP 403; the download listing was separately read in the ordinary browser. The archive remains documentary evidence rather than a locally redistributed firmware mirror.

The two recovered older manufacturer archives contain these distinct kernels:

| Archive | Kernel bytes | Kernel SHA1 | Literal version label |
| --- | --- | --- | --- |
| [omegakernel20210711.zip][historical108-package] | 1399380 | `40caf88d67c34ade3c94d4549c6f81b0fa766535` | `K:1.08` at offset 1360927 |
| [omegakernel20210824.zip][historical109-package] | 1399380 | `b3e2362ccd0d77a93f338e505fc113099a93124c` | `K:1.09` at offset 1360927 |

The first kernel member is stamped **June 18, 2021**, despite the ZIP's July 11 filename; the second is stamped August 24. Neither filename nor timezone-free member timestamp proves first publication. Both payload SHA1s match the cited original manufacturer listings. The complete ZIP identities, readme hashes and remaining member dates are in the [package ledger](../../Resources/Research/Claims/modern_packages.json). These static labels do not independently prove installed firmware or a successful update.

<a id="20619"></a>
## [20619] Required Software

A microSD reader and archive extractor suffice for normal use; no EZ4 Client is required for clean GBA games. Community kernels are optional and can change the layout. Use stock software as the troubleshooting baseline. [Review][review], [source README][code].

<a id="20620"></a>
## [20620] Initial Setup

1. Identify original OMEGA and copy the entire existing card to a computer.
2. Prepare a supported card using [Storage Compatibility](#20612).
3. Extract `ezkernel.bin` to the card root, outside any wrapper folder.
4. Copy your own `.gba` homebrew or game dump to a folder such as `GAMES`.
5. Optionally extract `IMGS` and `CHEAT` packs to the root.
6. Install using the next section. Test one game with Clean Boot, save, wait, restart and verify progress.

Success means the menu opens, software runs and progress reloads. Keep the original backup if any step fails. [Manual][manual].

<a id="20621"></a>
## [20621] Firmware Installation

1. Back up `/SAVER/`, `/RTS/` and all files. Use a charged console.
2. Confirm the root `ezkernel.bin` is the original OMEGA build.
3. Insert card/cartridge with power off. Hold `R` while powering on.
4. Let kernel installation and any required firmware stage finish.
5. Restart only when instructed. Confirm both versions in settings.

**Never interrupt an update or rename a different model's binary.** If the updater cannot read its file, check product, extraction, card and filename first. [Manual][manual].

The two inspected older readmes also describe the root `ezkernel.bin`/`R` update and a further firmware stage when the installed version is lower, followed by a reboot. They give no explicit source-version minimum or universal downgrade/interrupted-write recovery path. Their identical readme bytes do not imply identical kernels or firmware. [Original older archives][historical108-package], [1.09 archive][historical109-package].

<a id="20622"></a>
## [20622] Firmware Recovery

Try the correct stock file and normal `R` updater on another supported card first. OMEGA also has a specially prepared recovery-card process. `UPDATE LOADER` is not an ordinary update and an unprepared card can overwrite its loader with invalid data. Follow the [manufacturer PDF][recovery] and [EZ-FLASH team explanation][recoverythread] exactly. Preparing a recovery card can erase that card; copy it first.

A separate [historical 2018 diagnostic note](Kernel_Updates/2018_EZ-Flash_Omega.md#50692) has a narrower bootable-card scope.

<a id="20623"></a>
## [20623] Directory Structure

```text
microSD/
  ezkernel.bin
  GAMES/Example.gba
  IMGS/
  CHEAT/
  SAVER/Example.sav
  RTS/
  PATCH/
```

`GAMES` is optional organization. `SAVER`, `RTS` and applicable patch data are kernel-managed. Simple can move folders below `/SYSTEM/`; its layout is not stock. [Source][code], [Simple instructions][simple].

<a id="20624"></a>
## [20624] Installing Games

Copy extracted files from your own dumps or original homebrew. Keep hacks and clean bases separate, with their own save copies. `WRITE TO NOR CLEAN` installs persistent game data. Do not interrupt NOR writing/deletion/formatting. [Manual][manual].

<a id="20625"></a>
## [20625] Launching Games

Select a file, press `A`, then choose Clean Boot or Boot With Addon. `L`/`R` switches tabs, including NOR. If an addon launch fails, retest Clean Boot before altering save type. Addons patch the running game and can conflict with hacks. [Manual][manual].

<a id="20626"></a>
## [20626] Save Management

**Officially Documented:** OMEGA writes native GBA saves to SD during play. After saving, wait at least **2-3 seconds** before reset or power-off; the bundled manual also suggests counting to five. No normal stock native-GBA menu-return requirement is documented.

For the stock embedded emulator path, the manual bundled with kernel 1.10 explicitly directs users to press `L + R`, wait, then **power off rather than choose EXIT**. Its IMPORTANT NOTE warns against the emulator EXIT path. Earlier text in this guide incorrectly prescribed exiting after the wait. Keep this instruction scoped to stock OMEGA; other emulator/kernel combinations have their own save procedures. [Manufacturer manual inside the inspected package, IMPORTANT NOTE][archived-package].

<a id="20627"></a>
## [20627] Save File Formats

| Stock save mode | Default data size |
| --- | --- |
| EEPROM | 512 bytes or 8 KiB |
| SRAM | 32 KiB |
| Flash | 64 KiB or 128 KiB |
| Embedded-emulator/default fallback | 64 KiB in the checked source |

These are code mappings, not proof every existing file should be resized. The loader uses an existing file's actual length when present. Keep raw `.sav` progress in `/SAVER/`; addon `/RTS/` states are a separate format. Leave AUTO selected unless a specific game's documentation establishes a different protocol. [Pinned save table, lines 2334-2353][pinned-code].

<a id="20628"></a>
## [20628] Save Backup and Restoration

1. Save, wait, then turn off before removing the card.
2. Copy `/SAVER/` and `/RTS/` separately to a dated backup.
3. Preserve the present file before restoring an older raw `.sav`.
4. Match the ROM basename in `/SAVER/`; verify progress using a copy.

Never truncate the only save or rename a state file as a conversion. See [Saves and Backups](../../Docs/Save.md) for transfer procedures.

[akibyon's March 2021 OMEGA account](https://www.quickcaman.com/?p=8111) reports a same-game RG351P `.srm` save working after renaming it `.sav` and copying it into `/SAVER/`; the reverse transfer also reportedly worked. These are filename changes and an owner's outcome, not a verified byte-identical format or conversion. The emulator/core, OMEGA kernel/firmware, exact tested files and durability were not established, so this is not a general renaming rule.

<a id="20629"></a>
## [20629] Cheat Support

Stock `.cht` library support requires matching game/revision, enabled CHEAT setting and an addon launch. Select cheats before writing an addon game to NOR. Plain text Action Replay codes are not automatically valid OMEGA cheat files. [Manual][manual], [cheat source][code].

<a id="20630"></a>
## [20630] Theme Support

Stock firmware has no general `.skn` loader. Community skins replace/rebuild the kernel or embedded graphics. Simple and DS Style have product-specific builds and their own instructions. A DE binary is incompatible even if its theme looks identical. [Source][code], [Simple][simple], [community correction][correction].

<a id="20631"></a>
## [20631] Thumbnail Support

Supported through `/IMGS/`; `SELECT` toggles display in the SD browser. Stock code keys BMP files to the four-character GBA header code and two prefix folders, not the complete ROM filename. Preserve the manufacturer's pack layout. [Image-loading code][savesource], [thumbnail guide](../../Tutorials/Creating_Thumbnails.md).


The stock renderer starts pixel data at fixed byte offset `0x36` (54) and draws 120 x 80 pixels at two bytes per pixel. It therefore consumes 19,254 header-plus-pixel bytes even though the loader requests 19,256. The code does not validate the returned read count; that request is not proof that every 19,254-byte file is rejected. Channel packing and row order still must match. [Pinned renderer][thumbnail-render], [format tutorial](../../Tutorials/Creating_Thumbnails.md).

<a id="20632"></a>
## [20632] Save State Support

Supported using addon patches and `/RTS/`. Kernel 1.04 added state-only operation. Hardware register restrictions can cause sound/graphics problems after restoration. Ordinary in-game saves remain necessary backups. [Manual][manual], [release history][downloads].

<a id="20633"></a>
## [20633] Soft Reset Support

Supported with RESET enabled and an addon launch. Default menu shortcut is `L + R + START`, configurable in settings. Do not reset during or immediately after a save. A game's own reset can restart only that game. [Manual][manual].

<a id="20634"></a>
## [20634] Sleep Mode Support

Supported through addon patches. Wake with `START + SELECT`; this is separate from closing a DS lid. Sleep continues consuming console power. Retest without it if waking fails. [Manual][manual].

<a id="20635"></a>
## [20635] Rumble Support

**Unsupported:** original OMEGA has no built-in rumble motor. This differs from Definitive Edition and Air. [Board inspection][hardware].

<a id="20636"></a>
## [20636] Link and Multiplayer Compatibility

GBA multiplayer depends on game, console and cable. The menu provides `L + A` with Clean Boot selected for its multiboot/BIOS path. There is no stock Mode B for DS Slot-2 cartridge detection. Embedded GB/GBC emulation does not provide native GB link trading. [Manual][manual], [source][code].

<a id="20637"></a>
## [20637] Emulation Support

Kernel 1.10 uses Jagoomba Color 0.5 for GB/GBC and PocketNES for NES. Compatibility is mapper/game-specific. Credit belongs to EvilJagaGenius, FluBBa, Dwedit and the other named emulator contributors. Additional systems in custom kernels are not stock features. [Source][code], [release credits][downloads].

<a id="20638"></a>
## [20638] Homebrew Compatibility

Normal GBA homebrew can run as `.gba`; begin with Clean Boot. Special sensors, unusual mapping or external accessories need individual evidence. Loading standard games does not guarantee every homebrew works. [Review][review].

<a id="20639"></a>
## [20639] Additional Features

Recent-game list, configurable shortcuts, auto save detection and persistent NOR are provided. NOR entries normally delete last-first. Full NOR formatting is destructive and unnecessary for routine PSRAM launches. [Manual][manual].

<a id="20640"></a>
## [20640] Known Issues

Historical changelogs identify freezes, early original-GBA NOR restrictions and removal of Fire Emblem battlefield autosaving. These are version-specific problems, not universal hardware defects. Early independent reviews also found addon/state limitations. [Changelog][downloads], [contemporary review][launch].

<a id="20641"></a>
## [20641] Limitations

32 MiB PSRAM and 64 MiB total NOR; no DS RAM-expansion or Rumble Pak mode. Direct-save waiting remains necessary regardless of coin-cell condition. Emulator saves, native saves and addon states are distinct. [Specifications][review], [manual][manual].

<a id="20642"></a>
## [20642] Troubleshooting

| Symptom | Check first | Reversible next step |
| --- | --- | --- |
| No menu / SD error | Correct root binary and format | Copy readable files; try another supported card |
| One game fails | Modified dump or addons | Preserve save; test Clean Boot |
| Progress missing | Timing, filename, card errors | Preserve all copies before attempting repairs |
| Clock resets | Settings/cell | Set time, power off and recheck |
| NOR fails | Version, source file, card reads | Check stock release and alternate card before erasure |

Copy or image a corrupted card before filesystem repair. Include board photographs and versions when seeking [assistance](../../Troubleshooting/README.md).

<a id="20643"></a>
## [20643] Hardware Repairs

Battery replacement requires soldering existing tabs, not heating a bare lithium cell. See the [model-specific demonstration][battery]. Alternate-console and contact checks precede component replacement. Full schematics and a validated failure matrix remain **Unknown**. Do not copy another model's oscillator specification.

A [January 2022 original-OMEGA owner report](https://www.reddit.com/r/consolerepair/comments/rv26x6/ez_flash_omega/) describes save failures and intermittent `SRAM Error!`. The owner relays an S71 solder-joint diagnosis and refund option from the manufacturer; the original correspondence is not supplied. The [same owner later reports saves working after a friend performed hot-air reflow](https://www.reddit.com/r/consolerepair/comments/rv26x6/comment/hskc7gt/). This is one attributed outcome, without a confirmed joint fault, exact reworked package, process settings, installed software or long-term result. It does not establish a general reflow procedure. The [owner-linked board photographs](../../Hardware/Galleries/ez-flash-omega.md) show three angles of the same component face, with source and image-access limits retained.

Sock_ [reports an OMEGA safe-mode failure with `BAD NOR ID`/`S71 ID ERROR`](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/post-10442854), unsuccessful reballing, then successful replacement of an unspecified S71 chip in June 2024; [post 85 reconfirms the fix](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/post-10442871). Exact part, revision, software configuration and durable save testing are unestablished. This individual report does not qualify a component replacement procedure.

<a id="20644"></a>
## [20644] Frequently Asked Questions

| Question | Answer |
| --- | --- |
| Return to menu after every native save? | No stock requirement; observe the post-save delay. |
| Dead cell erases normal saves? | No, it affects RTC; saves reside on SD. |
| Use `ezkernelnew.bin`? | No, that belongs to original Definitive Edition. |
| GB runs natively? | No, it is emulated. |
| Save twice for Pokemon? | No manufacturer double-save requirement was found. |

<a id="20645"></a>
## [20645] Related Guides

[Setup](../../Docs/Setup.md) | [Saves](../../Docs/Save.md) | [Cheats](../../Tutorials/Cheats.md) | [Thumbnails](../../Tutorials/Creating_Thumbnails.md) | [Themes](../../Tutorials/Creating_Themes.md) | [Release history](Kernel_Updates/2018_EZ-Flash_Omega.md)

[Original Omega visual references](../../Resources/Images/Modern.md#1571)

<a id="20646"></a>
## [20646] Sources

- [Manufacturer manual][manual] and [kernel source][code]: Officially Documented. The full manual bundled with the original 1.10 package was recovered and checked alongside pinned source and the official programming document.
- [Manufacturer downloads][officialdownloads] and [retailer release listing][downloads]: the original manufacturer 1.10 archive was recovered, its members and binary digest inspected.
- [Original 1.08/FW8 listing][historical108-listing], [later 1.09/FW9 listing][historical109-listing] and their actual [1.08][historical108-package]/[1.09][historical109-package] archives: payload SHA1s, exact member identities and original update readmes inspected.
- [Raulpica's July 2018 review][review] and [Kuwanger's May 2018 review][launch]: independent tests of their samples.
- [FAST6191's component inspection][hardware]: sample-specific component markings.
- [Makho's November 2020 battery repair][battery]: independent tabbed-cell identification.
- [Simple project][simple]: original developer's custom software instructions.
- [Issue #9][correction]: community corrections, attributed rather than treated as manufacturer specifications.
- [Manufacturer recovery PDF][recovery] and [EZ-FLASH team recovery explanation][recoverythread]: product-specific recovery.

<a id="20647"></a>
## [20647] Last Verified Date

2026-12-30 historical-package follow-up; earlier checks retain their own dates. The reopened audit retrieved the full official programming PDF, full bundled manual, pinned source, actual 1.08/FW8 and 1.09/FW9 archives, current 1.10 package, and the separately qualified early 1.00–1.07 replay observations. Binary identities, readmes and matching manufacturer checksum passages were inspected; no firmware was executed and no cartridge was tested. The distinct historical 1.08/FW9 build is not identified by the inspected 1.08 archive. Open work remains on exact older release/source-version bounds, all production revisions, revision-specific power, complete schematics, accessory compatibility and worldwide first retail shipment dates. [Claim-level audit](../../Resources/Research/Modern_Research_Log.md).

[Return to Index](../../README.md) | [Previous Section: Reform](2017_EZ-Flash_Reform.md) | [Next Section: Omega Definitive Edition](2021_EZ-Flash_Omega_Definitive_Edition.md)

[manual]: https://www.ezflash.cn/omega.html
[officialdownloads]: https://www.ezflash.cn/download/
[retailmanual]: https://www.ezflashomega.com/pages/EZ-FLASH-Omega-User-Manual.html
[downloads]: https://www.ezflashomega.com/pages/EZ-Flash-Omega-Downloads.html
[code]: https://github.com/ez-flash/omega-kernel
[savesource]: https://github.com/ez-flash/omega-kernel/blob/master/source/ezkernel.c
[review]: https://gbatemp.net/review/ez-flash-omega.795/
[launch]: https://gbatemp.net/review/ez-flash-omega.765/
[hardware]: https://gbatemp.net/threads/ezflash-omega-gba-flash-cart-in-house-at-gbatemp.500357/page-9
[battery]: https://www.youtube.com/watch?v=_FazCUzAe60
[simple]: https://github.com/Sterophonick/SimpleLight
[air]: https://www.ezflashomega.com/products/EZ-Flash-Air.html
[correction]: https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/9
[recovery]: https://www.ezflash.cn/zip/recovery-en.pdf
[recoverythread]: https://gbatemp.net/threads/how-to-make-your-sd-card-to-ez-flash-omega-de-recovery-able.584611/

[archive-product]: http://web.archive.org/web/20180326063032id_/http://www.ezflash.cn:80/product/omega/

[hardware-primary]: https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/docs/EZ-FLASH%20OMEGA%20DOCUMENT.pdf

[pinned-code]: https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/source/ezkernel.c

[archived-package]: http://web.archive.org/web/20260602225245id_/https://www.ezflash.cn/zip/omegakernel20240905.zip

[archived-downloads]: http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/

[thumbnail-render]: https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/source/ezkernel.c#L1826-L1834

[power-3v-sheet]: https://docs.google.com/spreadsheets/u/0/d/1baIDOZlUjERhOsmc5Uexz-6v63oGIfMhQQ3zYBDSzL8/htmlview/sheet?headers=true&gid=0 "Makho whole-system current table, Sheet1 gid 0"
[power-3v-method]: https://www.youtube.com/watch?v=HrGTzSrdCyA "Original written test description; no video/audio inspection"

[historical108-listing]: http://web.archive.org/web/20210715202452id_/http://www.ezflash.cn/download/
[historical109-listing]: http://web.archive.org/web/20240904165004id_/https://www.ezflash.cn/download/
[historical108-package]: http://web.archive.org/web/20231007194311id_/https://www.ezflash.cn/zip/omegakernel20210711.zip
[historical109-package]: http://web.archive.org/web/20210831130436id_/https://www.ezflash.cn/zip/omegakernel20210824.zip
