<a id="20700"></a>
# [20700] EZ-FLASH OMEGA Definitive Edition

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|   ___    __  __   ____    ____      _          ____    ____  |
|  / _ \  |  \/  | | ___|  / ___|    / \        |  _ \  | ___| |
| | | | | | |\/| | | |_   | |  _    / _ \       | | | | | |_   |
| | |_| | | |  | | | |__  | |_| |  / ___ \      | |_| | | |__  |
|  \___/  |_|  |_| |____|  \____| /_/   \_\     |____/  |____| |
|                                                              |
|              EZ-FLASH OMEGA DEFINITIVE EDITION               |
|                   MODEL REFERENCE [20700]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

[Return to Index](../../README.md) | [Previous Section: Omega](2018_EZ-Flash_Omega.md) | [Next Section: Air](2025_EZ-Flash_Air.md)

Applicable Models: original Definitive Edition Rev.A and Rev.B. The blue [Definitive Edition B](2026_EZ-Flash_Omega_Definitive_Edition_B.md) is a separate product.

Evidence is attached to sources. Published independent tests are not testing performed by this guide's maintainers.

**Contents**

- [20701 Overview](#20701)
- [20702 Product History](#20702)
- [20703 Release Date](#20703)
- [20704 Hardware Revisions](#20704)
- [20705 Cartridge Identification](#20705)
- [20706 PCB Identification](#20706)
- [20707 Supported Consoles](#20707)
- [20708 Supported Game Systems](#20708)
- [20709 Technical Specifications](#20709)
- [20710 Hardware Components](#20710)
- [20711 Memory Specifications](#20711)
- [20712 Storage Compatibility](#20712)
- [20713 Battery Information](#20713)
- [20714 Power Consumption](#20714)
- [20715 Real-Time Clock](#20715)
- [20716 Firmware History](#20716)
- [20717 Kernel History](#20717)
- [20718 Official Downloads](#20718)
- [20719 Required Software](#20719)
- [20720 Initial Setup](#20720)
- [20721 Firmware Installation](#20721)
- [20722 Firmware Recovery](#20722)
- [20723 Directory Structure](#20723)
- [20724 Installing Games](#20724)
- [20725 Launching Games](#20725)
- [20726 Save Management](#20726)
- [20727 Save File Formats](#20727)
- [20728 Save Backup and Restoration](#20728)
- [20729 Cheat Support](#20729)
- [20730 Theme Support](#20730)
- [20731 Thumbnail Support](#20731)
- [20732 Save State Support](#20732)
- [20733 Soft Reset Support](#20733)
- [20734 Sleep Mode Support](#20734)
- [20735 Rumble Support](#20735)
- [20736 Link and Multiplayer Compatibility](#20736)
- [20737 Emulation Support](#20737)
- [20738 Homebrew Compatibility](#20738)
- [20739 Additional Features](#20739)
- [20740 Known Issues](#20740)
- [20741 Limitations](#20741)
- [20742 Troubleshooting](#20742)
- [20743 Hardware Repairs](#20743)
- [20744 Frequently Asked Questions](#20744)
- [20745 Related Guides](#20745)
- [20746 Sources](#20746)
- [20747 Last Verified Date](#20747)

<a id="20701"></a>
## [20701] Overview

The original Definitive Edition combines PSRAM game loading, game NOR and battery-independent FRAM saves. Mode B adds standalone cartridge/link, DS rumble and DS RAM functions. Its FRAM save must still be backed up to SD before removing the card or changing how the cartridge is used. [Manufacturer FAQ][manual].

<a id="20702"></a>
## [20702] Product History

This followed OMEGA and added FRAM, rumble, RGB indicators and selectable Slot-2 modes. The kernel and a hardware programming document were published by EZ-FLASH. A later Rev.B changed components; the 2026 blue B product changes memory architecture and uses another kernel. [Official repository][code], [hardware comparison][bluehistory].

In the Chinese manufacturer page inspected on **December 30, 2026**, the BLUE firmware warning calls the original EZODE **already discontinued**. This is a dated production-status statement; it does not establish a final production day, remaining dealer stock or the end of software support. The official download page still lists the original DE 1.06 package. [Chinese manufacturer page][official-chinese], [current official downloads](https://www.ezflash.cn/download/).

<a id="20703"></a>
## [20703] Release Date

**Officially Documented:** the manufacturer's archived product-page JSON-LD records publication on **2021-01-11 at 02:37:58 UTC**. EZ-Flash2's manufacturer announcement on GBAtemp is also dated January 11; post #3 says dealer packages were sent that day. An earlier January 1 secondary report is an early-report date, not the formal manufacturer's announcement. Exact regional retail arrival still varies. [Archived product page][archive-product], [manufacturer announcement, posts #1 and #3][official-announcement].

<a id="20704"></a>
## [20704] Hardware Revisions

| Original revision | Manufacturer's identifier | FPGA | Current shared package |
| --- | --- | --- | --- |
| Rev.A | `OMEGA DE` | Spartan-6 LX9 | Firmware 5 |
| Rev.B | `EZODE` | Spartan-6 LX16 | Firmware 7 |
| Separate 2026 B product | Blue `EZODE-B` | Separate hardware/software family | Use `ezbluekernel.bin` |

The manufacturer's revision announcement explicitly says Rev.A and Rev.B share features and the kernel, with different embedded FPGA firmware. Its metadata says January 18, 2022; the displayed article date is January 20 after modification. Treat this as a January 2022 revision announcement, not an established first-production day. [Archived original announcement][revision-primary].

<a id="20705"></a>
## [20705] Cartridge Identification

The original has a GBA-size shell, Mode A/B switch, rumble motor and RGB LED. Compare the board marking, not just a seller's description of "DE B". On the original, `ezkernelnew.bin` is correct; a request for `ezbluekernel.bin` indicates different hardware. [Download identification photographs][downloads].

<a id="20706"></a>
## [20706] PCB Identification

Use both board silkscreen and the FPGA part family. `OMEGA DE`/LX9 and `EZODE`/LX16 distinguish documented original revisions. `EZODE-B` belongs to the blue replacement. Do not infer compatibility from board color alone when a photograph is unclear. [Independent revision account][bluehistory], [manufacturer's programming document][hardwaredoc].

Beyond Consoles' March 2022 review supplies a separately inspected pair of bare-board photographs: **`OMEGA DE`** and **`XC6SLX9`** are legible on the FPGA side, and **`FM28V100-TG`** on the opposite side. These corroborate its pictured **Rev.A** sample. They do not resolve the Rev.B component-photo gap or establish a production-wide bill of materials; no complete faint MCP suffix or fitted-cell part is newly assigned from those images. [Original review, section 3][review], [source-linked image records](../../Resources/Research/Claims/modern_images.json).

Makho's [opened `EZODE` board view at 13:10](https://www.youtube.com/watch?v=WULtAzBXN7A&t=790s) is an additional original video reference. The printed board code is readable in the inspected frame; complete FPGA/MCP markings were not independently readable, and no opposite-face pair was established. It does not supply the missing full Rev.B component register.

<a id="20707"></a>
## [20707] Supported Consoles

GBA, SP, Micro, Nintendo DS and DS Lite via GBA Slot-2. DS expansion/link modes require DS or DS Lite. DSi/3DS have no Slot-2. Analogue Pocket compatibility is firmware/mode-dependent community experience, not a blanket manufacturer guarantee. [Independent review][review], [FAQ][manual].

<a id="20708"></a>
## [20708] Supported Game Systems

Native GBA software; GB/GBC/NES through embedded emulation. DS games run separately through Slot-1, using Mode B only for supported expansion/link features. This does not make the cartridge a native DS game loader. [FAQ][manual], [kernel source][code].

<a id="20709"></a>
## [20709] Technical Specifications

| Item | Original Rev.A/Rev.B |
| --- | --- |
| PSRAM | 256 Mbit = 32 MiB |
| Game NOR | 512 Mbit = 64 MiB |
| Active save technology | Nonvolatile FRAM |
| RTC cell | Holder-mounted CR1025 |
| microSD specification | 4-128 GB, FAT32/exFAT |
| Mode B | LINK, RUMBLE, RAM |

The [manufacturer FAQ][manual] documents operation; the [independent review][review] corroborates the architecture. Neither revision requires an RTC battery to retain FRAM data.

<a id="20710"></a>
## [20710] Hardware Components

The official Rev.A programming document photographs and labels a Spartan-6 `XC6SLX9`, `S71GL064A08` MCP, `S98WS512PE0` MCP, `FM28V100` FRAM, `W25Q16`, `PCF8563`, 32.768 kHz RTC crystal, rumble motor and Mode A/B switch. Rev.B's manufacturer announcement changes the FPGA to LX16. Do not silently extend every other sample part marking to all production substitutions. [Programming document, page 1][hardware-primary], [revision announcement][revision-primary].

<a id="20711"></a>
## [20711] Memory Specifications

| Official documented sample component | Capacity / use |
| --- | --- |
| `S71GL064A08` MCP | 64 Mbit loader NOR + 8 Mbit working SRAM |
| `S98WS512PE0` MCP | 512 Mbit game NOR + 256 Mbit game PSRAM |
| `FM28V100` | 1 Mbit nonvolatile FRAM, equivalent to 128 KiB |

The FRAM map has two 64 KiB banks that together hold a 128 KiB save. It does **not** imply users must save twice. The original developer's code handles both banks for saves larger than 64 KiB. Sample chip identification is primary evidence; full part inventories for every Rev.B batch still require photographs. [Hardware document, pages 1-2][hardware-primary], [save implementation, lines 1061-1116][pinned-code].


A later firsthand comparison reports `S71PL064JA0BAW07` on its older LX16 DE sample. The preserved Spansion A6 datasheet identifies `S71PL064JA0-07` as **64 Mbit NOR plus 16 Mbit pSRAM**, showing why the Rev.A sample's working-SRAM description must not be generalized to every replacement MCP. The board report supplies no PCB photographs, so its fitted part remains **Community Reported**. This working memory is distinct from the 1 Mbit FRAM save component. [Firsthand comparison, section 1.1][later-board-report], [component datasheet, pages 1-2 and 16][s71-datasheet].

Newly inspected [seller-listing photographs][ruten-listing] visibly show **EZODE / SPARTAN-6 / XC6SLX16** on the [logic face][ruten-logic] and **RAMTRON / FM28V100-TG** on a [companion face][ruten-fram]. The listing groups these views but does not authenticate a serial-bound same-unit pair or the earlier text-only `S71PL064JA0BAW07` report. Complete S71/S98 markings, fitted-cell type, working condition and batch-wide parts remain unestablished.

The datasheet's **Advance Information** ordering guide distinguishes order codes from printed BGA markings: the printed mark omits the leading `S` and packing-type designator. Its `BAW`/`07` row appears in a valid-combination list expressly described as planned configurations. This is component nomenclature, not proof of a fitted unit, production batch or replacement compatibility. [Spansion datasheet, printed pages 14 and 16][s71-datasheet].

<a id="20712"></a>
## [20712] Storage Compatibility

Official preparation specifies 4-128 GB cards: FAT32/32 KiB clusters for cards up to 32 GB and exFAT/at least 32 KiB for larger cards. The English manual uses overlapping "32GB and below/above" wording at exactly 32 GB; FAT32/32 KiB is the consistent baseline there. Copy the entire card before formatting. exFAT is supported, not inherently incompatible. [Manufacturer FAQ][manual].

<a id="20713"></a>
## [20713] Battery Information

**Officially Documented:** replaceable CR1025 in a holder, powering the RTC only. FRAM does not require it. Back up saves before opening the cartridge anyway; note polarity and avoid bending the holder. Do not substitute the original OMEGA's soldered CR1220 instructions. [FAQ][manual].

<a id="20714"></a>
## [20714] Power Consumption

Makho's September 2, 2025 follow-up retests both original revisions on a mostly stock AGS-001 with a 9380-based backlight, consistent brightness and 3.7 V supply:

| Tested original DE | Direct loading | NOR boot | Mode B |
| --- | --- | --- | --- |
| Rev.A / LX9 | 183 mA | 197 mA | 200 mA |
| Rev.B / LX16 | 191 mA | 198 mA | 203 mA |

The same run's original-cartridge baseline is 154 mA. These are **whole-console measurements** for the identified samples, not cartridge-only current ratings or universal runtimes. The earlier August 27 comparison's 186/201/209 mA values refer to a separate Rev.A run, as the addendum explicitly clarifies. Do not relabel either set as the separate blue B product. [Independent revision retest][power-revisions], [earlier comparison][power].

A separate historical [public sheet][power-3v-sheet] reports **whole-system min/max current at 3 V**:

| Author's original DE row label | Min | Max |
| --- | --- | --- |
| Release Firmware | 235 mA | 280 mA |
| Release Firmware - LED Disabled | 233 mA | 272 mA |
| RF - MODE B | 249 mA | 291 mA |

This is `Sheet1`, `gid=0`, rows 17-19. The author's linked [written method][power-3v-method] describes fixed maximum volume, a power-switch modification and soldered power leads; its publication metadata is January 11, 2021. The sheet itself does not date each row or identify the exact release FW/K pair, board revision, console/display, SD card, scene or sampling window. It presents the rows as whole-system at 3 V, but identical conditions for every later row were not independently established. Its 5-8 mA stated margin cautions against overinterpreting the small LED-row difference. The nominal Average column equals the min/max midpoint in these quoted rows; a time-integrated mean and actual battery rundown were not established. Keep this dataset separate from the later, more clearly identified 3.7 V retest above.

<a id="20715"></a>
## [20715] Real-Time Clock

Set date/time in the kernel and enable GAME RTC for compatible software. Turning off GAME RTC reduces the game-facing clock function; it is distinct from the menu clock. A dead CR1025 can reset time while FRAM saves still survive. Game-specific RTC data in an imported save can also differ from the hardware clock. [FAQ][manual].

<a id="20716"></a>
## [20716] Firmware History

Checked package label: kernel 1.06, containing Rev.A firmware 5 and Rev.B firmware 7. Firmware 2 was withdrawn after a NOR problem; later releases corrected S71 EEPROM behavior and certain Rev.B instability/S98 compatibility. See [full chronology](Kernel_Updates/2021_EZ-Flash_Omega_Definitive_Edition.md). [Release listing][downloads].

Actual historical publisher archives and their matching manufacturer pages now establish the separate bundles: **1.04 contains FW5 for Rev.A/FW6 for Rev.B**; **1.05 contains FW5 for Rev.A/FW7 for Rev.B**. The September 4, 2024 1.05 listing already describes FW7's S98 `020`-suffix support. Its repetition under a later 1.06 page does not make it a uniquely 1.06 change. These remain original-DE revisions, separate from the newer BLUE product. [1.04 manufacturer passage][historical104-listing], [1.05 manufacturer passage][historical105-listing].

Earlier **K1.03** was distributed in separate **FW4 and FW5** archives. The January 23, 2022 manufacturer page explicitly marks the FW5 package for **both Rev.A and Rev.B** and asks existing 1.03 users to apply it again for the S71 EEPROM fix. Its statement that the kernel had no change is release/version wording; the complete `ezkernelnew.bin` files differ in size and bytes. The older FW4 page does not give a corresponding Rev.B qualification, so its applicability is not inferred from the shared kernel label. [Original FW4 listing][historical103fw4-listing], [FW5 qualification and instruction][historical103fw5-listing].

A third retrieved **K1.03** updater is the [FW6-labelled bundle][historical103fw6-package]. Its matching manufacturer page explicitly assigns **FW5 to Rev.A and FW6 to Rev.B**; it says Rev.A users already on 1.03/FW5 need not download that version. This is the publisher's scoped revision guidance, not a general update or downgrade ladder. [Original revision/checksum passage][historical103fw6-listing].

<a id="20717"></a>
## [20717] Kernel History

Kernel 1.05 added Jagoomba Color 0.5; 1.06 optimizes the NOR driver. The official `k1.06` source/binary commit `12cb68be1d24152f7b6a68ed2abfca0725337207` is dated **2025-09-08**. Do not mistake that source-history date for an independently established first package release date. The archived manufacturer page retains stale `K105` prose under its 1.06 heading; its matching 1.06 payload and changelog resolve which package was inspected. [Official commit][source-commit], [archived manufacturer downloads][archived-downloads].

The literal `K:1.03` occurs in all three retrieved 1.03 updater files labelled FW4, FW5 and FW6. Kernel-version text alone therefore cannot identify the complete dated package or installed firmware generation. No changed code region, runtime equivalence, reason for file-size growth or updater enforcement was examined. [Actual archive identities](../../Resources/Research/Claims/modern_packages.json).

<a id="20718"></a>
## [20718] Official Downloads

The [manufacturer directory][officialdownloads] and [original developer repository][code] are canonical sources. The manufacturer's [archived `omegade-k1.06-fw7.zip`][archived-package] was retrieved and inspected: `ezkernelnew.bin` is 2,562,524 bytes, SHA-1 `939be5c5aef62c3465b99d7bdd8311db1c96ac1a`. It matches the official repository's 1.06 binary byte for byte.

**Stale checksum text:** the retailer's `7243068080de03140f07dbd01ff7520f7713531b` matches the official **1.05** binary at commit `3d308354`, while the inspected 1.06 binary has the digest above. The retailer's first DOWNLOAD link was checked December 30, 2026 and correctly targets the manufacturer's `omegade-k1.06-fw7.zip`; the stale text does not show that the current link serves 1.05. This is static package/link inspection; no firmware was run or flashed. [Retailer page][downloads], [manufacturer package][download-target], [audit details](../../Resources/Research/Modern_Research_Log.md#16405).

The original older publisher ZIPs were subsequently recovered through actual archive captures:

| Archive | Kernel bytes | `ezkernelnew.bin` SHA1 | Literal version label |
| --- | --- | --- | --- |
| [omegade1.03.zip, FW4-labelled][historical103fw4-package] | 2000592 | `c7fa2414ffef71b97596b36bdf7c15253e8526ef` | `K:1.03` at offset 667039 |
| [omegade1.03-fw5.zip][historical103fw5-package] | 2562524 | `d6fc838cdb373ce9ae69ecab6cf9c56029be01e9` | `K:1.03` at offset 667112 |
| [omegade k1.03-fw6.zip][historical103fw6-package] | 2562524 | `7c60430b473dc615cb2ed1142496b8063d3ff71a` | `K:1.03` at offset 667112 |
| [omegade k1.04-fw6.zip][historical104-package] | 2562524 | `849b3fa8bc4c2d16029b9cd3627727d176982aec` | `K:1.04` at offset 668368 |
| [omegade-k1.05-fw7.zip][historical105-package] | 2562524 | `7243068080de03140f07dbd01ff7520f7713531b` | `K:1.05` at offset 668608 |

All five older kernels match their historical manufacturer's displayed SHA1s. The three K1.03 kernel members are stamped August 13, 2021, January 20, 2022 and February 19, 2022; 1.04/1.05 are stamped April 22 and September 2, 2024. These timezone-free member dates do not establish exact first publication. All five ZIPs contain the same original 2021 English/Chinese PDFs as the current 1.06 archive, with no separate version-specific readme/changelog or explicit new source-version minimum. The release changes and revision scope therefore come from the matching historical pages. Full archive hashes and access methods are in the [package ledger](../../Resources/Research/Claims/modern_packages.json). The recovered 1.05 package also corroborates the narrow stale-retailer-checksum mapping without changing the actual current 1.06 download target. The three K1.03 files are different complete updater payloads, without an inferred safe transition or downgrade ladder.

<a id="20719"></a>
## [20719] Required Software

MicroSD reader and archive extractor; no legacy EZ4 patching client for clean GBA games. Optional SimpleDE and DS Style builds must explicitly support original Rev.A/Rev.B. Their folder layouts differ. Torii's author currently limits validated operation to original Rev.B; do not infer support for other boards. [SimpleDE][simple], [DS Style][dsstyle], [Torii author statement][torii].

<a id="20720"></a>
## [20720] Initial Setup

A new unit without previous progress can skip the save-export steps. Preserve any existing card files before preparing storage.

1. Identify original DE. For a last-used Mode B LINK game, complete its [explicit save export](#20728) before continuing.
2. For an already-used Mode A setup, finish pending FRAM-to-SD backup in its working kernel.
3. Power off, then copy the existing card, especially `/SAVER/` and `/RTS/`, to another device.
4. With power off, select Mode A. Prepare a supported card, extract `ezkernelnew.bin` at root, and add your own game/homebrew files.
5. Optional `IMGS` and `CHEAT` packs go at root unchanged.
6. Install the correct kernel. Test one game with Clean Boot.
7. Save in-game, restart into Mode A, accept/finish the save backup, then confirm the game reloads correctly.

Success means both gameplay and the SD backup work. Keep Mode B disabled until normal saving is understood. [FAQ][manual].

<a id="20721"></a>
## [20721] Firmware Installation

1. In the working kernel, complete the pending FRAM-to-SD save backup before copying `/SAVER/`, `/RTS/` and other readable card files to another device. Use a charged console in Mode A. FRAM retention alone does not make the copied SD save current. [Backup procedure][archived-manual].
2. Place the original DE `ezkernelnew.bin` at the microSD root.
3. Hold `R` at power-on and wait for kernel installation.
4. If the kernel offers its embedded revision-appropriate firmware, confirm and wait.
5. Restart only after completion; check both version numbers.

**Do not interrupt updates or substitute Air/OMEGA/blue B files.** Rev.A/Rev.B share this kernel package but receive different FPGA firmware. [FAQ][manual], [release listing][downloads].

The identical older bundled PDFs describe the normal kernel-first/prompted-firmware sequence. They add no explicit 1.04/1.05 source-version minimum, complete accepted-source range, safe downgrade or interruption-recovery procedure. Firmware 2's historical withdrawal remains a separate warning; package numbers alone must not be turned into a transition ladder. [Historical package identities](../../Resources/Research/Claims/modern_packages.json), [original manual][archived-manual].

<a id="20722"></a>
## [20722] Firmware Recovery

Try Mode A, the correct stock file, normal `R` update and another supported card first. The EZ-FLASH team's recovery guide requires a special card image for the original DE, distinct from OMEGA's. Do not choose `UPDATE LOADER` on an unprepared card or use this image for blue B. Recovery-card preparation can erase its data. [Manufacturer-team recovery explanation][recovery].

<a id="20723"></a>
## [20723] Directory Structure

```text
microSD/
  ezkernelnew.bin
  GAMES/Example.gba
  IMGS/
  CHEAT/
  SAVER/Example.sav
  RTS/
  PATCH/
```

`GAMES` is optional organization. The stock kernel creates save/state/patch folders as needed. SimpleDE relocates several folders under `/SYSTEM/`; follow its own instructions when switching. [Source][savesource], [SimpleDE][simple].

<a id="20724"></a>
## [20724] Installing Games

Copy extracted `.gba` files from your own dumps or original homebrew. PSRAM loads ordinary games; `WRITE TO NOR CLEAN/ADDON` installs persistent entries. Original DE normally removes NOR entries from the last backward. Back up progress before erasing installed games. [FAQ][manual].

<a id="20725"></a>
## [20725] Launching Games

Use `A` on a file, then Clean Boot or Boot With Addon. `L`/`R` changes tabs. Test Clean Boot first; addons alter game code. 64 MiB official movie ROM support uses NOR on this 32 MiB PSRAM model. Mode B LINK boots only the first NOR entry. [FAQ][manual], [source][code].

<a id="20726"></a>
## [20726] Save Management

Gameplay updates FRAM; stock kernel startup checks pending-save metadata and copies the associated data to `/SAVER/`, automatically or after confirmation. Complete that backup before SD removal or mode changes. FRAM retention does not mean the SD file is current. [Full manufacturer FAQ, pages 1-3 and 9][archived-manual], [startup call at line 1950 and backup function][pinned-code].

**Source-level limitation:** in the published 1.06 `Check_save_flag` implementation, both the automatic/manual branches call the backup routine, then clear pending metadata; the backup routine's return value is not checked there. Cancelling also reaches the metadata-clearing code. This static observation is not a reproduced hardware failure, but it means users should not assume a failed or declined backup is safely queued for another prompt. Keep free space and external originals; seek recovery before loading another game. [Pinned source, lines 1813-1874][pinned-code].

<a id="20727"></a>
## [20727] Save File Formats

Raw `.sav` files use the ROM basename in `/SAVER/`; code supports the normal EEPROM/SRAM/Flash data sizes up to 128 KiB. `/RTS/` holds different, addon-specific state data. Preserve originals when moving emulator saves, and distinguish the emulator's container from a native GB save. [Official save-type code][savesource].

<a id="20728"></a>
## [20728] Save Backup and Restoration

For normal Mode A, first re-enter the kernel and finish the pending FRAM-to-SD backup, then copy `/SAVER/` externally. Restoring an older file before resolving the pending backup can cause that file to be replaced again.

For Mode B LINK:

1. Back up the previous Mode A game's save before switching.
2. In the NOR menu, select the first game and `LOAD SAV FILE` to put its matching SD save into FRAM.
3. Power off, switch to Mode B, then play/link/save.
4. Power off, return to Mode A and select the same NOR game.
5. Use `SAVE SAV FILE` to copy its FRAM data to its matching SD file before loading another save.

**Choosing the wrong entry can overwrite a valid save.** Retain an external original. These commands are not interchangeable. [Manufacturer mode/save instructions][manual].

<a id="20729"></a>
## [20729] Cheat Support

Stock OMEGA-style `.cht` support. Install `/CHEAT/`, enable the setting, select codes for the exact game/revision, then launch with addons. Select cheats before writing an addon game to NOR. Disable cheats when investigating save corruption. [FAQ][manual].

<a id="20730"></a>
## [20730] Theme Support

No generic stock `.skn` loader. SimpleDE and DS Style customize the kernel itself. DS Style's original-DE release supports Rev.A/FW5 and Rev.B/FW7, excluding blue B. Install stock firmware first and retain its recovery file. [Source][code], [DS Style developer][dsstyle], [SimpleDE][simple].

<a id="20731"></a>
## [20731] Thumbnail Support

Stock `/IMGS/<code character 1>/<code character 2>/<four-character code>.bmp`. `SELECT` toggles the thumbnail in the SD browser. The code reads the ROM's internal game code; renaming the ROM does not change it. Retain the pack structure; see [Thumbnails](../../Tutorials/Creating_Thumbnails.md). [Official image path implementation][savesource].


The stock renderer starts pixel data at fixed byte offset `0x36` (54) and draws 120 x 80 pixels at two bytes per pixel. It therefore consumes 19,254 header-plus-pixel bytes even though the loader requests 19,256. The code does not validate the returned read count; that request is not proof that every 19,254-byte file is rejected. Channel packing and row order still must match. [Pinned renderer][thumbnail-render], [format tutorial](../../Tutorials/Creating_Thumbnails.md).

<a id="20732"></a>
## [20732] Save State Support

Supported through addons and `/RTS/`. State restoration has real hardware register limitations and can produce graphics/audio anomalies. States are not interchangeable with emulator states or ordinary saves. Keep in-game saves as well. [FAQ][manual], [source][code].

<a id="20733"></a>
## [20733] Soft Reset Support

Supported when RESET is enabled and the game launches with addons. Default menu shortcut `L + R + START` can be configured. After returning, let the save-backup process complete. A clean launch does not install this shortcut. [FAQ][manual].

<a id="20734"></a>
## [20734] Sleep Mode Support

Addon sleep supported; configure its key separately from the menu key and use `START + SELECT` to wake. Sleep still draws console power and may not work with every title/hack. It is not a substitute for saving progress. [FAQ][manual].

<a id="20735"></a>
## [20735] Rumble Support

Built-in motor supports compatible GBA/GBC-emulator features and DS Rumble Pak operation. DS operation requires Mode B configured as RUMBLE, with the console off before moving the switch. Ordinary games without rumble support do not gain it automatically. [FAQ][manual], [review][review].

<a id="20736"></a>
## [20736] Link and Multiplayer Compatibility

GBA cable play remains game/console-specific. For DS-to-GBA Slot-2 detection, configure Mode B LINK and the first NOR game's save using [Save Backup and Restoration](#20728). DS migration and bonus features still follow the games' regional/version requirements. DSi/3DS cannot provide the missing Slot-2. GB emulation is not native GB link trading. [FAQ][manual].

<a id="20737"></a>
## [20737] Emulation Support

GB/GBC use Jagoomba Color in current releases; NES uses PocketNES. Game/mapper compatibility is separate from native GBA compatibility. Prior Goomba settings may need adjustment after upgrading; preserve its save container first. Credit the emulator developers listed by EZ-FLASH. [Official source][code], [release credits][downloads].

<a id="20738"></a>
## [20738] Homebrew Compatibility

Clean GBA homebrew is supported. DS homebrew may use Mode B RAM, but it must explicitly support that expansion hardware. Custom kernels can add other loaders; those are software-specific extensions. [Programming document][hardwaredoc], [SimpleDE][simple].

<a id="20739"></a>
## [20739] Additional Features

Mode B offers LINK, RUMBLE or RAM; choose one in Mode A before powering off and moving the switch. RAM can serve compatible DS Browser/homebrew. RGB breathing and SD activity lights are configurable. Keep SD activity visible when relying on its indication of an ongoing operation. [FAQ][manual].

<a id="20740"></a>
## [20740] Known Issues

The official history records revoked firmware 2, S71 EEPROM fixes, and a small affected Rev.B batch's stability fix. The manufacturer's older `K105` text conflicts with its newest 1.06 package heading. Community custom-kernel and Analogue Pocket reports do not establish universal hardware defects. [Release history][downloads], [version reference](Kernel_Updates/2021_EZ-Flash_Omega_Definitive_Edition.md).

<a id="20741"></a>
## [20741] Limitations

32 MiB PSRAM, 64 MiB game NOR, last-first NOR deletion and only the first NOR game in standalone LINK mode. Full-size shell protrudes from DS Lite. FRAM holds active save data, not unlimited game backups. Addons and emulators have title-specific limitations. [FAQ][manual], [review][review].

<a id="20742"></a>
## [20742] Troubleshooting

| Symptom | Diagnose first | Reversible next step |
| --- | --- | --- |
| Wrong update filename requested | Board identity | Use matching original-DE file; do not rename blue B firmware |
| Old save returns | Pending FRAM backup or wrong basename | Preserve both copies and resolve the pending save before restoring |
| Mode B has wrong progress | Wrong game in FRAM | Follow manual LOAD/SAVE commands with external backups |
| Addon freeze | Patch/game conflict | Test same game with Clean Boot |
| RTC resets | Cell or settings | Recheck settings, then inspect CR1025 holder/polarity |
| NOR failure | Old software/card/read issue | Check current stock release and second card before full erasure |

Back up before filesystem repair or formatting. Persistent failure across known-good cards/consoles warrants repair assessment, not a guessed component replacement. [Troubleshooting index](../../Troubleshooting/README.md).

An [author-dated August 2023 account by BG6TNB](https://bg6tnb.github.io/gba-follow-up.html) describes failures that persisted after software/card changes and dealer replacement of the DE, while another refurbished GBA reportedly ran the games successfully. Exact cartridge revision, software versions and a controlled test matrix are unspecified. This supports an attributed alternate-console troubleshooting example, not a failed DE part or a qualified cartridge repair.

In [Kirtide's January 2022 account](https://gbatemp.net/threads/ez-flash-definitive-ed-m-l-and-other-eeprom-64k-games-not-saving.604005/post-9721863), selective save failures were [reported resolved](https://gbatemp.net/threads/ez-flash-definitive-ed-m-l-and-other-eeprom-64k-games-not-saving.604005/post-9722996) after [manufacturer update advice](https://gbatemp.net/threads/ez-flash-definitive-ed-m-l-and-other-eeprom-64k-games-not-saving.604005/post-9722956). The mutable latest-download link identifies neither installed/applied versions nor a container; durability and a safe transition ladder are unestablished. The thread's earlier K1.03/FW4 directions concern a separate owner.

<a id="20743"></a>
## [20743] Hardware Repairs

RTC-cell replacement is holder-based; FRAM saves do not rely on the cell. Missing Nintendo-logo problems have a manufacturer-team repair discussion, but clock frequency and parts must match the exact board. There is no universal "replace the oscillator" diagnosis. [Repair discussion][repairs], [RTC instructions][manual].

In a separate [original-DE discussion](https://www.reddit.com/r/Gameboy/comments/1kdx4gu/), InfiniteAir [reports a replacement working in May 2025](https://www.reddit.com/r/Gameboy/comments/1kdx4gu/comment/mulj8tk/) and [reconfirms its operation in March 2026](https://www.reddit.com/r/Gameboy/comments/1kdx4gu/comment/o90tqbn/). No specific failed part or qualified component repair is established. Another contributor's [annotated EZODE preview](https://www.reddit.com/r/Gameboy/comments/1kdx4gu/comment/p7bjs5e/) remains a source-only derivative; it is not paired to the owner's unit or a complete Rev.B component inventory.

In a separate [January 2025 report](https://gbatemp.net/threads/ez-flash-omega-de-visual-glitches-when-running-games-off-sd-card-but-work-fine-from-nor-memory.665552/), Cencil describes graphical errors during normal SD loading that were absent when running the same titles from NOR, across several hosts and cards. [EZ-Flash2 conditionally suggests a poor BGA joint and recommends contacting the dealer for a replacement](https://gbatemp.net/threads/ez-flash-omega-de-visual-glitches-when-running-games-off-sd-card-but-work-fine-from-nor-memory.665552/post-10574271). The [owner's final reply](https://gbatemp.net/threads/ez-flash-omega-de-visual-glitches-when-running-games-off-sd-card-but-work-fine-from-nor-memory.665552/post-10574296) states an intention to obtain one; it does not establish a completed exchange, confirmed failed part or repair. The hardware revision and exact version pairs are unspecified.

<a id="20744"></a>
## [20744] Frequently Asked Questions

| Question | Answer |
| --- | --- |
| Is original Rev.B the blue B? | No, board `EZODE` and blue `EZODE-B` use different product kernels. |
| Does a dead battery erase saves? | FRAM is nonvolatile; the cell maintains RTC. |
| Is the SD always current? | No, complete the kernel backup before removing it. |
| Must Pokemon be saved twice? | No verified general requirement; normal 128 KiB Flash saves are supported. |
| Can all themes run on both original revisions? | Only builds whose developer explicitly supports both. |

<a id="20745"></a>
## [20745] Related Guides

[Setup](../../Docs/Setup.md) | [Saves](../../Docs/Save.md) | [Themes](../../Tutorials/Creating_Themes.md) | [Thumbnails](../../Tutorials/Creating_Thumbnails.md) | [Release chronology](Kernel_Updates/2021_EZ-Flash_Omega_Definitive_Edition.md) | [Blue B identification](2026_EZ-Flash_Omega_Definitive_Edition_B.md)

[DE battery-side photographs](../../Resources/Images/Modern.md#1571) | [DE operating-mode switch](../../Resources/Images/Modern.md#1572) | [DE hardware-revision identification](../../Resources/Images/Modern.md#1573)

[Torii community kernel](../../Resources/Community/Torii.md): author-tested on original Rev.B/LX16/FW7; current Rev.A hold-off notice; BLUE unsupported. [ZaindORp's enhanced kernel](../../Resources/Community/ZaindORp.md) separately targets original DE, excludes BLUE and warns that its optional NOR layout affects other kernels. Its historical Rev.B UI issue is not a working-hardware qualification.

<a id="20746"></a>
## [20746] Sources

- [Manufacturer FAQ][manual], [kernel][code], [save/image source][savesource] and [programming document][hardwaredoc]: Officially Documented; complete user/programming PDFs and pinned source were retrieved; relevant PCB, menu and save pages were visually checked.
- [Manufacturer downloads][officialdownloads] and [retailer changelog][downloads]: canonical directory and secondary release listing; no firmware was flashed.
- [Historical 1.04 manufacturer listing][historical104-listing] and [1.05 listing][historical105-listing], with their actual [1.04][historical104-package]/[1.05][historical105-package] ZIPs: matched hashes, revision-specific firmware descriptions and unchanged original PDF manuals.
- [Original K1.03/FW4 listing][historical103fw4-listing] and [K1.03/FW5 both-revision qualification][historical103fw5-listing], with the actual [FW4][historical103fw4-package]/[FW5][historical103fw5-package] archives: different complete updater identities despite the repeated kernel version.
- [Original K1.03 FW5/Rev.A and FW6/Rev.B qualification][historical103fw6-listing], with the [third actual K1.03 updater archive][historical103fw6-package]: matching publisher checksum and unchanged original manuals.
- [Beyond Consoles review][review]: independently documented sample operation and separately inspected, full-resolution Rev.A board photographs. The publisher's March 15, 2022 article date is not a verified photograph-capture date; reuse rights remain unknown and the images are source-linked only.
- [Ruten listing photographs][ruten-listing]: original-DE EZODE/LX16 identification context and a separately pictured FM28V100-TG face. Seller `kid7ye` / 黑貓先生 publishes photographs watermarked `闲鱼号：星际豆包数码达人`; photographer/account relationships and reuse rights are unknown, so images remain source links. The displayed November 28, 2026 listing date is not a camera date; timezone is unverified.
- [Makho's power test][power]: whole-console measurements in the stated setup.
- [Early report][early] and [GBAtemp news archive][announcement]: dated announcement evidence.
- [GBASP revision comparison][bluehistory]: independent history; manufacturing motives remain commentary.
- [SimpleDE][simple], [DS Style][dsstyle], [Torii][torii]: original community developers, compatibility restricted to their stated targets.
- [Issue #9][correction]: community corrections and attributed FRAM-capacity evidence.
- [EZ-FLASH recovery explanation][recovery] and [repair discussion][repairs]: original team guidance.

<a id="20747"></a>
## [20747] Last Verified Date

2026-12-30 historical-package follow-up; earlier checks retain their own dates. Full official user/programming PDFs, original revision announcement, pinned source, three distinct K1.03 updater archives labelled FW4, FW5 and FW6, plus actual 1.04/1.05/1.06 archives were retrieved. Historical payload SHA1s match the corresponding manufacturer pages, and 1.05 confirms the stale retailer checksum mapping; the current 1.06 binary was compared with the original repository. The FW5 page explicitly qualifies both original revisions; the earlier FW4 page's Rev.B scope remains unestablished. No firmware execution, physical testing or exhaustive batch verification occurred. A later independent test now supplies a revision-specific power comparison. Remaining work includes exact historical release/source-version bounds, production BOMs, broader per-batch power tests, peripheral matrices and recovery/downgrade validation. In particular, a legible original Rev.B board pair independently linking `EZODE`/`XC6SLX16` to complete S71/S98 part markings remains open; the [focused photo-search record](../../Resources/Research/Modern_Research_Log.md#16420) documents examined leads. [Claim-level audit](../../Resources/Research/Modern_Research_Log.md).

Focused document recheck: **2027-01-01**, Spansion A6 ordering and package-marking notes on printed pages 14 and 16. Earlier board/software evidence retains its own dates; no cartridge was tested.

Focused support-source recheck: **2027-01-01**, original January 2025 three-post DE discussion. The conditional dealer-replacement advice is separate from a confirmed repair or completed exchange.

Focused photo recheck: **2027-01-02**, two unchanged 800 × 600 listing photographs independently inspected. EZODE/LX16 and the companion FRAM mark are readable; complete MCP parts and authenticated same-unit pairing remain open. No cartridge was tested.

[Return to Index](../../README.md) | [Previous Section: Omega](2018_EZ-Flash_Omega.md) | [Next Section: Air](2025_EZ-Flash_Air.md)

[manual]: https://www.ezflash.cn/omegade-en.pdf
[officialdownloads]: https://www.ezflash.cn/download/
[code]: https://github.com/ez-flash/omega-de-kernel
[savesource]: https://github.com/ez-flash/omega-de-kernel/blob/main/source/ezkernelnew.c
[hardwaredoc]: https://github.com/ez-flash/omega-de-kernel/blob/main/EZ-FLASH%20OMEGA%20DE%20DOCUMENT.pdf
[downloads]: https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-Downloads.html
[review]: https://www.beyondconsoles.tk/2022/03/ez-flash-omega-definitive-edition.html
[power]: https://www.youtube.com/watch?v=I8OkyqVx13U
[early]: https://gbasp.ru/news-en-173-ez-flash-de
[announcement]: https://gbatemp.net/news/author/tom-white/
[bluehistory]: https://gbasp.ru/index-en.php?p=1045
[simple]: https://github.com/Sterophonick/omega-de-kernel
[dsstyle]: https://gbatemp.net/download/ds-style-for-ez-flash-omega-definitive-edition.39874/
[torii]: https://gbatemp.net/threads/torii-a-custom-kernel-for-the-ez-flash-omega-de.686735/
[correction]: https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/9
[recovery]: https://gbatemp.net/threads/how-to-make-your-sd-card-to-ez-flash-omega-de-recovery-able.584611/
[repairs]: https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/

[archive-product]: http://web.archive.org/web/20210111161856id_/https://www.ezflash.cn/product/ez-flash-omega-definitive-edition/

[hardware-primary]: https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/EZ-FLASH%20OMEGA%20DE%20DOCUMENT.pdf

[pinned-code]: https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/source/ezkernelnew.c

[archived-manual]: http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf

[archived-downloads]: http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/

[archived-package]: http://web.archive.org/web/20260602225243id_/https://www.ezflash.cn/zip/omegade-k1.06-fw7.zip

[revision-primary]: http://web.archive.org/web/20220524153950id_/https://www.ezflash.cn/ez-flash-omega-definitive-edition-added-a-new-revision/

[source-commit]: https://github.com/ez-flash/omega-de-kernel/commit/12cb68be1d24152f7b6a68ed2abfca0725337207

[official-announcement]: https://gbatemp.net/threads/ez-flash-omega-definitive-edition-announced.580634/

[power-revisions]: https://www.youtube.com/watch?v=WULtAzBXN7A

[thumbnail-render]: https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/source/ezkernelnew.c#L2165-L2173

[later-board-report]: https://www.omega.im/922/
[s71-datasheet]: https://www.datasheetarchive.com/datasheet/S71PL064JA0/Spansion?term=s71pl064ja0&version=1
[fram-component]: https://www.infineon.com/part/FM28V100-TG

[download-target]: https://www.ezflash.cn/zip/omegade-k1.06-fw7.zip "Correct original DE 1.06 manufacturer target"

[power-3v-sheet]: https://docs.google.com/spreadsheets/u/0/d/1baIDOZlUjERhOsmc5Uexz-6v63oGIfMhQQ3zYBDSzL8/htmlview/sheet?headers=true&gid=0 "Makho whole-system current table, Sheet1 gid 0"
[power-3v-method]: https://www.youtube.com/watch?v=HrGTzSrdCyA "Original written test description; no video/audio inspection"

[official-chinese]: https://cn.ezflash.cn/ "Manufacturer Chinese BLUE warning distinguishes the discontinued original EZODE, checked December 30, 2026"

[historical104-listing]: http://web.archive.org/web/20240502132810id_/https://www.ezflash.cn/download/
[historical105-listing]: http://web.archive.org/web/20240904165004id_/https://www.ezflash.cn/download/
[historical104-package]: http://web.archive.org/web/20240805151009id_/https://www.ezflash.cn/zip/omegade%20k1.04-fw6.zip
[historical105-package]: http://web.archive.org/web/20240907060117id_/https://www.ezflash.cn/zip/omegade-k1.05-fw7.zip

[historical103fw4-listing]: http://web.archive.org/web/20210831130418id_/https://www.ezflash.cn/download/
[historical103fw5-listing]: http://web.archive.org/web/20220123014034id_/https://www.ezflash.cn/download/
[historical103fw4-package]: http://web.archive.org/web/20210831130442id_/https://www.ezflash.cn/zip/omegade1.03.zip
[historical103fw5-package]: http://web.archive.org/web/20220223045229id_/https://www.ezflash.cn/zip/omegade1.03-fw5.zip

[historical103fw6-listing]: http://web.archive.org/web/20240304081419id_/https://www.ezflash.cn/download/
[historical103fw6-package]: http://web.archive.org/web/20220327212519id_/https://www.ezflash.cn/zip/omegade%20k1.03-fw6.zip

[ruten-listing]: https://www.ruten.com.tw/item/22648276847477/
[ruten-logic]: https://a.rimg.com.tw/c1/0b7/3af/kid7ye/b/75/22648276847477_989.jpg
[ruten-fram]: https://a.rimg.com.tw/c1/0b7/3af/kid7ye/b/75/22648276847477_115.jpg
