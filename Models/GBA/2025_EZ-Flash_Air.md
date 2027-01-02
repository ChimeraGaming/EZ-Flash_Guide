<a id="20800"></a>
# [20800] EZ-FLASH Air

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|                       _      ___   ____                      |
|                      / \    |_ _| |  _ \                     |
|                     / _ \    | |  | |_) |                    |
|                    / ___ \   | |  |  _ <                     |
|                   /_/   \_\ |___| |_| \_\                    |
|                                                              |
|                         EZ-FLASH AIR                         |
|                   MODEL REFERENCE [20800]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

[Return to Index](../../README.md) | [Previous Section: Omega Definitive Edition](2021_EZ-Flash_Omega_Definitive_Edition.md) | [Next Section: Definitive Edition B](2026_EZ-Flash_Omega_Definitive_Edition_B.md)

Applicable Models: EZ-FLASH Air. It is a GBA Slot-2 cartridge, not a DS Slot-1 game loader. Evidence labels refer to cited documentation or published tests; this guide performed no hardware testing.

**Contents**

- [20801 Overview](#20801)
- [20802 Product History](#20802)
- [20803 Release Date](#20803)
- [20804 Hardware Revisions](#20804)
- [20805 Cartridge Identification](#20805)
- [20806 PCB Identification](#20806)
- [20807 Supported Consoles](#20807)
- [20808 Supported Game Systems](#20808)
- [20809 Technical Specifications](#20809)
- [20810 Hardware Components](#20810)
- [20811 Memory Specifications](#20811)
- [20812 Storage Compatibility](#20812)
- [20813 Battery Information](#20813)
- [20814 Power Consumption](#20814)
- [20815 Real-Time Clock](#20815)
- [20816 Firmware History](#20816)
- [20817 Kernel History](#20817)
- [20818 Official Downloads](#20818)
- [20819 Required Software](#20819)
- [20820 Initial Setup](#20820)
- [20821 Firmware Installation](#20821)
- [20822 Firmware Recovery](#20822)
- [20823 Directory Structure](#20823)
- [20824 Installing Games](#20824)
- [20825 Launching Games](#20825)
- [20826 Save Management](#20826)
- [20827 Save File Formats](#20827)
- [20828 Save Backup and Restoration](#20828)
- [20829 Cheat Support](#20829)
- [20830 Theme Support](#20830)
- [20831 Thumbnail Support](#20831)
- [20832 Save State Support](#20832)
- [20833 Soft Reset Support](#20833)
- [20834 Sleep Mode Support](#20834)
- [20835 Rumble Support](#20835)
- [20836 Link and Multiplayer Compatibility](#20836)
- [20837 Emulation Support](#20837)
- [20838 Homebrew Compatibility](#20838)
- [20839 Additional Features](#20839)
- [20840 Known Issues](#20840)
- [20841 Limitations](#20841)
- [20842 Troubleshooting](#20842)
- [20843 Hardware Repairs](#20843)
- [20844 Frequently Asked Questions](#20844)
- [20845 Related Guides](#20845)
- [20846 Sources](#20846)
- [20847 Last Verified Date](#20847)

<a id="20801"></a>
## [20801] Overview

Air stores games on microSD but requires writing them to game NOR before play. It has no game-loading PSRAM. Its battery-backed SRAM saves differ from OMEGA's direct SD writes and the Definitive Edition's battery-independent FRAM. [Manufacturer FAQ][manual], [independent guide][wiki].

<a id="20802"></a>
## [20802] Product History

Retailers position Air as the original OMEGA's lower-cost replacement. It retains clock, cheats, reset, rumble and standalone/link features while removing PSRAM, GBA addon save states, sleep and DS RAM expansion. Chip-supply explanations are community commentary unless independently documented. [Retailer description][product], [independent comparison][wiki].

<a id="20803"></a>
## [20803] Release Date

The manufacturer's archived product-page JSON-LD records publication on **2025-07-17 at 07:22:20 UTC**, independently establishing the date previously supported only by this guide's own text. This is a manufacturer page-publication/announcement date, not proof of every dealer's first shipment. The full July 21 product capture is preserved. [Primary product record][archive-product].

<a id="20804"></a>
## [20804] Hardware Revisions

A retailer says its stock was "revision B as of 7/18/25" without a verified revision matrix. Treat that as **Community Reported** retailer stock information, not proof of a distinct official Air B product or a universal hardware defect. A complete PCB/revision chronology remains **Unknown**. [Retailer notes][retailer].

Read the installed **FW** and **K** labels on the stock **HELP / ?** page. This [original owner photograph](https://gbatemp.net/attachments/img_2285-jpg.568825/) clearly shows **FW3 / K1.04** and **Rev.Air**. It is a historical identification example, not the current release or a complete physical board identifier. [Photo context and limits](../../Resources/Research/Modern_Research_Log.md#16465).

<a id="20805"></a>
## [20805] Cartridge Identification

Look for Air branding, a GBA-size cartridge, mode switch and rumble motor. Its updater filename is `ezairkernel.bin`. Do not identify it by an aftermarket shell shared with another model. Compare the [manufacturer FAQ photographs][manual] and [independent board photographs][review].

<a id="20806"></a>
## [20806] PCB Identification

The official FAQ's page 6 PCB photograph visibly identifies the SRAM family `HY62U8100B`. Hynix's retrieved manufacturer scan, PDF page 1 (printed page 119), identifies that family as **128K x 8 = 1 Mbit = 128 KiB**, correcting the independent review's inconsistent byte/bit conversion. The review also records `XC6SLX16` and `98WS01GPF0FW003` on its sample; those additional markings are sample observations, not an exhaustive manufacturer BOM. [Full FAQ, page 6][archived-manual], [inspected Hynix scan, PDF pages 1-2][sram-datasheet], [review][review].

<a id="20807"></a>
## [20807] Supported Consoles

GBA, SP, Micro, Nintendo DS and DS Lite via the GBA slot. DSi/3DS lack that slot. DS link/rumble features require original DS or DS Lite. Modified consoles and Analogue Pocket need their own version-specific reports. [Product compatibility][product], [FAQ][manual].

<a id="20808"></a>
## [20808] Supported Game Systems

Native GBA; GB/GBC/NES via embedded GBA emulators. No native `.nds` loading. Support for a DS Rumble Pak interface means an expansion function, not DS game execution. [FAQ][manual], [independent guide][wiki].

<a id="20809"></a>
## [20809] Technical Specifications

| Item | Documented value |
| --- | --- |
| Supported game-loading PSRAM | None |
| Usable game NOR | 960 Mbit = 120 MiB |
| Save memory | Battery-backed SRAM |
| Battery | Holder-mounted CR1220, SRAM and RTC |
| microSD | 4-128 GB |
| Mode B | LINK/standalone or RUMBLE |
| DS RAM expansion | Unsupported |

Manufacturer operation is in the [FAQ][manual]; [independent comparison][wiki] corroborates architecture. NOR's usable game area is distinct from any reserved internal firmware area.

<a id="20810"></a>
## [20810] Hardware Components

FPGA, game NOR, SRAM, clock, CR1220 holder, microSD connector, rumble motor and mode switch. No RGB SD-activity LED is present in the independently reviewed sample. Component presence does not establish the failed part when booting fails. [Board photographs][review].

<a id="20811"></a>
## [20811] Memory Specifications

The photographed `HY62U8100B` SRAM family has 128 KiB physical capacity. Its active game data depends on battery power until backup to SD. Game-loading PSRAM is **not supported/exposed by Air's documented architecture**; this describes the usable feature and does not establish the die contents of every substituted MCP part.

The official product advertises **960 Mbit (120 MiB) usable game NOR**. The recovered official source now establishes the logical map: `First_game_address = 0x00800000`, `NOR_end_address = 0x08000000`, and `NOR_FAT_SIZE = 960`. Games occupy the 120 MiB range after an 8 MiB system reservation within the source's 128 MiB address span. This is a code map, not an independent measurement of every physical flash die. [FAQ, pages 1 and 6][archived-manual], [product page][archive-product], [SRAM datasheet][sram-datasheet], [pinned official definitions][official-code-map].


For component-family context, Spansion's preserved 2010 notice 2799 names `S98WS01GPF0FW0030` variants in a **512M DDR SDRAM MCP** group. That does not establish an exposed Air RAM-loading feature or every fitted suffix. It reinforces the distinction between a supported architecture and an assumed raw-die inventory. The notice also has differences between its identification and final affected-part lists; it is not a complete Air BOM or a universal lifecycle/repair specification. [Original notice, page 1][mcp-notice].

<a id="20812"></a>
## [20812] Storage Compatibility

The official FAQ specifies 4-128 GB microSD. Use FAT32 with 32 KiB allocation units up to 32 GB; larger supported cards use exFAT with allocation units at least 32 KiB. Its wording overlaps at exactly 32 GB, where FAT32/32 KiB is the consistent baseline. Back up before changing formats. This is not a universal FAT32-only cartridge. [FAQ][manual].

<a id="20813"></a>
## [20813] Battery Information

**Officially Documented:** CR1220 in a holder powers both SRAM retention and RTC. A depleted, reversed or poorly connected cell can lose the unbacked active save. Existing SD copies are separate. Back up the active save before removing the cell; replacement cannot recover already-lost SRAM data. [FAQ][manual].

<a id="20814"></a>
## [20814] Power Consumption

Makho's AGS-001/9380-backlight setup measured 3.7 V, 247 mA, approximately 0.91 W whole-console consumption in both Air Mode A NOR and Mode B. This is **Independently Verified** for that setup, not the cartridge-alone current or a universal battery-life promise. [Published test description][power].

<a id="20815"></a>
## [20815] Real-Time Clock

Supported; set time in the settings tab. The CR1220 also preserves SRAM, so RTC resets warrant checking the current save backup before further experiments. Firmware 3/kernel 1.04 specifically corrected Mode B RTC support. [FAQ][manual], [changelog][downloads].

<a id="20816"></a>
## [20816] Firmware History

The checked listing now offers **firmware 5/kernel 1.06**, replacing this guide's old firmware 4/kernel 1.05 recommendation. Firmware 5 changes NOR compatibility, direct entry to the SD menu and Mode B rumble. The release note requires complete NOR deletion/formatting before re-writing after upgrading. Read the [version history](Kernel_Updates/2025_EZ-Flash_Air.md#50803) and [version-specific upgrade warnings](Kernel_Updates/2025_EZ-Flash_Air.md#50811). [Release listing][downloads].

<a id="20817"></a>
## [20817] Kernel History

The [complete chronology](Kernel_Updates/2025_EZ-Flash_Air.md#50803), [1.02 publisher/community comparison](Kernel_Updates/2025_EZ-Flash_Air.md#50809) and [archive audit](Kernel_Updates/2025_EZ-Flash_Air.md#50890) retain the release-specific evidence and limits.

The inspected current manufacturer's `air20260929.zip` contains the full original changelog: 1.01, 1.02, **revoked firmware 2/kernel 1.03**, 1.04/FW3, 1.05/FW4 and **1.06/FW5**. The earlier guide's statement that 1.03 had no published entry was incorrect. The current note confirms NOR compatibility, entry directly to the SD menu and Mode B rumble changes, plus the complete NOR erase/delete requirement before first reinstallation. [Inspected current manufacturer package][current-package].

The recovered original **1.01 `air20250729.zip`** contains `ezairkernel.bin` and two changelogs. Both technical texts explicitly identify Kernel 1.01. The English changelog specifies ESV save-type, GBC usability and 256 KB alignment corrections. The Chinese changelog describes emulator compatibility, incorrect ESV generation with addons and automatic padding of nonstandard ROMs; it names neither GBC nor a padding size. The updater also contains literal `K:1.01`; its firmware pairing and source-version minimum are not separately documented. The dated filename, member times and July 30 archive capture do not establish first publication. [Original early package][early-package].

The intermediate **1.05/FW4 `air20260630.zip`** was subsequently retrieved from the manufacturer-linked Chinese folder and the actual retailer link. Both complete ZIPs are byte-identical. Their own English/Chinese changelogs independently identify the FW4 NOR-management changes and first-rewrite FORMAT/complete-ROM-deletion requirement. The June 30 filename and member timestamps remain metadata rather than an exact first-publication date. [Manufacturer-linked Air folder][historical-folder], [actual retailer archive][intermediate-package], [package observations](../../Resources/Research/Claims/modern_packages.json).

Official source is on the manufacturer's **new account**, announced by EZ-Flash2 on December 14, 2025 after losing access to `ez-flash`. Air's initial source commit that day is labeled Kernel 1.04. The October 14, 2026 source defines FW5 and its `image.bin` exactly matches the current updater's resource suffix. Source publication and distribution publication remain separate events. [Manufacturer announcement][official-account], [initial source][official-code-initial], [current source][official-code].

<a id="20818"></a>
## [20818] Official Downloads

The current [manufacturer package `air20260929.zip`][current-package] was retrieved through the official download page and inspected without execution. It contains `ezairkernel.bin` (2,123,424 bytes), `changelog.txt` and a Chinese changelog. Binary SHA-1 is `facf8094914bb23bf19f4d9a45c7f81547230c61`; it matches the current manufacturer's displayed digest. The binary includes the version marker `1.06`.

Its resource suffix beginning at offset `0x100000` exactly equals `image.bin` at the October 14 official source commit. The embedded firmware block matches that source's FW5 definition. This is static package/source consistency, not a physical update test. [Official resource image][official-code-current-image].

For historical comparison, the [recovered 1.04/FW3 manufacturer archive][archived-package] has a same-length updater with SHA-1 `dd3c9e089d8142193d08b71555ba3cec68cbc03f`. That older digest appears under retailer 1.05/FW4 text and must not be used to validate the current release. The original 1.04 source image also exactly matches that older package's suffix. [Initial resource image][official-code-initial-image].

The actual intermediate **1.05/FW4 archive** is 552908 bytes, SHA256 `7b742e39396b8e4c31c0a90c4595a3e46afb1d949e38de1944b410354989bd5f`, containing `ezairkernel.bin` plus two changelogs. Its 2123424-byte kernel has SHA1 **`d8c0b28890958fabc7ef52af281ef919cd5599e6`**, differing from the stale 1.04 digest printed beside the retailer link. The manufacturer-linked CTFile and retailer ZIPs were compared in full, not merely by filename. The kernel contains literal `K:1.05` at offset 656636; this is static text, not a runtime HELP test. No source-build or current 1.06/FW5 equivalence is inferred. [Actual historical sources][historical-folder], [retailer ZIP][intermediate-package], [full fingerprints](../../Resources/Research/Claims/modern_packages.json).

The original **1.01** ZIP is 559,044 bytes, SHA256 `9802f19d54c4c767850ffde32fd43c470b37d97b6ecef4ddf60be2ffee64f9cb`. Its complete SHA1 matches the actual archive index digest. The 2,123,424-byte updater has SHA1 `a88b42c35534432f522368c69daf49318429d4d2` and literal `K:1.01` at zero-based offset 655406. This three-member archive contains no manual/readme or update/migration instructions. Generic firmware UI placeholders do not establish an installed firmware number, accepted source-version range or safe downgrade. [Actual original ZIP][early-package], [package records](../../Resources/Research/Claims/modern_packages.json).

The [August 3, 2025 manufacturer listing][early-maker-listing] explicitly associates **Kernel 1.02** with `air20250802.zip` and updater SHA1 `04ee0f2085fe7ee45d093f5901492f446edad9e0`. A later [community attachment from sam2895][early-community-102] was acquired and inspected: its 2,123,424-byte `ezairkernel.bin` matches that published SHA1 and contains literal `K:1.02`.

Both bundled changelogs identify 1.02 and its rare ADDON bug fix. Their ordinary instructions are to place `ezairkernel.bin` at the card root, hold R at power-on, follow the A prompt and verify the last-page kernel version. They do not specify the low-level firmware pairing or an accepted installed-source minimum.

The complete community ZIP is 559,272 bytes, SHA256 `0f35b39878952638103b450a5ba0a3bccd48e879b36ae4c341a34ea9606c6ce1`; all three members pass CRC. On **January 1, 2027**, the actual [manufacturer-linked Air folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d) supplied a complete ZIP with **identical bytes**, resolving the current publisher/community container comparison. This does not authenticate immutable first-release bytes or identify a separate 1.02 firmware version. See the [publisher acquisition](../../Resources/Research/Modern_Research_Log.md#16467). Earlier archive/publisher/cloud access failures remain in their dated [access record](../../Resources/Research/Modern_Research_Log.md#16450); they are followed by this [successful community acquisition](../../Resources/Research/Modern_Research_Log.md#16458). No update or downgrade was tested.

<a id="20819"></a>
## [20819] Required Software

MicroSD reader, archive extractor and stock Air update package. No PC ROM patching client is needed for ordinary clean games.

Optional Air-specific software has separate requirements. [TheMechanix's Air Kernel Fix](../../Resources/Community/Air_Kernel_Fix.md#17301) documents FW5/K1.06 as its prerequisite and separate save formats. These are developer statements, with no independent hardware or rollback matrix. [DSSMM Air](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0-air) is experimental: physical installation, boot, saves, plugins, NOR timing and updating remain unverified. Read its [release and setup qualifications](../../Resources/Community/DSSMM.md#1530).

[Oxygen Beta 1](../../Resources/Community/Oxygen.md#17102) is a separate unofficial prerelease. The author reports one FW3/K1.04 test cartridge; its offered FW5/K1.06 build is physically untested. Check installed versions on stock HELP, not merely a card file, and retain its [pending-save and Prepare handoff](../../Resources/Community/Oxygen.md#17103) before returning to stock.

<a id="20820"></a>
## [20820] Initial Setup

A new unit without previous progress can skip the save-export steps. Preserve any existing card files before preparing storage.

1. Identify Air. For a last-used Mode B LINK game, complete its [explicit save export](#20828) before continuing.
2. For an already-used Mode A setup, finish pending SRAM-to-SD backup in its working kernel.
3. Power off, then copy the existing card externally.
4. With power off, select Mode A. Prepare a supported card and place the Air kernel at root.
5. Copy your own extracted GBA homebrew/game dumps; add optional `IMGS`/`CHEAT` packs intact.
6. Update using the next section. Back up all progress before any required NOR erasure.
7. Select one small test game, choose `WRITE TO NOR CLEAN`, and wait for completion.
8. Launch it from the NOR tab. Save, return/restart to the kernel, finish backup and verify progress loads.

Success means both installed-game launching and SRAM-to-SD backup work. Writing a game takes time; selecting its SD file is not instant PSRAM loading. [FAQ][manual].

<a id="20821"></a>
## [20821] Firmware Installation

1. Preserve the last-used save via [Mode A backup or Mode B LINK export](#20828). For Mode A, finish pending SRAM-to-SD backup first. Power off, then copy the card and original program files externally before updating or erasing NOR.
2. Use a charged console, Mode A and Air's `ezairkernel.bin` at root.
3. Hold `R` at power-on. Complete kernel installation and confirm the embedded firmware upgrade if prompted.
4. Restart only when instructed; verify displayed FW5/K1.06 for the current listed package.
5. Follow that release's complete NOR delete/format requirement, then reinstall games from preserved files.

Do not interrupt updates or NOR operations. If files cannot be read, diagnose card/format/identity before trying again. [FAQ][manual], [current release note][downloads].

The separately inspected **FW4/K1.05** changelogs require the same first-rewrite NOR FORMAT or complete deletion after that specific upgrade; this historical instruction does not mean every Air release requires an erase. The archive gives prompted root-file/R/A instructions without an explicit source-version minimum. It establishes neither every accepted older source nor a universally safe downgrade. [Original intermediate archive][intermediate-package].

<a id="20822"></a>
## [20822] Firmware Recovery

Try the correct stock Air file, normal `R` update, Mode A, reliable power and another supported card. A complete manufacturer Air-specific loader-image recovery procedure was not located. **Unknown** recovery details must not be filled with original OMEGA/DE recovery images. Do not alter version bytes to force a downgrade. Consult the seller/manufacturer if normal recovery fails. [Official update procedure][manual], [community issue discussion][norissue].

<a id="20823"></a>
## [20823] Directory Structure

```text
microSD/
  ezairkernel.bin
  GAMES/Example.gba
  IMGS/
  CHEAT/
  SAVER/Example.sav
```

The game must also be installed into internal NOR. `/SAVER/` is the removable backup, not the active SRAM itself. `GAMES` is optional organization. Do not add a fabricated `/RTS/` requirement: stock Air lacks GBA addon states. [FAQ][manual].

<a id="20824"></a>
## [20824] Installing Games

In the SD tab select a game and `WRITE TO NOR CLEAN`, or enable desired cheats/reset and use `WRITE TO NOR ADDON`. Wait until writing finishes, then launch from NOR. With current firmware entries can be deleted individually and freed space reused. An older FAQ's last-first deletion rule predates this update. [FAQ][manual], [newer changelog][downloads].

<a id="20825"></a>
## [20825] Launching Games

Switch to NOR with `L`/`R`, select the installed entry, then `DIRECT BOOT`. Addons were selected when writing; to change them, preserve the save and rewrite the game. Mode B LINK uses the first NOR game as a standalone cartridge. [FAQ][manual].

<a id="20826"></a>
## [20826] Save Management

Saving in-game updates SRAM. Returning/restarting to the kernel backs up the last active game's SRAM to `/SAVER/`; the SAVE setting controls automatic confirmation. A healthy cell preserves pending SRAM at power-off, but the SD is not necessarily current. Complete backup before changing games, removing the card or switching modes. Addon Reset can return to the menu. Emulator software also needs its own menu/save operation. [FAQ][manual].

In the inspected October 2026 official source, `Check_save_flag` clears pending metadata after its backup prompt even when cancelled, and does not check the backup return value before clearing it. Do not assume a declined or failed backup remains queued. This is a static code observation, not a measured hardware failure rate. [Pinned routine, lines 1634-1688][official-code-save].

<a id="20827"></a>
## [20827] Save File Formats

The stock backup is a raw `.sav` under `/SAVER/` with the matching game basename. Firmware notes also discuss ESV save-type identification; this does not mean users should arbitrarily change ordinary save extensions. An exhaustive version-specific save-size matrix remains **Unverified**. Preserve original emulator containers when transferring data. [FAQ][manual], [changelog][downloads].

<a id="20828"></a>
## [20828] Save Backup and Restoration

1. Save in-game and re-enter the kernel; finish the pending backup before removing SD.
2. Copy `/SAVER/` externally and keep a dated original before restoring another file.
3. Match the ROM/save basename and resolve pending SRAM backup before replacing a file, or it may be overwritten on next entry.
4. Before Mode B, back up Mode A and use the first NOR game's `LOAD SAV FILE` command for its matching save.
5. After Mode B, return to Mode A and use that same game's `SAVE SAV FILE` before loading another game/save.

**Mode A game AAA and Mode B game BBB share the active save memory.** Skipping the transition backup can overwrite AAA's SD save with BBB's data. Automatic backup does not identify or repair this mistake. [Manufacturer warning][manual].

<a id="20829"></a>
## [20829] Cheat Support

Stock OMEGA-family cheat packs are supported. Enable cheats, select matching codes before `WRITE TO NOR ADDON`, then use `L + R + SELECT` to toggle in-game. The manufacturer advises disabling cheats before reading/writing progress because locked memory addresses can interfere with saves. [FAQ][manual].

<a id="20830"></a>
## [20830] Theme Support

No stock general `.skn` loader was established. Air-specific alternate kernels now provide changed interfaces; original OMEGA/DE binaries remain incompatible. DSSMM and TheMechanix's release must be treated as optional software, with their stated firmware prerequisites and external save backups. [Original developer releases][fix], [DSSMM][dssmm].

[Oxygen](../../Resources/Community/Oxygen.md#17100) provides a graphical replacement menu, with separate FW3/FW5 qualifications. Its beta, save-layout and rollback conditions do not establish stock features, physical repair or a new hardware BOM.

<a id="20831"></a>
## [20831] Thumbnail Support

The FAQ directs users to the common OMEGA `IMGS` pack. Extract it intact at root; `SELECT` toggles thumbnails in the SD browser. The inspected official loader reads the GBA header game code and builds `/IMGS/B/P/BPRE.bmp` for code `BPRE`, reading `0x4B38` (19,256) bytes. The original pack's assets fit this loader; arbitrary resized cover images need format verification. One independent review notes no thumbnail display in the stock NOR tab. [FAQ][manual], [pinned loader, lines 1409-1435][official-code-thumbnail], [review][review].


The stock renderer starts pixel data at fixed byte offset `0x36` (54) and draws 120 x 80 pixels at two bytes per pixel. It therefore consumes 19,254 header-plus-pixel bytes even though the loader requests 19,256. The code does not validate the returned read count; that request is not proof that every 19,254-byte file is rejected. Channel packing and row order still must match. [Pinned renderer][thumbnail-render], [format tutorial](../../Tutorials/Creating_Thumbnails.md).

<a id="20832"></a>
## [20832] Save State Support

**Unsupported** for stock GBA addon saving. This differs from OMEGA and both Definitive Edition products. An embedded emulator's own state feature or a third party kernel does not establish native stock Air RTS support. [Independent feature comparison][wiki].

<a id="20833"></a>
## [20833] Soft Reset Support

Supported after enabling reset and writing via `WRITE TO NOR ADDON`. The stock default shortcut is `L + R + START`. Wait for the resulting kernel save backup before removing the card. Clean-written games do not contain this addon. [FAQ][manual].

<a id="20834"></a>
## [20834] Sleep Mode Support

**Unsupported** as a stock GBA addon. Do not copy OMEGA's sleep shortcuts into Air setup instructions. A game's own pause/sleep implementation is a separate feature. [Independent comparison][wiki].

<a id="20835"></a>
## [20835] Rumble Support

Built-in rumble and Mode B DS Rumble Pak mode are supported. Configure RUMBLE in Mode A, power off, then move the switch. Firmware 5 lists a Mode B rumble update. A rumble motor running continuously during failed boot is a symptom requiring power-off and diagnosis, not proof of one specific failed chip. [FAQ][manual], [changelog][downloads].

<a id="20836"></a>
## [20836] Link and Multiplayer Compatibility

GBA cable play depends on game and console. Mode B LINK presents the first NOR game for compatible DS Slot-2 detection and standalone use. Use the transition save procedure above; games' own region/migration restrictions still apply. No DS RAM expansion and no native GB link trading through embedded emulation. [FAQ][manual], [comparison][wiki].

<a id="20837"></a>
## [20837] Emulation Support

GB/GBC and NES support is emulated. The reviewed stock release used Jagoomba Color 0.5; software updates and custom kernels may change emulator versions. Compatibility depends on mapper/game and emulator save flushing. No general guarantee for every GB/GBC/NES ROM is justified. [Independent review][review], [FAQ][manual].

<a id="20838"></a>
## [20838] Homebrew Compatibility

GBA homebrew must fit supported NOR/game-mapping constraints and run from an installed entry. Start with a clean write. Extra sensors or custom save protocols need individual testing. DS homebrew requiring a RAM expansion cannot obtain one from Air. [Architecture reference][wiki], [FAQ][manual].

<a id="20839"></a>
## [20839] Additional Features

Standalone mode can boot the first NOR game without browsing microSD. Current firmware supports individually reusable NOR slots. These are distinct from having PSRAM instant loading. The mode switch should be moved only with console power off. [FAQ][manual], [release history][downloads].

<a id="20840"></a>
## [20840] Known Issues

Community reports describe NOR corruption and crashes under some earlier releases; firmware 5 lists compatibility changes. TheMechanix's kernel release documents save-handling improvements as that developer's work. Neither establishes a universal hardware failure rate. Do not recommend unofficial version-byte patches from forum experiments as a standard fix. [Issue discussion][norissue], [developer release][fix].

<a id="20841"></a>
## [20841] Limitations

No PSRAM, stock GBA states, stock sleep or DS RAM expansion. Games require initial NOR writes and share 120 MiB of advertised game space. Active save retention depends on the cell until backup. Retailer reports flag GBAccelerator speeds other than normal as incompatible; this is a configuration-specific report, not evidence all modified consoles fail. [Comparison][wiki], [retailer caveat][retailer].

<a id="20842"></a>
## [20842] Troubleshooting

| Symptom | Diagnose | Reversible action |
| --- | --- | --- |
| SD file will not launch | Not installed to NOR | Write clean, then launch from NOR |
| File/folder missing | Extension, long name, attributes or card errors | Test a backed-up copy with a short name and ordinary writable/archive attributes |
| Progress lost | Pending backup, cell or mode transition | Preserve SD copies; verify backup before changing modes |
| NOR corruption after update | Software/layout or media issue | Back up first; follow the exact release migration note before rewriting |
| Update read/CRC error | Product/file/card/power | Check matching package, supported second card and charged console |
| One game freezes | Addon or modified dump | Preserve save and test a clean write |

The launch FAQ documents a 100-character filename warning and archive/read-only-attribute filtering. These are **version-scoped diagnostic clues**, not proof that every future kernel has identical limits. Do not modify or format the only source save. Persistent failure across known-good media/consoles warrants hardware assessment, not an invented chip diagnosis. [Full FAQ, page 8][archived-manual].

An early [Air report by kobrahCJ](https://gbatemp.net/threads/ez-flash-air-problem-menu-not-working-on-gba-works-on-nds.675492/) distinguishes menu navigation from NOR/save reliability. The owner initially identifies Kernel 1.02 and a frozen Mode A menu on a backlit GBA while a DS works. [EZ-Flash2 replies that the new kernel fixes the issue](https://gbatemp.net/threads/ez-flash-air-problem-menu-not-working-on-gba-works-on-nds.675492/post-10731588); the [owner confirms restored GBA menu navigation](https://gbatemp.net/threads/ez-flash-air-problem-menu-not-working-on-gba-works-on-nds.675492/post-10731644), with NOR-writing and save problems remaining.

A [later rechargeable-battery change together with that kernel](https://gbatemp.net/threads/ez-flash-air-problem-menu-not-working-on-gba-works-on-nds.675492/post-10733018) reportedly improves operation, with crashes still present. The later kernel is unnamed and the combined actions do not isolate a power fault or establish a complete repair.

The author's [diagnostic attachment](https://gbatemp.net/attachments/1758544167691-png.529204/) shows a CRC32 error and B-button return instruction, with no installed/target version; FW3 appears only in the surrounding owner text.

Paluding's [initial Air test](https://gbatemp.net/threads/ez-flash-air-new-960mb-nor-flashcart.673557/post-10731639) and [same-author correction](https://gbatemp.net/threads/ez-flash-air-new-960mb-nor-flashcart.673557/post-10735106) name FW3/K1.04. The later report describes the previously problematic titles working after repeated NOR rewrites on unchanged K1.04. Contact trouble remained the author's hypothesis. These reports establish neither immutable packages or installed source firmware nor a universal fix or safe update path.

<a id="20843"></a>
## [20843] Hardware Repairs

Holder-mounted CR1220 can be replaced after backing up SRAM to SD. Record polarity and holder condition. Board-level oscillator/FPGA/NOR repair instructions with validated Air-specific parts remain **Unknown**. Never apply another model's oscillator frequency or recovery image merely because the board looks similar. [Battery instructions][manual], [board photographs][review].

In a [May 2026 Air report](https://www.reddit.com/r/EzFlash/comments/1trqtk7/ez_flash_air_not_booting/), Tempo_114 says a crash was followed by a Game Boy logo without the Nintendo logo; alternate cards and an attempted Kernel 1.02 installation did not resolve it. The [same owner later reports that a local shop booted the cartridge on a DS and installed firmware successfully](https://www.reddit.com/r/EzFlash/comments/1trqtk7/comment/ooqis1o/). The exact DS model, starting and final firmware/kernel, installation sequence and save-retention result are unspecified, so this remains an attributed recovery case rather than a qualified update path.

A [different contributor in that thread](https://www.reddit.com/r/EzFlash/comments/1trqtk7/comment/ooptgfs/), Leather_Platypus_430, reports improved launching and saving after several combined actions: battery reseating, contact cleaning and replacing SD root files with a release they remember as FW3/K1.04. The report does not isolate which action helped or establish a durable repair. Preserve SRAM and SD backups before maintenance; this anecdote does not justify deleting the only save copy.

<a id="20844"></a>
## [20844] Frequently Asked Questions

| Question | Answer |
| --- | --- |
| Why does loading take longer than OMEGA? | Every game must first be written into NOR. |
| Battery only for RTC? | No, it also preserves active SRAM saves. |
| Can games be deleted freely? | Current firmware supports it; older FAQ text predates the change. |
| Does SD always contain the latest save? | No, complete the kernel backup first. |
| Can I use an OMEGA theme binary? | No, use an explicitly Air-compatible build. |

<a id="20845"></a>
## [20845] Related Guides

[Setup](../../Docs/Setup.md) | [Saves](../../Docs/Save.md) | [Cheats](../../Tutorials/Cheats.md) | [Thumbnails](../../Tutorials/Creating_Thumbnails.md) | [Release chronology](Kernel_Updates/2025_EZ-Flash_Air.md) | [Troubleshooting](../../Troubleshooting/README.md)

[Air and BLUE visual references](../../Resources/Images/Modern.md#1574) | [Source image index](../../Resources/Images/Source_Index.md#1558)

<a id="20846"></a>
## [20846] Sources

- [Full manufacturer Air FAQ][archived-manual] and [product capture][archive-product]: accessed primary documentation, including board and menu photographs.
- [Maker-linked Chinese Air FAQ (`air-cn.pdf`)][historical-folder]: seven-page document without a stated revision, inspected **2027-01-02**. Its ordinary update/save guidance agrees with English, without adding a minimum source version, safe downgrade or later NOR migration qualification. File dates and example HELP labels do not verify a release or a tested cartridge.
- [Manufacturer account announcement][official-account], [initial Air source][official-code-initial] and [current Air source][official-code]: official provenance and pinned code; source revision dates are separate from distribution dates.
- [Recovered original 1.01 archive][early-package]: complete ZIP/member identities and bilingual technical texts inspected; no separate firmware pairing or update prerequisite supplied. [Historical 1.02 maker listing][early-maker-listing] and [community-supplied archive][early-community-102]: inspected kernel matches the published member checksum. The [January 1 publisher follow-up](../../Resources/Research/Modern_Research_Log.md#16467) establishes complete received publisher/community ZIP equality; firmware pairing and immutable first-publication provenance remain unestablished.
- [Recovered manufacturer 1.04/FW3 archive][archived-package]: members, changelog and bytes inspected; current 1.06/FW5 ZIP, members and bytes also inspected.
- [Manufacturer-linked historical Air folder][historical-folder] and [actual retailer 1.05/FW4 archive][intermediate-package]: identical complete ZIP bytes, member identities and original bilingual migration notes inspected.
- [Manufacturer directory][officialdownloads] and [retailer changelog][downloads]: current package selection, with retailer status explicit.
- [Flashcarts Wiki comparison][wiki]: independent technical synthesis, not a manufacturer warranty.
- [Beyond Consoles August 2025 review][review]: independent sample inspection; its inconsistent SRAM unit conversion is not adopted.
- [Makho's power measurements][power]: independent whole-console measurements.
- [GBASP contemporary news][history], [retailer description][product] and [Hand Held Legend notes][retailer]: dated availability, compatibility and stock reports.
- [NOR issue thread][norissue], [TheMechanix release][fix] and [DSSMM release][dssmm]: attributed community observations and optional software.
- [Oxygen Beta 1 release](https://github.com/CouchCoOpRedux/GBA-Oxygen/releases/tag/beta-1) and [pinned developer README](https://github.com/CouchCoOpRedux/GBA-Oxygen/blob/a36125590ac133b176cb414838d862fa3802fb63/README.md): one author-tested FW3/K1.04 unit, untested FW5/K1.06 build and the [qualified save/stock-return handoff](../../Resources/Community/Oxygen.md#17103); source/release metadata only, without payload or guide hardware testing.

<a id="20847"></a>
## [20847] Last Verified Date

2027-01-01 focused publisher 1.02 comparison; earlier source checks retain their own dates. Full FAQ, product metadata/photos, original 1.01 and 1.04/FW3, intermediate 1.05/FW4 and current 1.06/FW5 packages, official account migration and initial/current source were examined. The received publisher 1.02 ZIP now matches the earlier community container in complete bytes; its kernel matches the original maker checksum. Firmware pairing for 1.01/1.02 and accepted source-version bounds remain unknown. The intermediate retailer/manufacturer-folder ZIP identity and stale retailer checksum are now resolved. Current package hashes, resource-image equivalence, SRAM density, revoked 1.03 and the logical NOR reservation are supported. Complete physical BOM/revision chronology, exact historical first-publication dates/source-version bounds, recovery image and broad hardware/game tests remain open. No updater was executed and no physical hardware was tested. [Claim-level audit](../../Resources/Research/Modern_Research_Log.md).

[Return to Index](../../README.md) | [Previous Section: Omega Definitive Edition](2021_EZ-Flash_Omega_Definitive_Edition.md) | [Next Section: Definitive Edition B](2026_EZ-Flash_Omega_Definitive_Edition_B.md)

[manual]: https://www.ezflash.cn/air.pdf
[officialdownloads]: https://www.ezflash.cn/download/
[downloads]: https://www.ezflashomega.com/pages/EZ-Flash-Air-Downloads.html
[product]: https://www.zedlabz.com/products/ez-flash-air-cartridge-for-game-boy-advance-ez-flash
[wiki]: https://www.flashcarts.net/gba-quick-start-guide
[review]: https://www.beyondconsoles.tk/2025/08/ez-flash-air-review-ezflashcn.html
[history]: https://gbasp.ru/news-en-860-ez-flash-air
[power]: https://www.youtube.com/watch?v=I8OkyqVx13U
[retailer]: https://handheldlegend.com/en-it/products/ez-flash-air
[norissue]: https://gbatemp.net/threads/ezflash-air-having-memory-issues-minutes-after-upgrading-to-newer-firmware.683449/
[fix]: https://gbatemp.net/threads/ez-flash-air-kernel-fix.687280/
[dssmm]: https://gbatemp.net/threads/release-ds-style-merkins-mix-dssmm-kernel-for-the-ez-flash-air.687347/

[archive-product]: http://web.archive.org/web/20250721144007id_/https://www.ezflash.cn/product/ez-flash-air/

[archived-manual]: http://web.archive.org/web/20250721150540id_/https://www.ezflash.cn/air.pdf

[archived-package]: http://web.archive.org/web/20260602225259id_/https://www.ezflash.cn/zip/air20250922.zip

[sram-datasheet]: https://datasheet.datasheetarchive.com/originals/scans/Scans-060/DSA2IH0067966.pdf

[official-account]: https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/
[official-code]: https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/ezkernelnew.c
[official-code-initial]: https://github.com/ezflash-team/ezairkernel/blob/3636dfeb28de53ac1d6752c153125fb5ba270102/source/ezkernelnew.c
[official-code-initial-image]: https://github.com/ezflash-team/ezairkernel/blob/3636dfeb28de53ac1d6752c153125fb5ba270102/image.bin
[official-code-map]: https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/ez_define.h#L18-L55
[official-code-save]: https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/ezkernelnew.c#L1634-L1688
[official-code-thumbnail]: https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/ezkernelnew.c#L1409-L1435

[current-package]: https://www.ezflash.cn/zip/air20260929.zip
[official-code-current-image]: https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/image.bin

[thumbnail-render]: https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/ezkernelnew.c#L1966-L1973

[mcp-notice]: https://datasheet.datasheetarchive.com/originals/library/Datasheets-SW19/DSASW00371440.pdf

[historical-folder]: https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d
[intermediate-package]: https://www.ezflashomega.com/downloads/air20260630.zip

[early-package]: http://web.archive.org/web/20250730234527id_/https://www.ezflash.cn/zip/air20250729.zip
[early-maker-listing]: http://web.archive.org/web/20250803202919id_/https://www.ezflash.cn/download/

[early-community-102]: https://gbatemp.net/threads/ez-flash-air-save-problem.675309/post-10840690
