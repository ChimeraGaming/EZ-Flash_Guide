<a id="21300"></a>
# [21300] EZ-FLASH V

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|                          __     __                           |
|                          \ \   / /                           |
|                           \ \ / /                            |
|                            \ V /                             |
|                             \_\                              |
|                                                              |
|                          EZ-FLASH V                          |
|                   MODEL REFERENCE [21300]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable models: EZ-FLASH V; revisions are distinguished below.

[Return to Index](../../README.md) | [Model Directory](../README.md) | [Previous Section](2007_EZ-Flash_3in1.md) | [Next Section](2008_EZ-Flash_V_Plus.md)

Evidence terms are used literally: **Officially Documented** identifies manufacturer material; **Independently Verified** identifies documented independent testing with its scope stated; **Community Reported** is a report with limited confirmation; **Unverified** needs stronger evidence; **Unknown** means the reviewed sources did not settle the point; **Not Applicable** explains a category that does not apply. No hardware testing was performed for this guide.

Page contents:

- [21301] [Overview](#21301)
- [21302] [Product History](#21302)
- [21303] [Release Date](#21303)
- [21304] [Hardware Revisions](#21304)
- [21305] [Cartridge Identification](#21305)
- [21306] [PCB Identification](#21306)
- [21307] [Supported Consoles](#21307)
- [21308] [Supported Game Systems](#21308)
- [21309] [Technical Specifications](#21309)
- [21310] [Hardware Components](#21310)
- [21311] [Memory Specifications](#21311)
- [21312] [Storage Compatibility](#21312)
- [21313] [Battery Information](#21313)
- [21314] [Power Consumption](#21314)
- [21315] [Real-Time Clock](#21315)
- [21316] [Firmware History](#21316)
- [21317] [Kernel History](#21317)
- [21318] [Official Downloads](#21318)
- [21319] [Required Software](#21319)
- [21320] [Initial Setup](#21320)
- [21321] [Firmware Installation](#21321)
- [21322] [Firmware Recovery](#21322)
- [21323] [Directory Structure](#21323)
- [21324] [Installing Games](#21324)
- [21325] [Launching Games](#21325)
- [21326] [Save Management](#21326)
- [21327] [Save File Formats](#21327)
- [21328] [Save Backup and Restoration](#21328)
- [21329] [Cheat Support](#21329)
- [21330] [Theme Support](#21330)
- [21331] [Thumbnail Support](#21331)
- [21332] [Save State Support](#21332)
- [21333] [Soft Reset Support](#21333)
- [21334] [Sleep Mode Support](#21334)
- [21335] [Rumble Support](#21335)
- [21336] [Link and Multiplayer Compatibility](#21336)
- [21337] [Emulation Support](#21337)
- [21338] [Homebrew Compatibility](#21338)
- [21339] [Additional Features](#21339)
- [21340] [Known Issues](#21340)
- [21341] [Limitations](#21341)
- [21342] [Troubleshooting](#21342)
- [21343] [Hardware Repairs](#21343)
- [21344] [Frequently Asked Questions](#21344)
- [21345] [Related Guides](#21345)
- [21346] [Sources](#21346)
- [21347] [Last Verified Date](#21347)

<a id="21301"></a>
## [21301] Overview

EZ-FLASH V is a Nintendo DS Slot-1 flash cartridge. It loads DS-mode software from microSD. GBA memory, rumble and expansion RAM come from a separate compatible Slot-2 device, usually the 3in1, rather than the Slot-1 card itself. [Platform reference][V4], [operation][V3].

<a id="21302"></a>
## [21302] Product History

V was EZ-FLASH's original DS Slot-1 design, officially announced December 11, 2006. The early menu integrated MoonShell and used an internal loader plus microSD `shell/` resources, with separate clean/hybrid workflows. New Year Edition followed December 21, 2007. The official product description says its changes were box/case/gifts; community discussion reports a hardware distinction and card/save issues. Preserve that disagreement rather than assert an unverified universal electrical redesign. [Original announcement][V16], [early instructions][V17], [NYE announcement][V19], [official comparison][V20], [community discussion][V5].

<a id="21303"></a>
## [21303] Release Date

**Official announcement:** December 11, 2006, at 17:54 in the manufacturer's dated article. Exact first retail sale remains unknown. New Year Edition's official dated announcement is **December 21, 2007**, earlier than the December 26 community repost. The old combined 2007-2010 path remains as a compatibility landing page. [Original V article][V16], [NYE article][V19], [later repost][V2].

<a id="21304"></a>
## [21304] Hardware Revisions

Original V and New Year Edition are documented commercial variants. The official NYE article describes new packaging, cartridge case, retractable stylus, screen cleaner and thumb pen at the same price. A later official product page calls the difference box/case/gifts only. Contemporary community discussion identifies hardware/card-save differences; a complete corroborated PCB register was not recovered. Both remain non-SDHC original-V devices. Do not treat accessory bundles or a different label as proof of V Plus compatibility. [Official NYE][V19], [official comparison][V20], [community scope][V5].

<a id="21305"></a>
## [21305] Cartridge Identification

Identify the actual printed product name and Slot-1 connector. Record the menu hardware/firmware/kernel fields if available. A bundle with a GBA-shaped expansion contains two devices with separate requirements. Shell color, a DS menu game icon, and seller shorthand such as EZ5 are insufficient to select an updater. [Illustrated operation][V4], [family documentation][V3].

<a id="21306"></a>
## [21306] PCB Identification

Record board codes and both PCB sides to distinguish original/NYE production. The preserved reference distinguishes V1/V2 (New Year Edition) for the original-V bootloader procedure, but a universal chip-code mapping was not established. [Archived original-V documentation][V3].

xavmax's original V review, displayed **January 17, 2007 at 13h10** with no stated timezone, supplies a [logic-side photograph][V40] and an [opposite-side photograph][V41]. These are two views of one review sample. The paper barcode is not a PCB silkscreen identifier, and no numeric revision, production date or NYE/Plus/Vi mapping follows from the barcode, image filenames or displayed post date. [Original review][V39].

<a id="21307"></a>
## [21307] Supported Consoles

Nintendo DS and DS Lite. **Unsupported on an ordinary DSi/3DS setup:** original V and V Plus were not the DSi-compatible Vi product. GBA, GBA SP and Game Boy micro do not have DS Slot-1. [Historical compatibility index][V13].

<a id="21308"></a>
## [21308] Supported Game Systems

Native DS `.nds` programs in DS mode. GBA execution requires a separate Slot-2 memory cartridge on DS/DS Lite, or a separately compatible software interpreter with its own limits. `.3ds` images and DSi-exclusive operation are not supported native formats. GB/GBC/NES are emulator tasks. [Platform scope][V4], [expansion operation][V12].

<a id="21309"></a>
## [21309] Technical Specifications

| Item | Status |
| --- | --- |
| Host interface | Nintendo DS Slot-1 |
| Main game storage | Removable microSD |
| Native game format | `.nds` |
| GBA expansion memory | Separate Slot-2 cartridge required |
| Logic/boot-memory capacities | Unknown across all production boards |

Do not copy 3in1's NOR/PSRAM figures into this card's specifications. [Product operation][V3].

<a id="21310"></a>
## [21310] Hardware Components

The cartridge contains Slot-1 interface logic, internal boot storage and the microSD interface. A complete verified bill of materials was not recovered. A 3in1 supplied in a bundle has its own NOR, PSRAM, save SRAM and battery; those parts are not inside EZ-FLASH V. [Expansion distinction][V3].

The unchanged original review photograph visibly reads **Actel ProASIC3**, `A3P250`, `VQG100` and `0641` on `U2`. Adjacent `U1` has a scuffed or obscured marking that cannot supply a reliable part number. The opposite face shows a metal microSD socket, an eight-pin `U3` package and an unpopulated `U4` footprint; the full `U3` and oscillator markings remain unreadable. This is component identification on one photographed sample, without a memory-capacity measurement or a universal production specification. [Logic-side original][V40], [socket-side original][V41].

<a id="21311"></a>
## [21311] Memory Specifications

**Not Applicable:** user GBA PSRAM/NOR capacity for the Slot-1 card. **Unknown:** complete internal logic/boot-memory sizes across revisions. DS game saves and game storage must be distinguished from boot memory, and from separate 3in1 save SRAM. [Platform reference][V4], [expansion operation][V12].

<a id="21312"></a>
## [21312] Storage Compatibility

Original V and NYE require **non-SDHC microSD, 2 GB or smaller** as the conservative baseline. A card labeled microSDHC does not become compatible merely by formatting it FAT16. Use FAT16 for the documented older-bootloader workflow; card and filesystem support are separate checks. [Historical compatibility/bootloader notes][V6].

The [maker-linked manual, printed updated January 2, 2007][V44], advises **FAT32** and also permits **FAT16**. That early manual advice is distinct from the later **1.61 update's explicit FAT16 requirement**. Keep the exact installed-loader instructions; this historical qualification does not add SDHC support or require changing a working card's format. [Later 1.61 requirement][V18].


<a id="21313"></a>
## [21313] Battery Information

**Not Applicable to routine Slot-1 save maintenance:** no user coin cell is required for the ordinary DS save-file workflow documented here. The DS console supplies its own system clock. A separate 3in1 battery retains that expansion's pending GBA save and must be managed separately. [DS save-method discussion][V8], [expansion save behavior][V12].

<a id="21314"></a>
## [21314] Power Consumption

**Community Reported:** Opium records **4 h 40 with V versus 4 h 55 with retail** in a European black DS Lite, fully charged, brightness 4/full sound, using a SanDisk Ultra II 1 GB/FAT32 and a New Super Mario Bros. menu/attract loop. This is whole-system runtime, not cartridge current. Exact kernel, battery condition, Slot-2 population and repetitions are unspecified. **Unknown:** a comparable current ranking. [Original written test][V38].

<a id="21315"></a>
## [21315] Real-Time Clock

**Not Applicable as an added cartridge RTC.** DS programs use console time facilities. A separate 3in1 does not add native RTC for GBA games. A battery on another cartridge in the bundle does not establish RTC inside the Slot-1 card. [Expansion hardware reference](https://wiki.gbatemp.net/wiki/EZ-Flash_3_in_1).

<a id="21316"></a>
## [21316] Firmware History

Original V has an internally updated loader and a separate microSD software history. The official January 2007 instructions use `shell/` resources and an internal loader upgrade. The October 2007 1.61 article explicitly names **`ez5upldr.bin`** and FAT16 for that transition. The actual October 13-named manufacturer ZIP contains `ez5upldr.bin`; later manufacturer bundles contain separate `ez5sys.bin` and `EZ5upldr.bin` files. [Early instructions][V17], [1.61 notice][V18], [package metadata](../../Resources/Research/Claims/ds_gb_packages.json).

The preservation README offers **1.68 or 1.70** for an outdated original-V bootstrap, distinguishing black/white-text versus newer blue boot menus. These are documented alternatives, rather than evidence that both versions must be installed consecutively. Independently recovered January 17- and February 2-named manufacturer ZIPs contain the **same 188480-byte `EZ5upldr.bin`** alongside different `ez5sys.bin` kernels. The archive's corresponding repackaged 1.68/1.70 downloads timed out, so their member equality was not assumed. No bootloader was flashed or universal downgrade support established. [Preservation notes][V6], [named historical inventory][V34], [January original package][V32], [February original package][V33].

<a id="21317"></a>
## [21317] Kernel History

Primary snapshots document early 1.33, 1.61, 1.86 and the later **2.0RC20** branch. The recovered November 2016 and June 2026 official directories still list 2.0RC20 for V/V Plus/old Vi. Its recovered archive has root `ez5sys.bin`, `EZ5Shell/` and `changelogs.txt`; member timestamps are January 26, 2011. Those timestamps are evidence of package contents, not an independently verified first-publication day. [Early1.33][V17], [1.61][V18], [1.86][V23], [2016 listing][V25], [2026 listing][V36], [actual package][V26].

The actual maker-linked [**1.33 archive**][V43] contains only **`ez5upldr.bin`**, 726,080 bytes. It has no `ez5sys.bin`, shell resources or readme/changelog. The [maker article][V17] separately requires root **`shell/`** and links `ez5shell061227.zip`; that resource payload was not acquired in this research. The article retains a December 19, 2006 timestamp while its title names a January 11, 2007 update. The loader ZIP timestamp is January 11 at 09:48:08, timezone unspecified; its capture is January 15. These dates do not independently establish first publication. This is original-V evidence, without a source-version minimum, safe transition/recovery guarantee or inferred NYE/V Plus/Vi applicability.

The official 1.86 page credits direct-to-microSD saving among changes since 1.70; community discussions identify the practical 1.72-era transition. Thus later direct saving must not be projected onto the early hardware-flash save-buffer workflow. [Primary cumulative changelog][V23], [contemporary transition discussion][V5].

The actual [1.90OB11 archive][V42] has **226 members**, with root **`ez5sys.bin` plus `moonshl/`**, rather than `EZ5Shell/`. It contains no `ez5upldr.bin` or bundled readme/changelog. The kernel ZIP timestamp is **April 1, 2009, 14:08:30**, timezone unspecified; neither that timestamp nor the July 31, 2011 archive capture establishes first publication. No installed-source firmware minimum or recovery path is supplied.

Its `moonshl/Lang/English.ini` help labels **R+X** as GBA saver backup, **R+Y** as saver loading and **R+A** as running the 3in1 card. These are version-specific shipped labels, not a hardware test, memory-bank map or universal later-kernel controls. [Package and ordinary help text][V42].


A manufacturer-hosted support post by **听风** (displayed supermoderator), dated **August 20, 2010**, assigns **V/V Plus/old-firmware Vi** to **2.0RC17**, and **Vi firmware[101]** to **3.0OB2**. The actual September 6 capture retains those branch labels and publisher links; at the earlier notice-only review, those two payloads had not yet been inspected. This is historical installed-firmware context, without a new Vi hardware class or a safe transition/recovery guarantee. [Original support announcement][V46].

**Later January 1, 2027 package follow-up:** the actual RC17 RAR4 contains **52 entries: 45 files and 7 directories**, with root `ez5sys.bin` (481,856 bytes), `RC17logs.txt` and `EZ5Shell/`. The kernel contains the literal `2.0 RC17`. The log includes RC17/RC16/RC15 sections and has an August 23, 2010 member date, later than the August 20 notice; neither member nor January 2015 capture dates authenticate first publication. No `.nds` updater file or separate prerequisite README is listed. [Inspected RC17 archive][V47].

A later January 1, 2027 static follow-up recovered the original-host **RC16.rar**: **51 entries (44 files/seven directories)**, root `ez5sys.bin` (479,296 bytes), `RC16logs.txt` and `EZ5Shell/`. The kernel contains **2.0 RC16**. The cumulative notes report fixes for **some soft-reset issues** and retain RC15 history; this is not a universal reset result. April 30, 2010 member dates and the February 2012 capture do not establish first publication or a safe update path. [Inspected RC16 archive][V48].

The inspected **2.0RC18.rar** contains **51 entries (44 files/seven directories)**, root `ez5sys.bin` (487,488 bytes) and `EZ5Shell/`. The kernel contains **2.0 RC18**; the manifest lists no changelog or separate prerequisite README. Its November 4, 2010 kernel member date and January 2015 capture do not establish first publication or a safe update path. [Inspected RC18 archive][V49].

The inspected **2.0RC6_9-18.rar** contains **34 entries (28 files/six directories)**, root `ez5sys.bin` (460,864 bytes) and `EZ5Shell/`. Its kernel contains **2.0 RC6**; no changelog is listed. September 18, 2009 kernel member metadata and the January 2015 capture do not establish first publication or a safe update path. [Inspected RC6 archive][V50].

The inspected **190ob10.zip** contains **226 entries (214 files/12 directories)**, root `ez5sys.bin` (776,256 bytes) and `moonshl/`, rather than the later `EZ5Shell/` tree. Its kernel contains literal **1.90 beta 10**. The bundled English help identifies its own older **EZ5 Plus/kernel 1.72** adaptation and describes `SAVE` and `GBASAVE` backup locations; this is carried-forward documentation, not a beta10 or Vi-specific runtime test. March 18, 2009 kernel metadata and the February 2021 capture are not first-release proof. Neither archive lists a `.nds` updater or dedicated prerequisite README. Accepted source-version and transition safety remain unestablished. [Inspected beta10 archive][V51].

The inspected **ez5kernel080806.zip**, linked as **1.86 for V/V Plus** by the original 2008 maker directory, contains **218 entries (207 files/11 directories)**, root `moonshl/` and `ez5sys.bin` (776,256 bytes). Its kernel contains the static title `Help EZ5 1.86`. The shipped English menu labels R+X as GBA-saver backup and R+Y as loading; `moonshl.ini` identifies `moonshl.sav` as MoonShell settings, not an NDS game-save path. August 6, 2008 kernel metadata and the January 2015 capture do not establish first publication, Vi applicability or a safe update path. [Inspected original 1.86 archive][V52].

<a id="21318"></a>
## [21318] Official Downloads

The current [manufacturer directory](https://www.ezflash.cn/download/) remains the starting point. Its recovered November 2016 snapshot assigns **2.0RC20** to V/V Plus/old Vi and **3.0OB8** to Vi 705/805, with v108a and Unbricker 2.0 listed separately. Do not follow a link merely because of its nearby label: that page incorrectly links its IV 1.77 label to the DS 2.0RC20 archive. [Official recovered listing][V25].

Actual manufacturer-host archive captures of 2.0RC20, 3.0OB8 and v108a were retrieved and their manifests/readmes inspected without running them. The 2.0RC20 URL ends `.rar` but the payload is ZIP. The former has root `ez5sys.bin`; the latter has `ez5isys.bin`. Matching file contents matter more than renaming an extension or kernel. [2.0RC20 original package][V26], [3.0OB8 original package][V27], [v108a original package][V28].

The manufacturer-linked Chinese public **Legacy V/Vi** folder contained one visible file, **`2.0RC20.rar`**, in the December 30 audit. Its displayed January 18, 2021 date is cloud metadata rather than an original release date. This folder-only observation does not replace the English directory's separate Vi 3.0/updater listings, and the cloud payload was not downloaded or compared. [Observed legacy folder][V37], [listing/access receipt](../../Resources/Research/Claims/official_download_listings.json).

<a id="21319"></a>
## [21319] Required Software

A card reader, compatible microSD and the complete package matching the installed software generation are required. Later card-kernel releases such as **2.0RC20** use root `ez5sys.bin` and their supplied companion resources. That filename is not a universal requirement for the original V: the January 2007 instructions require `shell/`, while the 1.61 notice tells users already on 1.6 to extract `ez5upldr.bin` for that internal update. Preserve the complete working tree and follow the exact early package instructions. A manager is needed for a separate 3in1. YSMenu compatibility is **Unverified**. [Early package requirements][V17], [1.61 notice][V18], [later package][V26], [version-scoped guide][V3].

For the historical **1.33** installation, the one-file loader ZIP is **not** a complete resource bundle: its separate required `shell/` must be preserved. The exact resource payload was not recovered in this pass; a different shell archive is not silently substituted. [Maker requirement][V17], [actual loader-only archive][V43].

The earlier [January 2 manual][V44] names root `ez5upldr.bin` alongside the separate `/shell` folder, including the save-type list `/shell/ezsave.lst`. It is an unversioned early manual, not a 1.33-specific release/readme or a universal requirement for later `EZ5Shell/` kernels.


<a id="21320"></a>
## [21320] Initial Setup

1. Identify original V/NYE. On a used setup with an early deferred-save kernel, finish pending DS backup through that existing working kernel before changing files. Preserve any attached 3in1's pending SRAM through its existing compatible manager, then copy the complete card.
2. Use a non-SDHC microSD no larger than 2 GB; FAT16 is the conservative baseline. [Early manual and release-specific formatting requirements](#21312) must remain separate.
3. Extract the **complete matching** package. 2.0RC20 contains `ez5sys.bin` and `EZ5Shell/`; early releases instead use `shell/` or `moonshl/` resources and may require an internal transition.
4. Boot on DS/DS Lite with one known-good `.nds` test file.
5. If 2.0RC20 will not boot, inspect the old/new bootstrap distinction before any write. A missing file is not proof of a damaged cartridge.
6. Verify an in-game save and a full backup/reload cycle.

Do not apply a Vi firmware updater to this card. [Original formatting/update requirements][V18], [preserved loader distinction][V6], [actual later package][V26].

<a id="21321"></a>
## [21321] Firmware Installation

Limit the historical bootstrap transition to an identified original V/NYE with the documented outdated bootloader. Its preservation guidance requires **non-SDHC media no larger than 2 GB, FAT16, stable power and the matched `EZ5upldr.bin`**. The 1.68/1.70 alternatives are original-V transition packages; they are not V Plus or Vi updaters. Keep their kernel and updater roles distinct and preserve supplied filenames. [Scoped preservation guidance][V6], [historical version inventory][V34].

The original manufacturer 1.61 package and later two-file bundles have different layouts, so do not combine an arbitrary old update binary with a newer kernel. Once the correct bootstrap is established, replacing a compatible card kernel updates `ez5sys.bin` and its matched support folder. No internal updater was executed to validate this guide. [Official 1.61 notice][V18], [January original bundle][V32], [February original bundle][V33].

<a id="21322"></a>
## [21322] Firmware Recovery

First test a spare compatible card with a complete known matching kernel. A missing kernel can be fixed without internal flashing. If the DS does not detect/launch the cartridge, inspect clean contacts, shell fit and host compatibility. No authenticated universal unbrick procedure was recovered for all V boards. Do not apply another V-family card's updater, hot-swap a valuable cartridge or erase the only copy of a pending save. [Kernel/internal-loader distinction][V3].

<a id="21323"></a>
## [21323] Directory Structure

```text
/
  ez5sys.bin
  EZ5Shell/
    ...
  NDS/
    Example.nds
  SAVE/
    Example.sav
  GBASAVE/
    ...separate expansion saves...
  ...generated save/configuration files...
```

This illustrates a later family layout. Historical 1.6x-1.8x packages use `moonshl/`; extract the **entire matched archive** and preserve its actual folder names. The old guide's generic `SYSTEM/` layout was not the documented V-family kernel tree. [Older structure][V3], [later layout/version context][V11].

The preserved original-V guide documents DS backups in `/SAVE/` and integrated expansion saves in `/GBASAVE/`. Its general saving paragraph describes the older deferred-backup method even though the page spans versions with later direct saving. Use those documented paths as historical evidence, and check the files generated by the exact installed kernel. [Version-scoped guide][V3], [save-method transition][V5].

For the earlier save-chip setup, the [January 2 manual, page 4][V44], directly documents **`/SAVE/`** and the save-type list **`/shell/ezsave.lst`**. This adds earlier documentary support; the manual does not document `/GBASAVE/` or the later `EZ5Shell/` tree.


<a id="21324"></a>
## [21324] Installing Games

Copy uncompressed `.nds` files into ordinary folders outside kernel support directories. Clean-ROM loading is documented; older hybrid patching paths are separate optional workflows. Preserve clean originals, and do not combine an unknown prepatch with another loader patch while diagnosing compatibility. [Platform and loading modes][V4], [operation][V3].

<a id="21325"></a>
## [21325] Launching Games

On DS/DS Lite, launch the card from the console menu and select the game through the kernel browser. If a title fails, disable cheats/reset/other addons and compare a known-good unmodified dump. Distinguish failure to detect or open the cartridge from a game failing after selection. [Operation][V3], [game tests][V4].

<a id="21326"></a>
## [21326] Save Management

Early V uses a hardware save buffer with backup during the next loader boot. The January 2007 official instructions even document B to skip backup and L+A to skip writing the selected save into the chip, explicitly warning that advanced manual actions can lose or roll back a save. These are historical special controls, not a normal modern shutdown recipe. [Original workflow][V17].

Later kernels save directly to microSD; the official 1.86 cumulative changelog explicitly records that change. Finish the game's save operation before reset/power-off. An attached 3in1 still has a separate SRAM-to-host backup stage, regardless of the Slot-1 kernel's DS save behavior. [Direct-save history][V23], [3in1 distinction][V3].

<a id="21327"></a>
## [21327] Save File Formats

Ordinary DS backups use raw `.sav` payloads, with required size depending on the game and kernel. A contemporary 1.84 review describes commonly padded 512 KB saves, but the official 1.86 history explicitly supports an **8 MB save** for a specific DS title and warns first creation can take roughly 1.5 minutes. That release also specifies allocation units larger than 8192 bytes for that case. Neither the historical 512 KB convention nor this special formatting note should be imposed on every game/kernel. [Contemporary format review][V8], [official 1.86 history][V23].

Real-time-save files and GBA expansion-manager files are separate formats. Preserve originals before stripping headers, padding or changing names.

The [January 2 manual's save chapter][V44] specifies the **same program basename**, with **`.sav` replacing `.nds`**, in `/SAVE/`. This is early naming/path evidence, not a header/padding specification, a chip-capacity measurement or proof of every later kernel's naming.


<a id="21328"></a>
## [21328] Save Backup and Restoration

Finish the game save, power off after activity completes and copy every generated save file plus settings into a dated backup. For an early loader with pending save data, complete its documented backup first; for 3in1, run the manager's SRAM backup separately. To restore, retain the current file elsewhere, copy the matching game/revision save using the installed kernel's expected name/location, and test a recognizable checkpoint. No universal save path across all historical versions was verified, so use the files actually generated by that kernel. [Version-specific operation][V3].

<a id="21329"></a>
## [21329] Cheat Support

Cheat support is documented, with format/location depending on kernel generation. Preserve the database and follow the matched package's instructions. Later family `usrcheat.dat` handling must not be blindly applied to an earlier MoonShell directory layout. Disable cheats during compatibility diagnosis. [Cheat support][V4], [historical structure][V3].

<a id="21330"></a>
## [21330] Theme Support

Skinnable menus are documented, but assets depend on the kernel branch. The historical MoonShell-derived interface uses images/configuration files under its own support tree, not GBA `.skn` themes. Back up the complete working support folder before installing a skin and restore it if navigation fails. [Interface documentation][V3].

<a id="21331"></a>
## [21331] Thumbnail Support

The menu can display DS header icons and themed graphics. **Unknown:** a generally documented per-game box-art thumbnail format spanning all family kernels. The Omega thumbnail database is not a native V-family feature. Do not rename an image to match a ROM and promise automatic support. [Interface scope][V3], [Vi interface][V12].

<a id="21332"></a>
## [21332] Save State Support

**Reported for the reviewer's 1.90 beta11 setup:** GBASP scopes its operation account to `ez5_v1.90beta11` and describes `InstantSave`, with `SoftReset` required, plus an in-game save/load menu. The article warns that instant saves may not work on `ez5_v2.0RC20`; it does not establish RC20 save-state success or support for every kernel or board. Keep ordinary in-game saves and any RTS files separately; test an expendable game before relying on the feature. [Version-scoped operation review][V7], [early version scope][V3].

<a id="21333"></a>
## [21333] Soft Reset Support

Soft reset is documented as a loader/patch feature, with title and kernel limitations. Use the combination shown by the installed kernel; disable it for a clean compatibility test. DS soft reset does not imply that the same combination returns a GBA game from 3in1 to the DS browser. [Reset functionality][V3].

<a id="21334"></a>
## [21334] Sleep Mode Support

DS sleep remains game/kernel dependent; no complete revision-controlled test matrix was recovered. A lid-sleep claim from one tested title is not a universal guarantee. GBA mode does not inherit the same DS behavior. Save before long idle periods until the exact setup is known to resume reliably. [Compatibility-test scope][V4].

<a id="21335"></a>
## [21335] Rumble Support

**Unsupported as internal Slot-1 hardware.** A separately connected 3in1 provides programmable DS rumble on DS/DS Lite when software initializes it. DSi and 3DS-family systems have no Slot-2, so Vi compatibility there does not carry expansion rumble across. [Expansion documentation][V12].

<a id="21336"></a>
## [21336] Link and Multiplayer Compatibility

Multicard wireless and Download Play support vary by game, clean/addon mode and kernel. A full current matrix is **Unknown**. DS-to-GBA interaction requires a compatible separate Slot-2 cartridge and appropriate save preparation on DS/DS Lite. Save backups are essential before one-time transfers. [Historical compatibility reports][V4], [expansion functions][V12].

<a id="21337"></a>
## [21337] Emulation Support

GB/GBC, NES and other systems require separate DS homebrew emulators. Their compatibility and save paths belong to those applications. Native GBA loading uses a separate 3in1/other Slot-2 device; software emulation/interpreters are another workflow with different limits. No general claim of perfect SNES/GBA emulation is supported. [Homebrew/expansion documentation][V12].

<a id="21338"></a>
## [21338] Homebrew Compatibility

DS homebrew is supported subject to storage/DLDI and kernel compatibility. Earlier software can require DLDI patching while later kernels document automatic handling. Test the exact homebrew build and avoid assuming another Slot-1 card's driver works. Published reviews cover samples of software rather than every homebrew title. [Operation][V3], [tests][V4].

The [maker source-availability notice][V45], printed December 29, 2006, names **EZ5 Kernel V1.31 / MoonShell 1.51** source and an EZ5 FAT IO library, while excluding its hardware game-launch module. This documents a partial-source announcement only. The linked source archives were not fetched, built or inspected; no binary equivalence, later firmware compatibility or retail-release date follows.

<a id="21339"></a>
## [21339] Additional Features

MoonShell-related media/text functions and separate 3in1 integration were part of the historical software ecosystem. Their presence depends on the installed package. Optional media plugins are not required to make a DS game save. Keep plugin versions/readmes with the kernel if retaining a historical setup. [Interface and plugin structure][V3].

<a id="21340"></a>
## [21340] Known Issues

NYE card/save issues and the subsequent direct-save changes are reported in contemporary discussion. Original V cannot read SDHC. An old bootloader can also prevent later kernels from starting. These are separate causes and require separate diagnosis. [Revision/save reports][V5], [bootloader notes][V6].

<a id="21341"></a>
## [21341] Limitations

No SDHC, no ordinary DSi/3DS compatibility, and no internal GBA expansion memory. Save behavior changes with early versus later kernels. NYE is a V variant, not V Plus. [Revision discussion][V5], [platform index][V13].

<a id="21342"></a>
## [21342] Troubleshooting

First identify cartridge/hardware and kernel; back up all saves. If no kernel opens, verify card technology, filesystem, root files and complete companion folder on a spare card. If only one game fails, compare a clean file with addons disabled. For missing saves, inspect generated filenames and pending 3in1 backup before converting anything. If the console cannot detect the cartridge, compare contacts and another supported host. Internal reflashing is a later, model-specific step. [Version-specific operation][V3].

<a id="21343"></a>
## [21343] Hardware Repairs

Inspect dry contacts, shell fit and the microSD connector with power off. No universal component-replacement or hardware unbrick recipe was verified for EZ-FLASH V. Retain full PCB photographs and an original internal backup if a qualified repairer needs it. A separate 3in1 battery repair must not be applied to the Slot-1 board. [Hardware/operation context][V4].

<a id="21344"></a>
## [21344] Frequently Asked Questions

**Does NYE support SDHC?** No.

**Was V first announced in 2007?** The preserved announcement is dated 2006-12-11.

**Must all versions return to the menu to save?** The early save method changed; later direct-to-card saving must be distinguished. [Announcement][V1], [save transition][V5], [storage notes][V6].

<a id="21345"></a>
## [21345] Related Guides

[Visual reference photographs](../../Resources/Images/GB_DS.md#1593).

[V-family identification directory](2007_2010_EZ-Flash_V_Vi.md), [3in1 expansion](2007_EZ-Flash_3in1.md), [setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [homebrew](../../Docs/Homebrew.md), [troubleshooting](../../Troubleshooting/README.md).

<a id="21346"></a>
## [21346] Sources

- [Actual RC16 archive][V48]: static version identity and scoped soft-reset notes
- [Actual original-host RC17 archive][V47]: verified static manifest, root filename/version and cumulative notes
- [Original manufacturer-hosted August 20, 2010 RC17/F101 kernel-branch announcement][V46]: forum-staff attribution and actual September 6 capture; earlier notice-only review; package evidence recorded separately
- [Original V1.31 partial-source/FAT IO availability notice][V45]; announcement metadata only, without source-code acquisition or implementation analysis.
- [Original V manual documentation archive][V44], printed last-updated January 2, 2007: the [maker page][V17] credits Simon (GBADEV.org), while the PDF closes EZ Team and has blank Author metadata. This is a separate document, not a kernel release or independently established personal photo-ownership grant.
- [Actual original-V 1.33 loader-only archive][V43] and its [separate shell-resource requirement][V17]
- [Actual 1.90OB11 package, manifest and shipped English help][V42]
- [Official V launch, December 11, 2006][V16], [original kernel/save workflow][V17] and [1.61 update instructions][V18]
- [Official New Year Edition announcement, December 21, 2007][V19]
- [Official V Plus product/release description][V20], [Express/Standard/Bundle packages][V21] and [hardware/features article][V22]
- [Official 1.86 direct-save/version history][V23], [1.90OB11/Vi and 1.86H exclusion][V24], [v101/3.0OB1 listing][V31]
- [Original January/February bootstrap bundles][V32], [V33], [historical version inventory][V34] and [June 2026 directory][V36]
- [Official recovered final-branch directory][V25] and original packages [2.0RC20][V26], [3.0OB8][V27], [v108a][V28]
- [Official Vi announcement][V29], [contemporary transition support][V30], [2010 component text report][V11]
- [Preserved version-scoped V guide][V3], [Vi guide][V12], [community archive/bootloader warning][V6], [GBASP V operation review][V7] and [historical index][V13]
- [xavmax's original January 2007 V review][V39] and its unchanged [logic-side][V40] / [socket-side][V41] PCB photographs; [logic-side context/credit](../../Resources/Images/Source_Index.md#image-dsgb-img-079) and [socket-side context/credit](../../Resources/Images/Source_Index.md#image-dsgb-img-080). Image-specific reuse permission is unknown, so these remain original-source links.

- [Actual RC18 archive][V49]: static literal versions, complete manifests and narrowly attributed ordinary documentation
- [Actual RC6 archive][V50] and [actual beta10 archive][V51]: static literal versions, complete manifests and older-scoped English help
Archived primary pages and package manifests supersede unsupported generic filename/update assumptions. A package member timestamp is not automatically its first release date. The preserved V guide explicitly covers 1.60-1.90OB11, so later save paths remain version-scoped. No cartridge was tested for this guide. See the [claim ledger](../../Resources/Research/Claims/ds_gb.json) and [research log](../../Resources/Research/DS_GB_Research_Log.md). Credits: EZ-FLASH, Simon (manual credited by the maker), Moonlight, Opium, FAST6191, ccosmos, xavmax, GBASP and the cited original reviewers/wiki contributors.

- [Inspected original 1.86 archive][V52]: exact ZIP member names, static help title and ordinary settings/menu scope

<a id="21347"></a>
## [21347] Last Verified Date

2026-12-30 for the original V1.31 source-availability announcement, the January 2 manual documentation archive, original-V 1.33 and family 1.90OB11 packages, original bootstrap-package fingerprints, the later directory and the original V review's two PCB photographs; earlier source checks retain December 29 dates. No cartridge testing. Original announcements, historical official directory pages and the 2.0RC20/3.0OB8/v108a manifests/readmes were recovered directly. Remaining gaps: a complete PCB/component register, every early updater/downgrade prerequisite, precisely verified save paths across every release, and standardized power/game/link/sleep tests.

January 1, 2027 source follow-up: the historical RC17/OB2 support announcement was read and its capture verified. At that notice-only stage, the archive links were documented without acquiring their payloads. The later package follow-up records those inspections separately; earlier package and hardware checks retain their own dates.

Later January 1, 2027 follow-up statically inspected the RC17 archive and selected text/version metadata. Prior notice-only observations remain dated history; no historical software or cartridge was executed.

Later January 1, 2027 static follow-up checked the original RC16 archive, selected original text and literal versions; no runtime or hardware qualification.

Further January 1, 2027 static inspection checked the original RC18 archive, selected ordinary text and literal versions; no runtime or hardware qualification.

January 2, 2027 static inspection checked the original RC6/beta10 archives, selected ordinary English documentation and literal versions; no runtime or hardware qualification.

January 2, 2027 static inspection checked the original 1.86 container and selected metadata/settings labels; no runtime or hardware qualification.

[V1]: https://gbatemp.net/threads/new-ds-flash-kit-ez-flash-v.40536/ "Original 2006 EZ V announcement quoting the team"
[V2]: https://gbatemp.net/threads/ez-flash-v-new-year-edition.69827/ "EZ V New Year Edition contemporary announcement"
[V3]: https://wiki.bibanon.org/EZ_Flash/V "Archived EZ V 1.60-1.90 operation documentation"
[V4]: https://wiki.gbatemp.net/wiki/EZ-Flash_V "GBAtemp EZ V platform reference"
[V5]: https://gbatemp.net/threads/please-tell-me-about-the-ez-flash-v-in-its-current-state.81093/ "Contemporary discussion of New Year board and direct-SD saving"
[V6]: https://archive.flashcarts.net/EZ-Flash/ "Historical kernel index and original V bootloader warning"
[V7]: https://gbasp.ru/ezflashv-en.html "Illustrated EZ V operation review"
[V8]: https://gbatemp.net/threads/ez-flash-v-plus.95238/ "Contemporary V Plus independent hardware review"
[V9]: https://dsdatabase.org/ezvplus.html "Contemporary V Plus review"
[V10]: https://gbatemp.net/threads/my-ez-flash-vi-card-review.175237/ "August 2009 Vi review and version context"
[V11]: https://gbatemp.net/threads/ez-flash-vi-review.243172/ "July 2010 Vi review with hardware/firmware display"
[V12]: https://wiki.bibanon.org/EZ_Flash/VI "Archived Vi-specific operation documentation"
[V13]: https://wiki.gbatemp.net/wiki/Ultimate_Flashcart_Download_Index "Historical kernel compatibility index"
[V14]: https://gbatemp.net/threads/3-in-1-ez-flash-vi-lite.140489/ "Contemporary 3in1 and Vi use by March 2009"
[V15]: https://gbatemp.net/threads/help-with-ez-flash-vi-and-cheat-files.238625/ "Vi cheat database placement discussion"

[V16]: http://web.archive.org/web/20070111133956/http://www.ezflash.cn:80/en/article.asp?id=42 "Official original V announcement"
[V17]: http://web.archive.org/web/20070111133615/http://www.ezflash.cn:80/en/article.asp?id=43 "Official original V kernel and save instructions"
[V18]: http://web.archive.org/web/20071023171102/http://www.ezflash.cn:80/en/article.asp?id=46 "Official 1.61 loader upgrade instructions"
[V19]: http://web.archive.org/web/20071223194741/http://www.ezflash.cn:80/en/article.asp?id=47 "Official New Year Edition announcement"
[V20]: http://web.archive.org/web/20080828040711/http://www.ezflash.cn:80/products.htm "Official V Plus and original V product descriptions"
[V21]: http://web.archive.org/web/20080828041642/http://www.ezflash.cn:80/news.htm "Official V Plus Express packaging announcement"
[V22]: http://web.archive.org/web/20080903105805/http://www.ezflash.cn:80/news1.htm "Official V Plus hardware/features announcement"
[V23]: http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm "Official 1.86 and historical direct-save changelog"
[V24]: http://web.archive.org/web/20091001050641/http://www.ezflash.cn:80/software.htm "Official Vi compatible 1.90OB11 and incompatible 1.86H listing"
[V25]: http://web.archive.org/web/20161106144955/http://www.ezflash.cn:80/download/ "Recovered official final-branch and update listing"
[V26]: http://web.archive.org/web/20110605040235/http://www.ezflash.cn/zip/2.0RC20.rar "Actual official 2.0RC20 package, ZIP despite filename"
[V27]: http://web.archive.org/web/20180213234647/http://www.ezflash.cn/zip/3.0OB8.rar "Actual official 3.0OB8 package"
[V28]: http://web.archive.org/web/20120708032815/http://www.ezflash.cn/zip/V108a.rar "Actual official v108a update and changelog"
[V29]: http://web.archive.org/web/20090330122739/http://www.ezflash.cn:80/news.htm "Official Vi launch article and package variants"
[V30]: https://gueux-forum.net/topic/258357-ezflash5i-firmware-106/page/6/ "Contemporary Vi firmware/kernel transition support"
[V31]: http://web.archive.org/web/20100722094305/http://www.ezflash.cn:80/software.htm "Official Vi 705/805 v101 and 3.0OB1 listing"

[V32]: http://web.archive.org/web/20210227074248/http://www.ezflash.cn/zip/ez5kernel080117.zip "Actual January 17-named original V package"
[V33]: http://web.archive.org/web/20150114140124/http://www.ezflash.cn/zip/ez5kernel080202.zip "Actual February 2-named original V package"
[V34]: https://archive.flashcarts.net/EZ-Flash/old "Preservation inventory labels 1.68 and 1.70; direct mirrors timed out"
[V36]: http://web.archive.org/web/20260602225210/https://www.ezflash.cn/download/ "June 2, 2026 manufacturer directory"

[V37]: https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=42098148&fk=55bdea "Manufacturer-linked Chinese public legacy V/Vi folder, observed December 30"

[V38]: https://gbatemp.net/threads/ez-flash-v-review.42399/ "Opium original written runtime test; historical review with September 2007 reevaluation"

[V39]: https://www.metagames-eu.com/forums/linkers-3ds-ds-i-gba/petit-test-du-flash-ez5-80760.html "xavmax original V review; first post displays January 17, 2007 at 13h10"
[V40]: https://www.casimages.com/img/070115075411286348.jpg "Original V logic-side PCB photograph linked by the review"
[V41]: https://www.casimages.com/img/070115075605286354.jpg "Original V socket-side PCB photograph linked by the review"

[V42]: http://web.archive.org/web/20110731093715id_/http://www.ezflash.cn/zip/ez5190ob11.zip "Actual original-host 1.90OB11 ZIP, historical moonshl layout and shipped English help"

[V43]: http://web.archive.org/web/20070115195005id_/http://www.ezflash.cn:80/zip/ez5kernel070111.zip "Actual original V 1.33-linked one-member loader archive; separate shell resources required"

[V44]: http://web.archive.org/web/20070117005431id_/http://www.ezflash.cn:80/zip/EZ5Manual2.rar "Maker-linked original V manual; printed January 2, 2007 update, credited to Simon by the maker"

[V45]: http://web.archive.org/web/20070111133651id_/http://www.ezflash.cn:80/en/article.asp?id=44 "Original maker V1.31 partial-source/FAT IO announcement; linked implementation archives not inspected"

[V46]: http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&extra=page%3D1 "Original manufacturer-hosted support post by 听风 (supermoderator), August 20, 2010 at 09:16; actual September 6 capture; RC17 versus Vi firmware[101] OB2 branches"

[V47]: http://web.archive.org/web/20150114041334id_/http://www.ezflash.cn/zip/2.0RC17.rar "Actual original-host RC17 RAR4; static manifest, root kernel and cumulative notes inspected"

[V48]: http://web.archive.org/web/20120205223717id_/http://www.ezflash.cn/zip/RC16.rar "Actual original-host RC16 RAR4, static member/version inspection and scoped soft-reset notes"

[V49]: http://web.archive.org/web/20150114041041id_/http://www.ezflash.cn/zip/2.0RC18.rar "Actual original-host RC18 RAR4; static kernel literal and ordinary manifest scope"

[V50]: http://web.archive.org/web/20150114131334id_/http://www.ezflash.cn/zip/2.0RC6_9-18.rar "Actual original-host RC6 RAR4; static kernel literal and full manifest"
[V51]: http://web.archive.org/web/20210227044929id_/http://www.ezflash.cn/zip/190ob10.zip "Actual original-host beta10 ZIP; static kernel literal and older-scoped English help"

[V52]: http://web.archive.org/web/20150124180051id_/http://www.ezflash.cn/zip/ez5kernel080806.zip "Actual original V/V Plus 1.86 ZIP; static version, complete manifest and ordinary settings/menu scope"
