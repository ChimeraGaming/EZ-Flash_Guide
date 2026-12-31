<a id="16640"></a>
# [16640] GBA ExpLoader: original releases and maintained fork

[Community software directory](README.md) | [3in1 reference](../../Models/GBA_NDS/2007_EZ-Flash_3in1.md) | [Save guide](../../Docs/Save.md)

This profile separates Rudolph's original DS-side manager from ApacheThunder's maintained fork. It is software for compatible Slot-2 hardware, not a GBA emulator or a cartridge firmware updater. No executable was run and no cartridge was tested for this guide. Documentary follow-up checked 2026-12-30.

Contents: [Identity](#16641), [Provenance](#16642), [Versions](#16643), [Hardware](#16644), [Installation](#16645), [Directories](#16646), [SRAM banks](#16647), [Saves and slots](#16648), [Backup and restore](#16649), [Expansion and reset](#16650), [Limits](#16651), [Sources](#16652).

<a id="16641"></a>
## [16641] Identity

GBA ExpLoader runs on a DS/DS Lite Slot-1 cartridge. It writes a GBA file to supported Slot-2 PSRAM or NOR, patches supported save routines to the expansion's SRAM and starts native GBA mode. The Slot-1 card supplies the filesystem. DSi and 3DS have no Slot-2; the presence of a DS-mode flashcart does not add one. [Original readme][X1].

The manufacturer's similarly named `3In1Tools.exe` is a **PC patcher**. Its original ZIP contains DLLs and cheat resources, not this `.nds` manager. [Official PC-tool listing][X7], [actual original archive][X8].

<a id="16642"></a>
## [16642] Provenance and licensing scope

Rudolph created the original manager. ArcheyChen reports obtaining its 0.57 source directly from him by email. The preserved correspondence says the 0.58b resources were lost and permits use of the supplied source; it is not a claim that the recovered source exactly reproduces 0.58b. ApacheThunder's repository modernizes that 0.57 base and credits cory1492's updated gbaldr source for restoring Plus support, stl25 for testing and devkitPro/WinterMute for the bootloader. [Maintainer provenance and credits][X2].

The repository API did not identify one top-level SPDX license. Treat the original author permission, inherited components and individual notices separately; do not describe the whole project as GPL or Apache merely because another EZ-FLASH project uses that license. This guide links the source and releases and does not redistribute its executable. [Repository][X3].

<a id="16643"></a>
## [16643] Version distinctions

| Line | What the reviewed records establish |
| --- | --- |
| Original 0.57 | README dates it 2008-05-12; preserved source/readme available |
| Original 0.58b | Author post published 2008-12-21 at 15:00:15 +09:00; separate GBAtemp announcement 2008-12-22. Author describes a FLASH512 fix and untested Plus support using the first 32 MB NOR. Catalog additionally records the FAT initialization fix; actual payload build date remains Unknown |
| Unofficial 0.58b0 / b0MX | Separate patch lineage; catalog notes do not promise repaired Plus rumble/browser modes |
| ApacheThunder maintained fork | Rebuilt from 0.57 source, with modern host support and restored Plus handling; repository source and current releases are the authority for its current behavior |

The primary **0.67** release was published **2025-12-25 at 16:00:37 UTC**; the GameBrew catalog separately labels it **Last Updated 2025-12-26**. The catalog's timezone is not established here. The 0.67 release asset is `GBA_ExpLoader.nds` (715328 bytes), without a bundled INI/readme asset. Preserve matching configuration and documentation separately. A version number alone does not prove every original 0.58b patch survived in a reconstruction from 0.57 source. [Original readme][X1], [original 0.58b author post][X12], [GBAtemp announcement][X4], [catalog][X5], [primary 0.67 release][X14].

<a id="16644"></a>
## [16644] Hardware support and Plus capacity

The original readme supports 3in1, EZ4 Lite Deluxe and EWIN Expansion Pak with device-specific functions. NOR and rumble modes are limited to 3in1 in that original release. The maintained fork adds other hardware and restores Plus support. Match the exact board and current release documentation. [Original supported list][X1], [maintained additions][X2].

Standard 3in1 has 16 MiB PSRAM and 32 MiB NOR; Plus has 16 MiB PSRAM and 64 MiB NOR. Original 0.57 documentation gives its 3in1 PSRAM executable limit literally as **16 MByte, precisely 16000 KB**. Keep that manager limit separate from physical PSRAM density; its reason and every later fork's equivalent limit were not established. [Original usage limit][X1].

The maintained **0.60** release reports restored Plus NOR read/write and 64 MB writes; **0.64** reports fixing the X-button launch failure after a Plus NOR write. These are maintainer/tester reports: stl25 tested Plus support, while the maintainer says he did not own a Plus. The maintained README explicitly excludes retail 64 MB GBA Video compatibility. Writing the bytes and implementing the cartridge's required bank behavior are different capabilities. Do not transfer an older release's defect or a later fix to every build. [0.60 release][X15], [0.64 release][X16], [maintained limitation][X2].

<a id="16645"></a>
## [16645] Installation

1. Record the existing manager/version and back up the Slot-1 card and pending Slot-2 SRAM with the existing manager.
2. Obtain the exact documented release from the original project or its maintained fork. Preserve its readme.
3. Put the manager on the Slot-1 card and `GBA_ExpLoader.ini` at its root. Create the save/management folders named by the INI; retain configuration separately when a release supplies only the `.nds` file.
4. Use a compatible DLDI filesystem driver if the host does not patch the program automatically.
5. Insert both cards with power off. Confirm the board is correctly detected before allowing a new game/save to overwrite SRAM.
6. Test a small game, its ordinary save and a manager-to-card backup/reload cycle before a large migration.

The original manager creates a missing game `.SAV` automatically, unlike some older EZ4Client workflows that require a prepared stub. Manually create the configured directories because some original hosts cannot create them reliably. There is no internal 3in1 firmware installation step. [Original installation/readme][X1].

<a id="16646"></a>
## [16646] Directories and management files

The supplied original configuration defaults to `SaveDir /GBA_SAVE` and `SignDir /GBA_SIGN`; both can be changed in the root `GBA_ExpLoader.ini`. Preserve that INI and both directories. The latter contains analyzed `.SGN` records and associated management/header information. Those files are not interchangeable with one game's save. [Actual INI][X6], [original readme][X1].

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
    ...generated management records...
```

The original Japanese 0.57 readme additionally places **`EXP128K.dat`** in `SignDir` for **DSTT GBA&EXPLORER 2IN1**, using a file to retain that device's save-management association. It warns against interchanging multiple such expansion packs or Slot-1 SD cards. Back up that management file with the selected game saves. This is a device-specific rule, not a statement that every expansion uses external metadata. [Original archive, Japanese readme, SRAM composition and Notes][X13].

EZ V-family integrated support instead documents `GBASAVE/`. Omega's `SAVER/` is another workflow. Do not move files between these directories without identifying the manager and selected slot. [Family guide][X9].

<a id="16647"></a>
## [16647] Original 3in1 SRAM bank layout

Rudolph's 0.57 readme describes 512 KB SRAM with 8 KB paging and this allocation. It is a **manager software layout**, not proof every manufactured PCB has that physical capacity.

| Offset | Length | Purpose |
| --- | --- | --- |
| 0 KB | 64 KB | Unused |
| 64 KB | 128 KB | NOR game save |
| 192 KB | 8 KB | Management data |
| 200 KB | 128 KB | PSRAM game save |
| 328 KB | 184 KB | Unused remainder |

The original February 2007 manufacturer announcement advertises 2 Mbit SRAM, whereas this later original-developer record specifies 4 Mbit. A complete per-PCB resolution was not established. A later visual pass matched one green EZ5C3 board's readable M6MGT321S4TP to its manufacturer datasheet, confirming 512 KB physical SRAM for that example. It does not establish every earlier board's density or bus mapping. See the [model memory evidence](../../Models/GBA_NDS/2007_EZ-Flash_3in1.md#21211). Do not label a whole 512 KB SRAM image as one 512 KB game save. [Original bank documentation][X1], [launch specification conflict][X10].

<a id="16648"></a>
## [16648] Save formats and six ordinary slots

Original ExpLoader uses the ROM's base name with `.SAV` for the main slot and `.SV1` through `.SV5` for five alternatives. These are **ordinary save slots**, not running-game save states. The `No_MultiSave` INI option disables the extra-slot interface. [Original readme][X1], [INI][X6].

The original readme says it sizes exports to the detected save type, represents ambiguous EEPROM sizes as 8 KB and defaults an unknown save type to 64 KB SRAM. A trailing padded region alone is not proof of corruption. Later original builds contain save-patch fixes, so custom games and modern releases require their own tests. `SRAM.BIN` is a whole-SRAM backup, including manager metadata and bank data; it is neither one game's raw export nor the manager executable. [Original format notes][X1], [0.58b changes][X4].

**Original 0.57 save-format boundary:** both original readmes warn that Famicom Mini/Classic NES saves changed to the VBA-compatible format and lost compatibility with 0.56-and-earlier saves. The bundled author converter documentation describes conversion in both directions and warns that it **replaces the input file's contents**. Keep an untouched original and convert only a separate copy after identifying its source format. This warning concerns ordinary saves, not save states; no converter was run for this guide. [Original history][X1], [original archive, Fami_mini_cnv readme][X13].

<a id="16649"></a>
## [16649] Backup and restoration

The game changes SRAM during play; its SD file is committed through the manager later. A healthy cell retains pending data across power-off. Standalone NOR play still needs a subsequent DS/manager visit for the host-card backup. [Original save workflow][X1].

| Original 0.57 mode | Control | Effect |
| --- | --- | --- |
| PSRAM | B | Back up the pending game save |
| PSRAM | X | Back up all SRAM to `SRAM.BIN` |
| PSRAM | Y | Restore `SRAM.BIN`, overwriting SRAM |
| NOR | B | Back up SRAM to the game save |
| NOR | Y | Load the chosen game save into SRAM |
| NOR | A | Back up SRAM, write a new NOR game and load its save |
| NOR | X | Start the NOR game |

Use the current fork's displayed controls if they differ. Before restoring a game file, commit pending SRAM first, retain both existing and incoming files outside the card, replace the exact selected-slot file with power off, and verify a recognizable checkpoint. The original readme warns that it reloads a save into SRAM on **every** launch, including the same game. [Original controls/warnings][X1].

Rudolph explicitly warns that ExpLoader and `3in1_ExpPack_Tool` have different SRAM save methods. Switching between them without a backup can lose the pending game's association. Merely recognizing the same hardware does not make their metadata compatible. [Original compatibility warning][X1].

<a id="16650"></a>
## [16650] Expansion modes and return to menu

Original 0.57 3in1 expansion mode selects rumble low/medium/high or browser RAM and returns to a compatible Slot-1 menu. That return depends on host support and reset files; it is not a universal hotkey available from any running GBA game. A host menu can reinitialize expansion hardware and undo the selected mode. [Original reset section][X1].

The maintained fork changes the reset-file search: it first looks for a root `.nds` named for the DLDI IO type, then documented host-specific names, then `boot.nds`; its readme says the rumble menu is unavailable when no suitable target exists. Do not copy the original `SoftReset.*` recipe indiscriminately to the maintained fork. [Maintained reset documentation][X2].

<a id="16651"></a>
## [16651] Limits and unresolved questions

No universal manager/PCB/game/link matrix was hardware-tested for this guide. The 3in1 lacks RTC; a battery retaining SRAM is not a clock. Its physical 16 MiB PSRAM and original manager's stated 16000 KB limit are distinct, and extra Plus NOR capacity does not imply special retail bank switching. Full manager changes and battery replacement require a pending-SRAM backup. [PCB guide][X11], [original limits][X1].

**Original-language discrepancy:** the English 0.57 readme broadly says 128 KB SRAM expansions cannot handle FLASH1M saves. The Japanese 0.57 readme instead records DSTT GBA&EXPLORER 2IN1 FLASH1M support added in 0.55 through external `EXP128K.dat` metadata, while still describing M3/G6 FLASH1M patching as unfinished. Do not turn the English restriction into a universal unsupported claim, or assume every named device follows the same layout. The Japanese capacity text also contains inconsistent bit/byte labels; no new physical density is derived from it. [English text][X1], [original archive, Japanese Notes and 0.55 history][X13].

Original 0.58b source recovery, physical capacity of every board and format equivalence among every fork remain unresolved. The original author's 0.58b ZIP was not retrieved in this pass, so its exact member/build identity is unverified even though the dated author announcement was recovered. [Source provenance][X2], [original announcement][X12].

<a id="16652"></a>
## [16652] Sources and checked date

Checked **2026-12-30**, retaining the earlier December 29 documentary work. Primary author documentation, actual INI, maintained README and the preserved original 0.57 source ZIP were read at immutable commit `99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf`. The ZIP's English readme exactly matches the separately stored repository copy; Japanese and converter readmes were also read. The archived original 0.58b author post and primary maintained release metadata were inspected separately. The GameBrew catalog supplies attributed secondary dates, not authentication of every download. No executable, converter, game, updater or cartridge was run. The [research log](../Research/DS_GB_Research_Log.md#16530) records the finite original-archive access limit.

Credits: Rudolph for the original manager; **takeru** for the English readme translation and **tekito** for its translation base; ArcheyChen for preserving the author-supplied source/correspondence; ApacheThunder, cory1492, stl25 and devkitPro/WinterMute for the separately attributed maintained work. These documentary credits do not replace component-specific licensing notices.

[X1]: https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/GBA_ExpLoader/Readme_EN_UTF-16.txt "Original Rudolph README"
[X2]: https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/README.md "Maintained fork and original-source provenance"
[X3]: https://github.com/ApacheThunder/GBA-Exploader "Maintained repository and releases"
[X4]: https://gbatemp.net/threads/gba-exploader-v0-58b-released.124412/ "Original 0.58b release thread"
[X5]: https://www.gamebrew.org/wiki/GBA_exploader "Version catalog"
[X6]: https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/GBA_ExpLoader/GBA_ExpLoader.ini "Supplied INI"
[X7]: http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm "Official PC-tool listing"
[X8]: http://web.archive.org/web/20111203164427/http://www.ezflash.cn/zip/3in1tool.zip "Actual official PC-tool archive"
[X9]: https://wiki.bibanon.org/EZ_Flash/V "Version-scoped integrated family guide"
[X10]: http://web.archive.org/web/20070219073101/http://www.ezflash.cn:80/en/article.asp?id=45 "Official 3in1 launch specification"
[X11]: https://gbatemp.net/threads/how-to-tell-which-version-of-the-3in1-you-have.130659/ "Board identification and explicit RTC limitation"

[X12]: http://web.archive.org/web/20081222103923id_/http://kotei.blog.so-net.ne.jp:80/2008-12-21 "Original Rudolph 0.58b author post, publication date and tentative Plus scope"
[X13]: https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/GBA_ExpLoader_57.zip "Preserved original 0.57 source archive; both-language and converter readmes inspected"
[X14]: https://github.com/ApacheThunder/GBA-Exploader/releases/tag/0.67 "Primary 0.67 release timestamp and single NDS asset"
[X15]: https://github.com/ApacheThunder/GBA-Exploader/releases/tag/0.60 "Maintained Plus NOR restoration and tester attribution"
[X16]: https://github.com/ApacheThunder/GBA-Exploader/releases/tag/0.64 "Maintained Plus X-after-write launch fix and tester limits"
