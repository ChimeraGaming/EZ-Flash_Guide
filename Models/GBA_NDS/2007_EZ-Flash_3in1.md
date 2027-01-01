<a id="21200"></a>
# [21200] EZ-FLASH 3in1 Expansion Pack

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|             _____         ___   _   _         _              |
|            |___ /        |_ _| | \ | |       / |             |
|              |_ \   ___   | |  |  \| |  ___  | |             |
|             ___) | |___|  | |  | |\  | |___| | |             |
|            |____/        |___| |_| \_|       |_|             |
|                                                              |
|                 EZ-FLASH 3IN1 EXPANSION PACK                 |
|                   MODEL REFERENCE [21200]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable models: EZ-FLASH 3in1 Expansion Pack; revisions are distinguished below.

**Before changing games or batteries:** [back up pending SRAM](#21228). Game code retained in NOR and a save backed up to the Slot-1 card are separate things.

[Return to Index](../../README.md) | [Model Directory](../README.md) | [Previous Section](../All_DS/2023_EZ-Flash_Parallel.md) | [Next Section](2006_EZ-Flash_V.md)

Evidence terms are used literally: **Officially Documented** identifies manufacturer material; **Independently Verified** identifies documented independent testing with its scope stated; **Community Reported** is a report with limited confirmation; **Unverified** needs stronger evidence; **Unknown** means the reviewed sources did not settle the point; **Not Applicable** explains a category that does not apply. No hardware testing was performed for this guide.

Page contents:

- [21201] [Overview](#21201)
- [21202] [Product History](#21202)
- [21203] [Release Date](#21203)
- [21204] [Hardware Revisions](#21204)
- [21205] [Cartridge Identification](#21205)
- [21206] [PCB Identification](#21206)
- [21207] [Supported Consoles](#21207)
- [21208] [Supported Game Systems](#21208)
- [21209] [Technical Specifications](#21209)
- [21210] [Hardware Components](#21210)
- [21211] [Memory Specifications](#21211)
- [21212] [Storage Compatibility](#21212)
- [21213] [Battery Information](#21213)
- [21214] [Power Consumption](#21214)
- [21215] [Real-Time Clock](#21215)
- [21216] [Firmware History](#21216)
- [21217] [Kernel History](#21217)
- [21218] [Official Downloads](#21218)
- [21219] [Required Software](#21219)
- [21220] [Initial Setup](#21220)
- [21221] [Firmware Installation](#21221)
- [21222] [Firmware Recovery](#21222)
- [21223] [Directory Structure](#21223)
- [21224] [Installing Games](#21224)
- [21225] [Launching Games](#21225)
- [21226] [Save Management](#21226)
- [21227] [Save File Formats](#21227)
- [21228] [Save Backup and Restoration](#21228)
- [21229] [Cheat Support](#21229)
- [21230] [Theme Support](#21230)
- [21231] [Thumbnail Support](#21231)
- [21232] [Save State Support](#21232)
- [21233] [Soft Reset Support](#21233)
- [21234] [Sleep Mode Support](#21234)
- [21235] [Rumble Support](#21235)
- [21236] [Link and Multiplayer Compatibility](#21236)
- [21237] [Emulation Support](#21237)
- [21238] [Homebrew Compatibility](#21238)
- [21239] [Additional Features](#21239)
- [21240] [Known Issues](#21240)
- [21241] [Limitations](#21241)
- [21242] [Troubleshooting](#21242)
- [21243] [Hardware Repairs](#21243)
- [21244] [Frequently Asked Questions](#21244)
- [21245] [Related Guides](#21245)
- [21246] [Sources](#21246)
- [21247] [Last Verified Date](#21247)

<a id="21201"></a>
## [21201] Overview

The 3in1 is a Slot-2 expansion providing GBA game memory, DS rumble and DS RAM expansion. It has no microSD slot or independent file browser; a Slot-1 cartridge and compatible manager normally supply files and control it. A game already programmed in NOR can boot as a GBA cartridge when shell/console fit permits. [Hardware reference][E1].

<a id="21202"></a>
## [21202] Product History

The expansion was sold with or separately from EZ-FLASH V. Public libraries enabled third-party Slot-1 software. Later chip substitutions and the higher-NOR-capacity Plus required updated managers; compatibility must be checked by board revision, not just the 3in1 label. [Revision guide][E2], [developer update announcement][E3].

<a id="21203"></a>
## [21203] Release Date

**Official announcement:** February 6, 2007, in the recovered manufacturer article. The photographic community guide places a first production group in April 2007, which is a different milestone. Plus had a manufacturer developer-source announcement on December 1, 2008. Windirt targeted the third week of December and repeated an expected release the following week on December 12; these plans do not establish actual first sale. Exact first retail day remains unknown; the 2007 filename covers the family rather than every board. [Original announcement][E9], [board chronology][E2], [Plus update][E3], [original representative posts][E19].

<a id="21204"></a>
## [21204] Hardware Revisions

| PCB marking | Photographic-guide identification | Manager display / caution |
| --- | --- | --- |
| `EZ5C10` | Original Lite board | `3in1` |
| `EZ5C13` | New 3in1 component substitution | `New3in1` |
| `EZ5C3` | Guide's photographed Plus sample | `3in1Pls`; 64 MB NOR in that guide; PCB code alone does not prove capacity |
| `EZ5C11` | Later non-Plus production | Often `3in1`; old managers may mishandle expansion mode |
| `EZ5C5` | Full GBA-size / DS-original shell | Physical fit differs from Lite |

Authors number these revisions differently: one guide calls later C11 a fourth revision while another discussion calls it a first-type board. Use the **PCB code, chip markings and manager detection** together. Neither a shell color nor an unqualified v1/v2/v3 label is adequate. [Photographs and tool labels][E2], [taxonomy conflict][E12].

**Software IDs are not unique board identifiers.** In the [original December 2010 discussion](https://projectpokemon.org/home/forums/topic/11330-a-tool-to-backup-hgss-saves/page/2/), reported C10 and C11 samples share the legacy diagnostic values `227e` / `2218`. These are attributed software outputs, without independently paired PCB photographs; they do not identify a fitted chip or establish its physical density. Record the printed board code separately.

<a id="21205"></a>
## [21205] Cartridge Identification

Confirm whether the shell is DS Lite-sized or full GBA-sized. DS Lite-sized plastic is not a flush-fit cartridge for every GBA/DS shell. A label saying EZ-FLASH V on the expansion does not make it the Slot-1 V cartridge. The expansion has GBA edge contacts, no microSD slot and a rumble mechanism. [Reference images][E1].

<a id="21206"></a>
## [21206] PCB Identification

Photograph the full `EZ5C10`, `EZ5C13`, `EZ5C3`, `EZ5C11` or `EZ5C5` marking and both board sides. A Plus label alone is weaker than detecting its actual NOR device. The guide's photos establish examples, not a complete manufacturer serial/revision database. Keep the exact PCB code when reporting rumble/browser mode trouble or selecting an ExpLoader build. [Board photographs][E2].


Actual archived image inspection reads these PCB strings: `EZ5C10 1/2007`, `EZ5C13 01/2008`, `EZ5C3 03/2008`, `EZ5C11 7/2007` and `EZ5C5 07/03`. They are visible silkscreens, not established first-sale dates or a reliable chronological revision sequence. A separate review pictures **green** `EZ5C3`, whereas the guide pictures a blue example; color alone is therefore inadequate. [Original photographs][E2], [separate photographed board][E16], [inspection catalog](../../Resources/Research/Claims/ds_gb_images.json).

A separate [DS-Scene review displayed April 7, 2007][E21] supplies three views of one additional sample. The paired logic-side photograph visibly reads **`EZ5C1` / `1/2007`**, with **Altera MAX II / `EPM240GT100C5`**. No trailing `0` establishing `EZ5C10` is visible, and the full U3 memory code and cell marking remain unresolved. The source retains its original red damage/bridge annotations. The reviewer reports blemishes and a crossed chip leg; a contributor's damaged/pre-production suggestion is unconfirmed. This is an unmapped parent-family reference, with no new typed revision, fitted-memory density or universal fault claim.

<a id="21207"></a>
## [21207] Supported Consoles

DS Lite is the principal intended host. Original DS requires a shell that fits its GBA slot. GBA/GBA SP/Game Boy micro can boot an already-written NOR game when physical fit permits; they cannot run the DS manager. DSi and 3DS have no Slot-2 and are incompatible as hosts. [Compatibility reference][E1], [standalone behavior][E6].

<a id="21208"></a>
## [21208] Supported Game Systems

Native GBA games from PSRAM/NOR in GBA mode, subject to memory and patching limits. DS games run from the separate Slot-1 cartridge; 3in1 adds RAM/rumble features, not a DS game filesystem. GB/GBC games require an emulator compiled for the chosen host. [Functions][E1].

<a id="21209"></a>
## [21209] Technical Specifications

| Hardware | Capacity/function |
| --- | --- |
| Original NOR | 256 Mbit = 32 MB |
| Plus NOR | 512 Mbit = 64 MB |
| PSRAM | 128 Mbit = 16 MB |
| Save SRAM | Later developer record: 512 KB; launch advertisement: 256 KB, unresolved by PCB |
| Rumble | Programmable expansion function |

A 64 MB NOR chip does not mean an ordinary GBA ROM can address all 64 MB at once. Manager support determines banking/multigame availability. [Hardware reference][E1], [Plus source announcement][E3].

<a id="21210"></a>
## [21210] Hardware Components

The board contains NOR for persistent game contents, PSRAM for quicker temporary loading, battery-backed SRAM for saves, and rumble hardware. Revision changes affect chip commands and detection. No removable media controller or standalone menu is provided. [Hardware reference][E1], [revision guide][E2].

<a id="21211"></a>
## [21211] Memory Specifications

Original standard capacities are **16 MB PSRAM** and **32 MB NOR**; Plus retains 16 MB PSRAM and raises NOR to **64 MB**. PSRAM loses the loaded game without power, NOR retains it without a battery, and save SRAM still depends on the coin cell. The extra Plus NOR does not make all 64 MB bank-switching software compatible. [Hardware reference][E1], [maintained manager limitation][E11].

Rudolph's original 0.57 README specifies **512 KB SRAM, 8 KB pages** and the following **software allocation**:

| Offset | Length | ExpLoader 0.57 use |
| --- | --- | --- |
| 0 KB | 64 KB | Unused |
| 64 KB | 128 KB | NOR game's save |
| 192 KB | 8 KB | Management data |
| 200 KB | 128 KB | PSRAM game's save |
| 328 KB | 184 KB | Unused remainder |

**Unresolved capacity conflict:** the February 2007 manufacturer announcement explicitly advertises **2 Mbit = 256 KB SRAM**. The manufacturer representative's December 2, 2008 reply explicitly specifies **4 Mbit SRAM** with **512 Mbit NOR and 128 Mbit PSRAM** for the Plus-era update. Later original-developer and wiki records likewise specify4Mbit=512 KB. No complete per-PCB physical-capacity map was recovered that proves whether the launch text was a specification error or described different hardware. The bank layout above is not evidence that every board physically has 512 KB. [Official launch specification][E9], [later manufacturer specification][E19], [original developer README][E10].


**One physical part now corroborated:** a clearer original review photo of a green `EZ5C3 03/2008` board has readable U3 **`M6MGT321S4TP`**. The matching Renesas manufacturer datasheet specifies **32 Mbit NOR plus 4 Mbit = 512 KB SRAM** in that package. Its NOR die is not automatically the board's main game NOR. The other large memory package remains partly covered by the cell. [Actual board photo][E16], [original S4 datasheet, page 1][E17].

The original S8 counterpart has 8 Mbit SRAM instead, illustrating why a faint suffix must not be guessed. Several older C10/C13/blue-C3/C11/C5 markings remain faint or covered, so this one confirmed 512 KB part does not resolve the launch 2 Mbit advertisement for every board. Bus wiring and manager-visible allocation are separate questions. [Original S8 datasheet, page 1][E18], [datasheet inspection record](../../Resources/Research/Claims/ds_gb_datasheets.json).

<a id="21212"></a>
## [21212] Storage Compatibility

**Not Applicable to onboard storage:** 3in1 has no SD slot or filesystem. Card size, FAT support and directories belong to the separate Slot-1 cartridge and manager. A larger host card does not increase 3in1 PSRAM/NOR. Back up the host card before changing the manager. [Architecture][E1].

<a id="21213"></a>
## [21213] Battery Information

The cell retains pending SRAM saves, not the NOR game. The original close-up actually inspected for this guide visibly reads **CR1220** on a tabbed cell. Its PCB identification code is hidden, so it is a pictured example rather than proof for every revision. Match the actual PCB, polarity and tab orientation before replacement; do not heat a bare cell to attach your own tabs or assume every production unit is identical. Back up the correct SRAM banks through the current manager before disconnection, including any standalone NOR game's pending save. [Board/battery photographs][E2], [SRAM layout][E10].

<a id="21214"></a>
## [21214] Power Consumption

**Unknown:** a measured, revision-controlled consumption table. Rumble intensity and active expansion use can change host battery life. Do not transfer Omega/Junior power figures to 3in1 or treat an expansion being idle as equivalent to NOR writing. [Hardware functions][E1].

<a id="21215"></a>
## [21215] Real-Time Clock

**No RTC is fitted in the documented 3in1 family**, explicitly stated by the board-identification guide. A battery for SRAM does not imply a clock. RTC-dependent GBA games need their own compatible software workaround, with different behavior from original clock hardware. The DS console clock alone does not supply a missing GBA cartridge RTC. [Explicit hardware limitation][E2].

<a id="21216"></a>
## [21216] Firmware History

**Not Applicable as a user-flashable onboard menu/firmware history.** Updating the Slot-1 kernel or manager adds support for expansion hardware. A Plus source/library update is not an internal firmware update to be flashed into every 3in1. [Developer-library announcement][E3].

The actual manufacturer **`512triplecardsrc.rar`** was recovered from the announcement's exact link. It contains `dsCard.cpp` and `dsCard.h`, bearing EZFlash Group copyright and aladdin credit; no README or license file is present. This establishes a published developer source archive for 512 Mbit support, not a formal unrestricted license or a cartridge firmware update. Only its manifest, provenance header and fingerprints were inspected. [Original source package][E20], [manufacturer representative announcement][E19].

<a id="21217"></a>
## [21217] Kernel History

There is no onboard filesystem kernel. EZ V-family integrated support, Rudolph's original GBA ExpLoader and later forks are distinct manager choices.

- Rudolph 0.57 README dates that version May 12, 2008 and documents the original save-bank layout.
- The original 0.58b author post was published December 21, 2008; the separate contemporary discussion was posted December 22. Those original notes document a FLASH512 save fix and untested Plus support using only the first 32 MB of NOR. A FAT-initialization fix appears in later catalog text, but is not established by these original release passages.
- ApacheThunder's maintained fork is rebuilt from recovered 0.57 source; the author reports later original source was lost. It adds Plus support and 64 MB writes but explicitly does not make retail 64 MB GBA Video images compatible.

Choose by actual board/readme and preserve your current manager/save backup. [Original readme][E10], [contemporary release][E4], [maintained project][E11], [version catalog][E13].

<a id="21218"></a>
## [21218] Official Downloads

The archived official software page links **EZ3in1tool 1.0**, a **PC** game/cheat patcher. The recovered `3in1tool.zip` contains `3In1Tools.exe`, `EZ4Patch.dll`, supporting DLLs and cheat resources; no readme was present. It is not Rudolph's DS `GBA_ExpLoader.nds` and not an internal firmware updater. No executable was run. [Official software listing][E14], [actual archived manufacturer ZIP][E15].

For DS-side managers, consult [Rudolph's release discussion][E4] or [ApacheThunder's maintained repository][E11]. See the separate [GBA ExpLoader profile](../../Resources/Community/GBA_ExpLoader.md) before changing manager or save format.

<a id="21219"></a>
## [21219] Required Software

A DS/DS Lite, working Slot-1 cartridge with its own matching kernel, and a manager supporting the actual 3in1 revision are needed for ordinary loading/backup. GBA ExpLoader is an independent application by Rudolph, not an EZ-FLASH kernel. Some workflows apply SRAM save patches; follow the chosen manager's documentation rather than stacking multiple unknown patches. [Manager history][E4], [compatibility reference][E1].

<a id="21220"></a>
## [21220] Initial Setup

1. Identify shell fit and board variant. Never force the Lite shell into an incompatible slot.
2. If the expansion has been used, preserve pending SRAM through its existing compatible working manager before changing that manager or host-card files. Then copy the Slot-1 card, including saves, INI and management data, to a computer.
3. Install a documented manager version that recognizes your board.
4. Insert both cartridges with power off, boot the DS, and open the manager.
5. On a used expansion, preserve existing SRAM before loading a different save/game.
6. Test a small known-good GBA game in PSRAM, then test an ordinary in-game save and manager backup.
7. Use NOR only after the save workflow is understood, and keep power stable during writing.

Success is a running game plus a verified host-card save backup, not just a completed NOR write. [Manager workflow][E5], [save mapping][E6].

<a id="21221"></a>
## [21221] Firmware Installation

**Not Applicable:** there is no documented cartridge kernel/firmware installation step. Install or replace the Slot-1 manager instead, preserving its readme and old version. Never copy `ezkernel.bin`, `ezkernelnew.bin` or a Vi updater to the host expecting it to update the expansion. [Architecture][E1].

<a id="21222"></a>
## [21222] Firmware Recovery

If a manager fails to detect the expansion, check shell/contact fit and revision support using a spare host-card setup. A failed NOR write may be retried with the correct manager after saving all SRAM data elsewhere, but do not begin erasing before that backup. A dead battery affects save retention; it does not necessarily mean NOR has failed. No universal hardware-flash recovery procedure was verified. [Revision detection][E2], [memory distinction][E1].

<a id="21223"></a>
## [21223] Directory Structure

Illustrative **GBA ExpLoader host-card** tree, not an internal 3in1 filesystem:

```text
/
  GBA_ExpLoader.nds
  GBA_ExpLoader.ini
  GBA/
    Example.gba
  GBA_SAVE/
    Example.SAV
    Example.SV1
  GBA_SIGN/
    ...generated SGN and management data...
```

The supplied INI defaults are `SaveDir /GBA_SAVE` and `SignDir /GBA_SIGN`; they are configurable. Preserve both directories and the INI. Rudolph's six ordinary slots use `.SAV`, `.SV1` through `.SV5`; selecting the wrong slot can resemble save loss. EZ V's integrated manager instead documents `/GBASAVE/`. [Original readme and INI][E10], [integrated path][E7].

<a id="21224"></a>
## [21224] Installing Games

Copy GBA files to the **Slot-1** card. In the manager choose temporary PSRAM loading for games within its supported size/save limits, or NOR programming for larger/persistent games. A game written to NOR remains until overwritten/erased; selecting another game can replace SRAM contents, so commit the previous save first. [Memory/compatibility reference][E1], [manager guide][E5].

<a id="21225"></a>
## [21225] Launching Games

PSRAM games launch through the manager and need reloading after power loss. NOR games can be launched through the supported manager or, when configured and fitted appropriately, through normal GBA startup. A GBA console cannot browse the host DS card. A multi-ROM NOR menu is manager-specific and not guaranteed by the Plus label. [Boot behavior][E6], [multigame limitation][E1].

<a id="21226"></a>
## [21226] Save Management

Gameplay writes battery-backed SRAM. Reopen the **same manager** to commit that data to Slot-1 storage before changing games, batteries, software or save files. NOR and PSRAM modes can use different save areas. Standalone GBA NOR play still requires a later DS/manager visit for an SD backup. [Original manager workflow/banks][E10].

Rudolph explicitly warns that ExpLoader's SRAM save method differs from `3in1_ExpPack_Tool`; using them interchangeably without a prior SRAM backup can destroy the association between game and pending data. A new manager detecting the expansion does not prove it understands the previous manager's metadata. [Original warning][E10].

<a id="21227"></a>
## [21227] Save File Formats

Rudolph's manager exports ordinary raw `.SAV` and optional `.SV1` through `.SV5`, named for the game. It adjusts sizes to the detected save type; EEPROM is represented as 8 KB when it cannot distinguish 512-byte and 8 KB variants. Unknown types default to 64 KB SRAM in the original 0.57 readme. Padding beyond actual payload is not automatically corruption. Later fixes and custom games need their own compatibility checks. [Original format documentation][E10], [0.58b FLASH512 fix][E4].

A whole `SRAM.BIN` backup contains management/bank data and is not interchangeable with one game's `.SAV`. Save states are a different format. [Original backup commands][E10].

<a id="21228"></a>
## [21228] Save Backup and Restoration

1. Before a change, use the current manager's manual backup and copy all game slots, INI and management data to a computer.
2. In original ExpLoader PSRAM mode, **B** backs up the pending game, **X** backs up all SRAM to `SRAM.BIN`, and **Y** restores that whole image. Restoration overwrites SRAM, so preserve the existing image first.
3. In original NOR mode, **B** backs up SRAM and **Y** loads the selected game save into SRAM; **A** backs up, writes a new NOR game and loads its save. These controls have different effects between modes.
4. To import a game save, first commit the old pending data, replace the correct host file with power off, then let the same manager load it. The original readme warns the host save is loaded into SRAM each launch, even for the same game.
5. Verify a recognizable checkpoint and retain both original files until confirmed.

Follow the actual version's on-screen controls if using a fork. [Original manager instructions][E10], [maintained changes][E11].

<a id="21229"></a>
## [21229] Cheat Support

**Unsupported as an independent cartridge cheat engine.** A prepatched GBA game or manager-provided patch is separate software. DS cheats belong to the Slot-1 kernel. Save changes caused by a cheat are still stored in the expansion's SRAM until backed up. [Expansion functions][E1].

<a id="21230"></a>
## [21230] Theme Support

**Not Applicable:** no onboard menu/skin loader. Themes are features of the Slot-1 kernel or manager, not 3in1 firmware. Omega `.skn` instructions do not apply. [Architecture][E1].

<a id="21231"></a>
## [21231] Thumbnail Support

**Not Applicable:** no file browser or thumbnail database in the expansion. Any preview art is supplied by host software. No 3in1 image-format specification was recovered. [Architecture][E1].

<a id="21232"></a>
## [21232] Save State Support

**Unsupported by the expansion itself.** Ordinary SRAM backups are not snapshots of GBA execution. A separate patched loader must document any additional feature rather than assuming that PSRAM supplies save states. [Hardware functions][E1].

<a id="21233"></a>
## [21233] Soft Reset Support

**Not Applicable as a universal expansion-menu hotkey.** Game/host-manager reset behavior varies. Returning from GBA mode to the DS manager may require a power cycle, making battery retention important. Save and back up through the documented workflow rather than assuming a DS-kernel hotkey works in GBA mode. [Save/boot operation][E6].

<a id="21234"></a>
## [21234] Sleep Mode Support

**Unsupported as an added GBA sleep feature.** DS lid sleep behavior depends on the running DS software, while GBA games may have game-specific sleep. Neither guarantees that SRAM has been exported to the host card. [Function scope][E1].

<a id="21235"></a>
## [21235] Rumble Support

DS rumble is one of the three principal features, but the Slot-1 kernel/homebrew must initialize the expansion. Some kernels expose strength controls. A 3in1 motor is not a general mechanism for adding rumble to unmodified GBA games. Board-specific initialization support matters. [Hardware reference][E1], [later-board guide][E2].

<a id="21236"></a>
## [21236] Link and Multiplayer Compatibility

In a compatible GBA console and suitable shell, ordinary GBA link play depends on the game and cable. DS-to-GBA linkage can use an appropriate NOR-loaded game when the DS title recognizes the expansion's cartridge behavior; this is not guaranteed for every title/save type. A comprehensive verified matrix is **Unknown**. Back up before trades/transfers. [Standalone NOR behavior][E6].

<a id="21237"></a>
## [21237] Emulation Support

GB/GBC/NES or other systems require a host-appropriate emulator compiled as GBA software or separate DS homebrew. Those are emulation, distinct from native GBA execution. DS homebrew can use the RAM expansion if it explicitly supports the 3in1. [Expansion compatibility][E1].

<a id="21238"></a>
## [21238] Homebrew Compatibility

Published libraries and managers support homebrew RAM, rumble and GBA loading. Plus and later boards require detection/library support; merely detecting original 3in1 does not establish later-board compatibility. Programs written for another RAM expansion may need patches. [Developer source update][E3], [revision guide][E2].

<a id="21239"></a>
## [21239] Additional Features

The PSRAM can serve as a DS memory expansion, including browser use with compatible initialization/patching. Rumble and RAM modes are controlled by host software. NOR persistence can make the expansion act like a standalone GBA cartridge after programming. These are distinct modes, not simultaneous access to three independent game libraries. [Hardware/compatibility reference][E1].

<a id="21240"></a>
## [21240] Known Issues

| Symptom | Scope |
| --- | --- |
| Manager detects no expansion | Revision/library or contact/fit issue possible |
| Game exceeds PSRAM limit | Use an appropriate NOR path; PSRAM is 16 MB |
| Saves disappear after power-off | Check SRAM backup workflow and cell before suspecting NOR |
| Only part of Plus NOR usable | Manager may support only 32 MB despite a 64 MB chip |
| RAM/rumble missing on later board | Tool support is revision-specific |

[Revision guide][E2], [manager-release limits][E4], [save behavior][E6].

<a id="21241"></a>
## [21241] Limitations

No onboard microSD, browser, RTC or standalone save-file backup. PSRAM is limited to 16 MB. Ordinary GBA addressing remains limited even when Plus contains 64 MB NOR; multigame support needs appropriate software. DSi/3DS cannot host Slot-2. Battery-backed SRAM is not an indefinite save archive. [Hardware reference][E1], [Plus announcement][E3].

<a id="21242"></a>
## [21242] Troubleshooting

Start with a backed-up host card, correct manager version and clean/reseated contacts with power off. Distinguish detection failure, game-size limits, save-patching problems and a dead battery. Preserve SRAM before any erase/write tests. If the same game works in NOR but not PSRAM, compare size/save constraints before declaring hardware failure. For battery tests, use a disposable test save and verify both retention and host-card backup. [Manager limits][E1], [save mapping][E6].

<a id="21243"></a>
## [21243] Hardware Repairs

Board photos support identification and inspection of battery tabs, contacts and visible damage. Replace a depleted cell only after exporting SRAM, using a correctly tabbed part and appropriate soldering skill. Removing the cell can destroy pending saves. No validated general NOR/PSRAM chip replacement guide was recovered. Do not apply an Omega oscillator repair to 3in1 without a matching diagnosis. [Photographic revision guide][E2].

<a id="21244"></a>
## [21244] Frequently Asked Questions

**Does Plus have only 32 MB NOR?** The chip is 64 MB; software may expose only 32 MB.

**Where is the SD card?** In the separate Slot-1 cartridge.

**Does NOR retain my save without the battery?** NOR retains game code; SRAM holds the pending save.

**Can I use it in a DSi?** No Slot-2 is present. [Hardware][E1], [Plus software limit][E4].

<a id="21245"></a>
## [21245] Related Guides

[Visual reference photographs](../../Resources/Images/GB_DS.md#1592).

[V-family directory](2007_2010_EZ-Flash_V_Vi.md), [save management](../../Docs/Save.md), [battery reference](../Batteries.md), [homebrew](../../Docs/Homebrew.md), [troubleshooting](../../Troubleshooting/README.md).

<a id="21246"></a>
## [21246] Sources

- [Original February 2007 manufacturer announcement][E9] and [December 2008 representative specifications/release plans][E19]
- [Actual 512 Mbit developer-source archive][E20]
- [Official 2008 software listing][E14] and [actual archived PC-tool ZIP][E15]
- [Rudolph's original 0.57 README preserved with source][E10] and [0.58b contemporary release][E4]
- [ApacheThunder maintained manager, source provenance and limitations][E11]
- [Photographic PCB/revision/RTC/battery guide][E2], [different revision taxonomy][E12], [hardware wiki][E1]
- [Original DS-Scene paired-board review and sample-condition discussion][E21]
- [Plus developer-library update][E3], [historical illustrated manager guide][E5], [bank discussion][E6], [integrated-loader reference][E7] and [historical original blog][E8]

Official launch SRAM capacity differs from the later manufacturer 4 Mbit statement and developer documentation. The page records the conflict rather than guessing an undocumented per-board correction. Archived packages were inspected as data only. No cartridge was tested. See the [claim ledger](../../Resources/Research/Claims/ds_gb.json), [research log](../../Resources/Research/DS_GB_Research_Log.md) and [manager profile](../../Resources/Community/GBA_ExpLoader.md). Credits: EZ-FLASH, Rudolph, ApacheThunder, cory1492, stl25 and the named community investigators.

<a id="21247"></a>
## [21247] Last Verified Date

2027-01-01 for the additional DS-Scene photographs and discussion. The original Plus-era representative thread/source archive was checked December 30, 2026; earlier photo/datasheet checks retain December 29 dates. No cartridge testing. Open questions include first retail day, official full revision register, physical SRAM capacity per PCB resolving the 2/4 Mbit conflict, cells across all batches, and comprehensive manager/link/power testing. Exact original-manager banks and slots are documented without implying universal compatibility.

[E1]: https://wiki.gbatemp.net/wiki/EZ-Flash_3_in_1 "GBAtemp 3in1 hardware and compatibility reference"
[E2]: https://gbatemp.net/threads/how-to-tell-which-version-of-the-3in1-you-have.130659/ "3in1 revision identification and board photographs"
[E3]: https://gbatemp.net/threads/ezflash-3-in-1-source-code-updated.119667/ "Contemporary Plus developer-source announcement"
[E4]: https://gbatemp.net/threads/gba-exploader-v0-58b-released.124412/ "Rudolph GBA ExpLoader 0.58b release discussion"
[E5]: https://hackconsolas.wordpress.com/wp-content/uploads/2008/06/tutorial-ez.pdf "Historical loader operation illustrated guide"
[E6]: https://gbatemp.net/threads/ezflash-3in1-not-plus-saving.166814/ "3in1 SRAM bank and save behavior developer discussion"
[E7]: https://wiki.bibanon.org/EZ_Flash/VI "Archived EZ V/Vi usage documentation"
[E8]: http://kotei.blog.so-net.ne.jp/ "Rudolph original blog historical reference"

[E9]: http://web.archive.org/web/20070219073101/http://www.ezflash.cn:80/en/article.asp?id=45 "Original official 3in1 announcement"
[E10]: https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/GBA_ExpLoader/Readme_EN_UTF-16.txt "Rudolph original 0.57 README"
[E11]: https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/README.md "Maintained manager and original-source provenance"
[E12]: https://gbatemp.net/threads/3in1-integration-with-acekard.318550/ "Revision-number taxonomy conflict"
[E13]: https://www.gamebrew.org/wiki/GBA_exploader "Manager release-version catalog"
[E14]: http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm "Official 3in1 PC-tool listing"
[E15]: http://web.archive.org/web/20111203164427/http://www.ezflash.cn/zip/3in1tool.zip "Actual archived official PC-tool ZIP"

[E16]: https://www.beyondconsoles.tk/2017/11/ez-flash-3in1-expansion-pack-review.html "Separate original green EZ5C3 board photographs"
[E17]: https://www.radioradar.net/en/files.html?fid=547937 "Original Renesas M6MGB/T321S4TP datasheet, mirrored PDF"
[E18]: https://www.radioradar.net/en/files.html?fid=547939 "Original Renesas M6MGB/T321S8TP datasheet, mirrored PDF"

[E19]: http://web.archive.org/web/20081230075738/http://ezflash.sosuke.com:80/viewtopic.php?f=16&t=13482 "Original windirt December 2008 specifications and planned release window"
[E20]: http://web.archive.org/web/20130614034828/http://www.ezflash.cn/zip/512triplecardsrc.rar "Actual manufacturer 512triplecardsrc.rar developer source archive"

[E21]: https://www.ds-scene.net/?id=555&s=viewtopic "Original retrohead review, paired EZ5C1 photographs and source-condition discussion"
