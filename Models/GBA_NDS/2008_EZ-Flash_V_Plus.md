<a id="21400"></a>
# [21400] EZ-FLASH V Plus

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|         __     __      ____    _      _   _   ____           |
|         \ \   / /     |  _ \  | |    | | | | / ___|          |
|          \ \ / /      | |_) | | |    | | | | \___ \          |
|           \ V /       |  __/  | |__  | |_| |  ___) |         |
|            \_\        |_|     |____|  \___/  |____/          |
|                                                              |
|                       EZ-FLASH V PLUS                        |
|                   MODEL REFERENCE [21400]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable models: EZ-FLASH V Plus; revisions are distinguished below.

[Return to Index](../../README.md) | [Model Directory](../README.md) | [Previous Section](2006_EZ-Flash_V.md) | [Next Section](2009_EZ-Flash_Vi.md)

Evidence terms are used literally: **Officially Documented** identifies manufacturer material; **Independently Verified** identifies documented independent testing with its scope stated; **Community Reported** is a report with limited confirmation; **Unverified** needs stronger evidence; **Unknown** means the reviewed sources did not settle the point; **Not Applicable** explains a category that does not apply. No hardware testing was performed for this guide.

Page contents:

- [21401] [Overview](#21401)
- [21402] [Product History](#21402)
- [21403] [Release Date](#21403)
- [21404] [Hardware Revisions](#21404)
- [21405] [Cartridge Identification](#21405)
- [21406] [PCB Identification](#21406)
- [21407] [Supported Consoles](#21407)
- [21408] [Supported Game Systems](#21408)
- [21409] [Technical Specifications](#21409)
- [21410] [Hardware Components](#21410)
- [21411] [Memory Specifications](#21411)
- [21412] [Storage Compatibility](#21412)
- [21413] [Battery Information](#21413)
- [21414] [Power Consumption](#21414)
- [21415] [Real-Time Clock](#21415)
- [21416] [Firmware History](#21416)
- [21417] [Kernel History](#21417)
- [21418] [Official Downloads](#21418)
- [21419] [Required Software](#21419)
- [21420] [Initial Setup](#21420)
- [21421] [Firmware Installation](#21421)
- [21422] [Firmware Recovery](#21422)
- [21423] [Directory Structure](#21423)
- [21424] [Installing Games](#21424)
- [21425] [Launching Games](#21425)
- [21426] [Save Management](#21426)
- [21427] [Save File Formats](#21427)
- [21428] [Save Backup and Restoration](#21428)
- [21429] [Cheat Support](#21429)
- [21430] [Theme Support](#21430)
- [21431] [Thumbnail Support](#21431)
- [21432] [Save State Support](#21432)
- [21433] [Soft Reset Support](#21433)
- [21434] [Sleep Mode Support](#21434)
- [21435] [Rumble Support](#21435)
- [21436] [Link and Multiplayer Compatibility](#21436)
- [21437] [Emulation Support](#21437)
- [21438] [Homebrew Compatibility](#21438)
- [21439] [Additional Features](#21439)
- [21440] [Known Issues](#21440)
- [21441] [Limitations](#21441)
- [21442] [Troubleshooting](#21442)
- [21443] [Hardware Repairs](#21443)
- [21444] [Frequently Asked Questions](#21444)
- [21445] [Related Guides](#21445)
- [21446] [Sources](#21446)
- [21447] [Last Verified Date](#21447)

<a id="21401"></a>
## [21401] Overview

EZ-FLASH V Plus is a Nintendo DS Slot-1 flash cartridge. It loads DS-mode software from microSD. GBA memory, rumble and expansion RAM come from a separate compatible Slot-2 device, usually the 3in1, rather than the Slot-1 card itself. [Platform reference][V8], [operation][V3].

<a id="21402"></a>
## [21402] Product History

V Plus extends V with SDHC support. The manufacturer says it reached market in **early June 2008** and identifies an ACTEL `A3P250` programmable device in its launch article. August's Express edition changed the package contents, alongside Standard and Bundle offerings. These sales packages are not established separate electronic models. [Official product history][V20], [launch hardware article][V22], [August package announcement][V21].

<a id="21403"></a>
## [21403] Release Date

**Officially documented:** early June 2008 market availability. The recovered source does not give a precise day. The Express package is documented in August 2008. Community review publication dates are later observation bounds, not proof of the first retail day. [Official availability][V20], [Express announcement][V21].

<a id="21404"></a>
## [21404] Hardware Revisions

The manufacturer lists three sales packages: **Bundle** includes V Plus, accessories and 3in1; **Standard** includes V Plus and accessories; **Express** includes the Slot-1 card only. Accessories include the case/stylus/thumb pen and USB microSDHC reader in the cited description. Do not count these as three confirmed PCB revisions. The defining product difference from original V/NYE is SDHC support. [Official packages][V21], [product comparison][V20].

<a id="21405"></a>
## [21405] Cartridge Identification

Identify the actual printed product name and Slot-1 connector. Record the menu hardware/firmware/kernel fields if available. A bundle with a GBA-shaped expansion contains two devices with separate requirements. Shell color, a DS menu game icon, and seller shorthand such as EZ5 are insufficient to select an updater. [Illustrated operation][V8], [family documentation][V3].

<a id="21406"></a>
## [21406] PCB Identification

Compare a complete board photograph with a matching original review, recording full printed board and component codes. The reviewed sources do not establish a complete chip-marking-to-revision database. Do not identify V Plus solely by a shell copied from another V-family cartridge. [Hardware review][V8].

<a id="21407"></a>
## [21407] Supported Consoles

Nintendo DS and DS Lite. **Unsupported on an ordinary DSi/3DS setup:** original V and V Plus were not the DSi-compatible Vi product. GBA, GBA SP and Game Boy micro do not have DS Slot-1. [Historical compatibility index][V13].

<a id="21408"></a>
## [21408] Supported Game Systems

Native DS `.nds` programs in DS mode. GBA execution requires a separate Slot-2 memory cartridge on DS/DS Lite, or a separately compatible software interpreter with its own limits. `.3ds` images and DSi-exclusive operation are not supported native formats. GB/GBC/NES are emulator tasks. [Platform scope][V4], [expansion operation][V12].

<a id="21409"></a>
## [21409] Technical Specifications

| Item | Status |
| --- | --- |
| Host interface | Nintendo DS Slot-1 |
| Main game storage | Removable microSD |
| Native game format | `.nds` |
| GBA expansion memory | Separate Slot-2 cartridge required |
| Logic/boot-memory capacities | Unknown across all production boards |

Do not copy 3in1's NOR/PSRAM figures into this card's specifications. [Product operation][V3].

<a id="21410"></a>
## [21410] Hardware Components

The official launch article identifies ACTEL **`A3P250`** logic. Although the launch article calls the family ProASIC2, Microchip's **ProASIC 3** datasheet explicitly lists **A3P250** in that family. This clarifies the advertised part name, not the complete fitted-board inventory. [Primary component datasheet][V43]. Full board-memory identification across all batches remains unresolved. A bundled 3in1 has its own NOR, PSRAM, SRAM and cell; those capacities do not belong to the Slot-1 V Plus. [Primary part marking claim][V22], [contemporary board review][V8].

<a id="21411"></a>
## [21411] Memory Specifications

**Not Applicable:** user GBA PSRAM/NOR capacity for the Slot-1 card. **Unknown:** complete internal logic/boot-memory sizes across revisions. DS game saves and game storage must be distinguished from boot memory, and from separate 3in1 save SRAM. [Platform reference][V4], [expansion operation][V12].

<a id="21412"></a>
## [21412] Storage Compatibility

V Plus supports microSDHC, unlike original V/NYE. Use a known-good FAT32 card within the ordinary historical SDHC range up to 32 GB for a conservative setup. The launch article's extravagant future-capacity claim is advertising, not a test of actual 256 GB cards or exFAT compatibility. For the specific large-save title in the 1.86 changelog, the manufacturer required allocation units larger than 8192 bytes; that does not define every later kernel's formatter settings. [Launch/storage claim][V22], [specific historical save condition][V23].

<a id="21413"></a>
## [21413] Battery Information

**Not Applicable to routine Slot-1 save maintenance:** no user coin cell is required for the ordinary DS save-file workflow documented here. The DS console supplies its own system clock. A separate 3in1 battery retains that expansion's pending GBA save and must be managed separately. [DS save-method discussion][V8], [expansion save behavior][V12].

<a id="21414"></a>
## [21414] Power Consumption

**Unknown:** a revision-controlled measured power table. Loader speed and subjective console runtime are not current measurements. Compare a failing setup using the same console, card, game and addon settings before suspecting a board fault. No minimum-power ranking is established by the reviewed sources.

<a id="21415"></a>
## [21415] Real-Time Clock

**Not Applicable as an added cartridge RTC.** DS programs use console time facilities. A separate 3in1 does not add native RTC for GBA games. A battery on another cartridge in the bundle does not establish RTC inside the Slot-1 card. [Expansion hardware reference](https://wiki.gbatemp.net/wiki/EZ-Flash_3_in_1).

<a id="21416"></a>
## [21416] Firmware History

V Plus shares card-kernel releases with V but must not receive the original-V/NYE `ez5upldr.bin` bootstrap procedure. The official 1.86 listing explicitly includes V Plus; later 2.0RC20 is listed for V/V Plus/old Vi. No complete manufacturer revision-to-internal-updater history for V Plus was recovered. [1.86 listing][V23], [later branch listing][V25].

<a id="21417"></a>
## [21417] Kernel History

The official 2008 page lists V/V Plus 1.86 and a cumulative history of SDHC support, direct saving and updated `moonshl` resources. The 2009 page lists 1.90OB11, while the recovered 2016 and June 2026 pages assign **2.0RC20** to V/V Plus/old Vi. The actual 2.0RC20 payload contains `ez5sys.bin`, `EZ5Shell/` and a changelog, with member timestamps January 26, 2011. The June 2026 manufacturer directory still lists that branch; this does not prove no unlisted build ever existed. [1.86][V23], [1.90OB11][V24], [2016 branch listing][V25], [June 2026 listing][V32], [actual archive][V26].

The actual [1.90OB11 archive][V34] has **226 members**, with root **`ez5sys.bin` plus `moonshl/`**, rather than `EZ5Shell/`. It contains no `ez5upldr.bin` or bundled readme/changelog. The kernel ZIP timestamp is **April 1, 2009, 14:08:30**, timezone unspecified; neither that timestamp nor the July 31, 2011 archive capture establishes first publication. No installed-source firmware minimum or recovery path is supplied.

Its `moonshl/Lang/English.ini` help labels **R+X** as GBA saver backup, **R+Y** as saver loading and **R+A** as running the 3in1 card. These are version-specific shipped labels, not a hardware test, memory-bank map or universal later-kernel controls. [Package and ordinary help text][V34].


A manufacturer-hosted support post by **听风** (displayed supermoderator), dated **August 20, 2010**, assigns **V/V Plus/old-firmware Vi** to **2.0RC17**, and **Vi firmware[101]** to **3.0OB2**. The actual September 6 capture retains those branch labels and publisher links; at the earlier notice-only review, those two payloads had not yet been inspected. This is historical installed-firmware context, without a new Vi hardware class or a safe transition/recovery guarantee. [Original support announcement][V35].

**Later January 1, 2027 package follow-up:** the actual RC17 RAR4 contains **52 entries: 45 files and 7 directories**, with root `ez5sys.bin` (481,856 bytes), `RC17logs.txt` and `EZ5Shell/`. The kernel contains the literal `2.0 RC17`. The log includes RC17/RC16/RC15 sections and has an August 23, 2010 member date, later than the August 20 notice; neither member nor January 2015 capture dates authenticate first publication. No `.nds` updater file or separate prerequisite README is listed. [Inspected RC17 archive][V36].

A later January 1, 2027 static follow-up recovered the original-host **RC16.rar**: **51 entries (44 files/seven directories)**, root `ez5sys.bin` (479,296 bytes), `RC16logs.txt` and `EZ5Shell/`. The kernel contains **2.0 RC16**. The cumulative notes report fixes for **some soft-reset issues** and retain RC15 history; this is not a universal reset result. April 30, 2010 member dates and the February 2012 capture do not establish first publication or a safe update path. [Inspected RC16 archive][V37].

The inspected **2.0RC18.rar** contains **51 entries (44 files/seven directories)**, root `ez5sys.bin` (487,488 bytes) and `EZ5Shell/`. The kernel contains **2.0 RC18**; the manifest lists no changelog or separate prerequisite README. Its November 4, 2010 kernel member date and January 2015 capture do not establish first publication or a safe update path. [Inspected RC18 archive][V38].

The inspected **2.0RC6_9-18.rar** contains **34 entries (28 files/six directories)**, root `ez5sys.bin` (460,864 bytes) and `EZ5Shell/`. Its kernel contains **2.0 RC6**; no changelog is listed. September 18, 2009 kernel member metadata and the January 2015 capture do not establish first publication or a safe update path. [Inspected RC6 archive][V39].

The inspected **190ob10.zip** contains **226 entries (214 files/12 directories)**, root `ez5sys.bin` (776,256 bytes) and `moonshl/`, rather than the later `EZ5Shell/` tree. Its kernel contains literal **1.90 beta 10**. The bundled English help identifies its own older **EZ5 Plus/kernel 1.72** adaptation and describes `SAVE` and `GBASAVE` backup locations; this is carried-forward documentation, not a beta10 or Vi-specific runtime test. March 18, 2009 kernel metadata and the February 2021 capture are not first-release proof. Neither archive lists a `.nds` updater or dedicated prerequisite README. Accepted source-version and transition safety remain unestablished. [Inspected beta10 archive][V40].

The inspected **ez5kernel080806.zip**, linked as **1.86 for V/V Plus** by the original 2008 maker directory, contains **218 entries (207 files/11 directories)**, root `moonshl/` and `ez5sys.bin` (776,256 bytes). Its kernel contains the static title `Help EZ5 1.86`. The shipped English menu labels R+X as GBA-saver backup and R+Y as loading; `moonshl.ini` identifies `moonshl.sav` as MoonShell settings, not an NDS game-save path. August 6, 2008 kernel metadata and the January 2015 capture do not establish first publication, Vi applicability or a safe update path. [Inspected original 1.86 archive][V41].

<a id="21418"></a>
## [21418] Official Downloads

The current [manufacturer directory](https://www.ezflash.cn/download/) remains the starting point. Its recovered November 2016 snapshot assigns **2.0RC20** to V/V Plus/old Vi and **3.0OB8** to Vi 705/805, with v108a and Unbricker 2.0 listed separately. Do not follow a link merely because of its nearby label: that page incorrectly links its IV 1.77 label to the DS 2.0RC20 archive. [Official recovered listing][V25].

Actual manufacturer-host archive captures of 2.0RC20, 3.0OB8 and v108a were retrieved and their manifests/readmes inspected without running them. The 2.0RC20 URL ends `.rar` but the payload is ZIP. The former has root `ez5sys.bin`; the latter has `ez5isys.bin`. Matching file contents matter more than renaming an extension or kernel. [2.0RC20 original package][V26], [3.0OB8 original package][V27], [v108a original package][V28].

The manufacturer-linked Chinese public **Legacy V/Vi** folder contained one visible file, **`2.0RC20.rar`**, in the December 30 audit. Its displayed January 18, 2021 date is cloud metadata rather than an original release date. This folder-only observation does not replace the English directory's separate Vi 3.0/updater listings, and the cloud payload was not downloaded or compared. [Observed legacy folder][V33], [listing/access receipt](../../Resources/Research/Claims/official_download_listings.json).

<a id="21419"></a>
## [21419] Required Software

A card reader, compatible microSD and the complete matching EZ V-family kernel package are required. The mandatory kernel file is `ez5sys.bin`; preserve the companion folder supplied by that release. A manager is needed for a separate 3in1. YSMenu compatibility is **Unverified** and must not be assumed from the old guide. [Kernel structure][V3].

<a id="21420"></a>
## [21420] Initial Setup

1. Identify V Plus and back up the whole existing card and pending 3in1 data.
2. Prepare a known-good FAT32 microSDHC, initially no larger than 32 GB.
3. Extract the complete documented compatible kernel. The recovered 2.0RC20 package uses root `ez5sys.bin` and `EZ5Shell/`; older 1.x packages use their supplied `moonshl/` resources.
4. Keep the matched folder and binary together; do not mix generations.
5. Add one known-good `.nds`, boot on DS/DS Lite and test an ordinary save/reload.

No original-V bootstrap update or Vi `.nds` updater is part of this setup. [Official branch assignment][V25], [package manifest][V26], [older package requirement][V23].

<a id="21421"></a>
## [21421] Firmware Installation

**Not Applicable to the original-V bootloader instructions:** they explicitly exclude V Plus. Replace only a verified compatible card kernel unless a separate authenticated V Plus-specific updater/readme establishes otherwise. Save backups come before card-file changes. [Explicit historical warning][V3].

<a id="21422"></a>
## [21422] Firmware Recovery

First test a spare compatible card with a complete known matching kernel. A missing kernel can be fixed without internal flashing. If the DS does not detect/launch the cartridge, inspect clean contacts, shell fit and host compatibility. No authenticated universal unbrick procedure was recovered for all V Plus boards. Do not apply another V-family card's updater, hot-swap a valuable cartridge or erase the only copy of a pending save. [Kernel/internal-loader distinction][V3].

<a id="21423"></a>
## [21423] Directory Structure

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

The preserved family guide documents `/SAVE/` for DS files and `/GBASAVE/` for integrated 3in1 backups. Treat those as documented historical paths, while checking the actual files generated by your specific kernel before importing a save. A third-party GBA ExpLoader setup uses its own directories instead. [Historical paths][V3].

<a id="21424"></a>
## [21424] Installing Games

Copy uncompressed `.nds` files into ordinary folders outside kernel support directories. Clean-ROM loading is documented; older hybrid patching paths are separate optional workflows. Preserve clean originals, and do not combine an unknown prepatch with another loader patch while diagnosing compatibility. [Platform and loading modes][V4], [operation][V3].

<a id="21425"></a>
## [21425] Launching Games

On DS/DS Lite, launch the card from the console menu and select the game through the kernel browser. If a title fails, disable cheats/reset/other addons and compare a known-good unmodified dump. Distinguish failure to detect or open the cartridge from a game failing after selection. [Operation][V3], [game tests][V8].

<a id="21426"></a>
## [21426] Save Management

With the documented later kernels, DS saves are written to the microSD file during gameplay; finish the game's save operation before reset/power-off. This is separate from 3in1 SRAM backup on return to the manager. Do not assume that a 3in1 save has reached SD because a DS save has. [Contemporary direct-saving description][V8], [expansion backup behavior][V12].

<a id="21427"></a>
## [21427] Save File Formats

Ordinary DS backups use raw `.sav` payloads, with required size depending on the game and kernel. A contemporary 1.84 review describes commonly padded 512 KB saves, but the official 1.86 history explicitly supports an **8 MB save** for a specific DS title and warns first creation can take roughly 1.5 minutes. That release also specifies allocation units larger than 8192 bytes for that case. Neither the historical 512 KB convention nor this special formatting note should be imposed on every game/kernel. [Contemporary format review][V8], [official 1.86 history][V23].

Real-time-save files and GBA expansion-manager files are separate formats. Preserve originals before stripping headers, padding or changing names.

<a id="21428"></a>
## [21428] Save Backup and Restoration

Finish the game save, power off after activity completes and copy every generated save file plus settings into a dated backup. For an early loader with pending save data, complete its documented backup first; for 3in1, run the manager's SRAM backup separately. To restore, retain the current file elsewhere, copy the matching game/revision save using the installed kernel's expected name/location, and test a recognizable checkpoint. No universal save path across all historical versions was verified, so use the files actually generated by that kernel. [Version-specific operation][V3].

The manufacturer-hosted Chinese FAQ describes itself as a wiki adaptation for **EZ5 Plus/kernel 1.72**. Its restore subsection prints **R+X**, while its final hotkey list prints **R+Y** for loading. This internal historical-document conflict does not change the separately inspected 1.86/1.90 shipped-help evidence or establish a universal restore control. [Historical FAQ][V42].

The maker-hosted English adaptation for **EZ5 Plus/kernel 1.72** consistently labels **R+X for backup** and **R+Y for restoration** in both its detailed instructions and hotkey list. This clarifies the documentary contrast, without resolving the Chinese inconsistency or proving runtime behavior. [English FAQ][V44].

<a id="21429"></a>
## [21429] Cheat Support

Cheat support is documented, with format/location depending on kernel generation. Preserve the database and follow the matched package's instructions. Later family `usrcheat.dat` handling must not be blindly applied to an earlier MoonShell directory layout. Disable cheats during compatibility diagnosis. [Cheat support][V8], [historical structure][V3].

<a id="21430"></a>
## [21430] Theme Support

Skinnable menus are documented, but assets depend on the kernel branch. The historical MoonShell-derived interface uses images/configuration files under its own support tree, not GBA `.skn` themes. Back up the complete working support folder before installing a skin and restore it if navigation fails. [Interface documentation][V3].

<a id="21431"></a>
## [21431] Thumbnail Support

The menu can display DS header icons and themed graphics. **Unknown:** a generally documented per-game box-art thumbnail format spanning all family kernels. The Omega thumbnail database is not a native V-family feature. Do not rename an image to match a ROM and promise automatic support. [Interface scope][V3], [Vi interface][V12].

<a id="21432"></a>
## [21432] Save State Support

**Unverified across all V Plus kernel branches.** The contemporary mid-2008 review says the tested release lacked real-time save; later family kernels added features on some hardware. Do not copy Vi RTS support onto every V Plus without a specific matching release/readme. [Tested feature set][V8].

<a id="21433"></a>
## [21433] Soft Reset Support

Soft reset is documented as a loader/patch feature, with title and kernel limitations. Use the combination shown by the installed kernel; disable it for a clean compatibility test. DS soft reset does not imply that the same combination returns a GBA game from 3in1 to the DS browser. [Reset functionality][V3].

<a id="21434"></a>
## [21434] Sleep Mode Support

DS sleep remains game/kernel dependent; no complete revision-controlled test matrix was recovered. A lid-sleep claim from one tested title is not a universal guarantee. GBA mode does not inherit the same DS behavior. Save before long idle periods until the exact setup is known to resume reliably. [Compatibility-test scope][V8].

<a id="21435"></a>
## [21435] Rumble Support

**Unsupported as internal Slot-1 hardware.** A separately connected 3in1 provides programmable DS rumble on DS/DS Lite when software initializes it. DSi and 3DS-family systems have no Slot-2, so Vi compatibility there does not carry expansion rumble across. [Expansion documentation][V12].

<a id="21436"></a>
## [21436] Link and Multiplayer Compatibility

Multicard wireless and Download Play support vary by game, clean/addon mode and kernel. A full current matrix is **Unknown**. DS-to-GBA interaction requires a compatible separate Slot-2 cartridge and appropriate save preparation on DS/DS Lite. Save backups are essential before one-time transfers. [Historical compatibility reports][V8], [expansion functions][V12].

<a id="21437"></a>
## [21437] Emulation Support

GB/GBC, NES and other systems require separate DS homebrew emulators. Their compatibility and save paths belong to those applications. Native GBA loading uses a separate 3in1/other Slot-2 device; software emulation/interpreters are another workflow with different limits. No general claim of perfect SNES/GBA emulation is supported. [Homebrew/expansion documentation][V12].

<a id="21438"></a>
## [21438] Homebrew Compatibility

DS homebrew is supported subject to storage/DLDI and kernel compatibility. Earlier software can require DLDI patching while later kernels document automatic handling. Test the exact homebrew build and avoid assuming another Slot-1 card's driver works. Published reviews cover samples of software rather than every homebrew title. [Operation][V3], [tests][V8].

<a id="21439"></a>
## [21439] Additional Features

MoonShell-related media/text functions and separate 3in1 integration were part of the historical software ecosystem. Their presence depends on the installed package. Optional media plugins are not required to make a DS game save. Keep plugin versions/readmes with the kernel if retaining a historical setup. [Interface and plugin structure][V3].

<a id="21440"></a>
## [21440] Known Issues

A non-SDHC kernel/card prescription copied from original V can prevent use of V Plus's SDHC capability. Conversely, a V Plus package does not upgrade an original V reader. Game/reset compatibility remains kernel-specific, and a complete verified defect list is **Unknown**. [Hardware difference][V8], [second review][V9].

<a id="21441"></a>
## [21441] Limitations

No DSi-era boot compatibility, no native GBA memory/rumble, and no exFAT guarantee. V Plus supports SDHC, but that does not establish all larger SDXC cards. Unknown hardware specifications must remain unknown. [Hardware review][V8], [platform index][V13].

<a id="21442"></a>
## [21442] Troubleshooting

First identify cartridge/hardware and kernel; back up all saves. If no kernel opens, verify card technology, filesystem, root files and complete companion folder on a spare card. If only one game fails, compare a clean file with addons disabled. For missing saves, inspect generated filenames and pending 3in1 backup before converting anything. If the console cannot detect the cartridge, compare contacts and another supported host. Internal reflashing is a later, model-specific step. [Version-specific operation][V3].

<a id="21443"></a>
## [21443] Hardware Repairs

Inspect dry contacts, shell fit and the microSD connector with power off. No universal component-replacement or hardware unbrick recipe was verified for EZ-FLASH V Plus. Retain full PCB photographs and an original internal backup if a qualified repairer needs it. A separate 3in1 battery repair must not be applied to the Slot-1 board. [Hardware/operation context][V8].

<a id="21444"></a>
## [21444] Frequently Asked Questions

**Is V Plus just a new V shell?** It adds SDHC hardware support.

**Does it work on DSi?** It is the earlier DS/DS Lite product; Vi is separate.

**Does its bundle battery power DS saves?** The expansion battery holds GBA SRAM, not ordinary Slot-1 save files. [Hardware review][V8], [index][V13], [expansion operation][V12].

<a id="21445"></a>
## [21445] Related Guides

[Visual reference photographs](../../Resources/Images/GB_DS.md#1593).

[V-family identification directory](2007_2010_EZ-Flash_V_Vi.md), [3in1 expansion](2007_EZ-Flash_3in1.md), [setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [homebrew](../../Docs/Homebrew.md), [troubleshooting](../../Troubleshooting/README.md).

<a id="21446"></a>
## [21446] Sources

- [Actual RC16 archive][V37]: static version identity and scoped soft-reset notes
- [Actual original-host RC17 archive][V36]: verified static manifest, root filename/version and cumulative notes
- [Original manufacturer-hosted August 20, 2010 RC17/F101 kernel-branch announcement][V35]: forum-staff attribution and actual September 6 capture; earlier notice-only review; package evidence recorded separately
- [Actual 1.90OB11 package, manifest and shipped English help][V34]
- [Official V launch, December 11, 2006][V16], [original kernel/save workflow][V17] and [1.61 update instructions][V18]
- [Official New Year Edition announcement, December 21, 2007][V19]
- [Official V Plus product/release description][V20], [Express/Standard/Bundle packages][V21] and [hardware/features article][V22]
- [Official 1.86 direct-save/version history][V23], [1.90OB11/Vi and 1.86H exclusion][V24], [v101/3.0OB1 listing][V31]
- [June 2026 branch directory][V32]
- [Official recovered final-branch directory][V25] and original packages [2.0RC20][V26], [3.0OB8][V27], [v108a][V28]
- [Official Vi announcement][V29], [contemporary transition support][V30], [2010 component text report][V11]
- [Preserved version-scoped V guide][V3], [Vi guide][V12], [community archive/bootloader warning][V6], [GBASP V operation review][V7] and [historical index][V13]

- [Actual RC18 archive][V38]: static literal versions, complete manifests and narrowly attributed ordinary documentation
- [Actual RC6 archive][V39] and [actual beta10 archive][V40]: static literal versions, complete manifests and older-scoped English help
Archived primary pages and package manifests supersede unsupported generic filename/update assumptions. A package member timestamp is not automatically its first release date. The preserved V guide explicitly covers 1.60-1.90OB11, so later save paths remain version-scoped. No cartridge was tested for this guide. See the [claim ledger](../../Resources/Research/Claims/ds_gb.json) and [research log](../../Resources/Research/DS_GB_Research_Log.md). Credits: EZ-FLASH, Moonlight, FAST6191, ccosmos, GBASP and the cited original reviewers/wiki contributors.

- [Inspected original 1.86 archive][V41]: exact ZIP member names, static help title and ordinary settings/menu scope

<a id="21447"></a>
## [21447] Last Verified Date

2026-12-30 for the actual 1.90OB11 package and later directory comparison; earlier package/source checks retain December 29 dates. No cartridge testing. Original announcements, historical official directory pages and the 2.0RC20/3.0OB8/v108a manifests/readmes were recovered directly. Remaining gaps: a complete PCB/component register, every early updater/downgrade prerequisite, precisely verified save paths across every release, and standardized power/game/link/sleep tests.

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

[V32]: http://web.archive.org/web/20260602225210/https://www.ezflash.cn/download/ "June 2, 2026 manufacturer directory retains V Plus 2.0RC20 branch"

[V33]: https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=42098148&fk=55bdea "Manufacturer-linked Chinese public legacy V/Vi folder, observed December 30"

[V34]: http://web.archive.org/web/20110731093715id_/http://www.ezflash.cn/zip/ez5190ob11.zip "Actual original-host 1.90OB11 ZIP, historical moonshl layout and shipped English help"

[V35]: http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&extra=page%3D1 "Original manufacturer-hosted support post by 听风 (supermoderator), August 20, 2010 at 09:16; actual September 6 capture; RC17 versus Vi firmware[101] OB2 branches"

[V36]: http://web.archive.org/web/20150114041334id_/http://www.ezflash.cn/zip/2.0RC17.rar "Actual original-host RC17 RAR4; static manifest, root kernel and cumulative notes inspected"

[V37]: http://web.archive.org/web/20120205223717id_/http://www.ezflash.cn/zip/RC16.rar "Actual original-host RC16 RAR4, static member/version inspection and scoped soft-reset notes"

[V38]: http://web.archive.org/web/20150114041041id_/http://www.ezflash.cn/zip/2.0RC18.rar "Actual original-host RC18 RAR4; static kernel literal and ordinary manifest scope"

[V39]: http://web.archive.org/web/20150114131334id_/http://www.ezflash.cn/zip/2.0RC6_9-18.rar "Actual original-host RC6 RAR4; static kernel literal and full manifest"
[V40]: http://web.archive.org/web/20210227044929id_/http://www.ezflash.cn/zip/190ob10.zip "Actual original-host beta10 ZIP; static kernel literal and older-scoped English help"

[V41]: http://web.archive.org/web/20150124180051id_/http://www.ezflash.cn/zip/ez5kernel080806.zip "Actual original V/V Plus 1.86 ZIP; static version, complete manifest and ordinary settings/menu scope"

[V42]: https://web.archive.org/web/20081227085728id_/http://www.ezflash.cn/faq-c.htm "Historical manufacturer-hosted Wiki-derived Plus/kernel 1.72 usage page; conflicting restore labels"

[V43]: https://ww1.microchip.com/downloads/aemDocuments/documents/FPGA/ProductDocuments/DataSheets/ProASIC%C2%AE3-Flash-Family-FPGAs-with-Optimal-Soft-ARM-Datasheet-DS50003269.pdf "Microchip DS50003269C, printed pages 2 and 5; A3P250 is a ProASIC 3 device"

[V44]: https://web.archive.org/web/20081109012311id_/http://www.ezflash.cn:80/faq.htm "Maker-hosted Wiki-derived English Plus/kernel 1.72 quickstart; consistent backup/restore labels"
