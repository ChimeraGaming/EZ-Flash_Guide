<a id="21100"></a>
# [21100] EZ-FLASH Parallel

<!-- banner:start -->
```text
+------------------------------------------------------------------+
|                         E Z - F L A S H                          |
|                                                                  |
|  ____       _      ____       _      _      _      ____   _      |
| |  _ \     / \    |  _ \     / \    | |    | |    | ___| | |     |
| | |_) |   / _ \   | |_) |   / _ \   | |    | |    | |_   | |     |
| |  __/   / ___ \  |  _ <   / ___ \  | |__  | |__  | |__  | |__   |
| |_|     /_/   \_\ |_| \_\ /_/   \_\ |____| |____| |____| |____|  |
|                                                                  |
|                        EZ-FLASH PARALLEL                         |
|                     MODEL REFERENCE [21100]                      |
+------------------------------------------------------------------+
```
<!-- banner:end -->

Applicable models: EZ-FLASH Parallel; revisions are distinguished below.

**Use the corroborated 1.06 kernel for ordinary play:** older releases have a documented game-triggered flash-corruption failure. Read [known issues](#21140) before launching an existing card. [Technical entry][P2].

[Return to Index](../../README.md) | [Model Directory](../README.md) | [Previous Section](../GB/2019_EZ-Flash_Junior.md) | [Next Section](../GBA_NDS/2007_EZ-Flash_3in1.md)

Evidence terms are used literally: **Officially Documented** identifies manufacturer material; **Independently Verified** identifies documented independent testing with its scope stated; **Community Reported** is a report with limited confirmation; **Unverified** needs stronger evidence; **Unknown** means the reviewed sources did not settle the point; **Not Applicable** explains a category that does not apply. No hardware testing was performed for this guide.

Page contents:

- [21101] [Overview](#21101)
- [21102] [Product History](#21102)
- [21103] [Release Date](#21103)
- [21104] [Hardware Revisions](#21104)
- [21105] [Cartridge Identification](#21105)
- [21106] [PCB Identification](#21106)
- [21107] [Supported Consoles](#21107)
- [21108] [Supported Game Systems](#21108)
- [21109] [Technical Specifications](#21109)
- [21110] [Hardware Components](#21110)
- [21111] [Memory Specifications](#21111)
- [21112] [Storage Compatibility](#21112)
- [21113] [Battery Information](#21113)
- [21114] [Power Consumption](#21114)
- [21115] [Real-Time Clock](#21115)
- [21116] [Firmware History](#21116)
- [21117] [Kernel History](#21117)
- [21118] [Official Downloads](#21118)
- [21119] [Required Software](#21119)
- [21120] [Initial Setup](#21120)
- [21121] [Firmware Installation](#21121)
- [21122] [Firmware Recovery](#21122)
- [21123] [Directory Structure](#21123)
- [21124] [Installing Games](#21124)
- [21125] [Launching Games](#21125)
- [21126] [Save Management](#21126)
- [21127] [Save File Formats](#21127)
- [21128] [Save Backup and Restoration](#21128)
- [21129] [Cheat Support](#21129)
- [21130] [Theme Support](#21130)
- [21131] [Thumbnail Support](#21131)
- [21132] [Save State Support](#21132)
- [21133] [Soft Reset Support](#21133)
- [21134] [Sleep Mode Support](#21134)
- [21135] [Rumble Support](#21135)
- [21136] [Link and Multiplayer Compatibility](#21136)
- [21137] [Emulation Support](#21137)
- [21138] [Homebrew Compatibility](#21138)
- [21139] [Additional Features](#21139)
- [21140] [Known Issues](#21140)
- [21141] [Limitations](#21141)
- [21142] [Troubleshooting](#21142)
- [21143] [Hardware Repairs](#21143)
- [21144] [Frequently Asked Questions](#21144)
- [21145] [Related Guides](#21145)
- [21146] [Sources](#21146)
- [21147] [Last Verified Date](#21147)

<a id="21101"></a>
## [21101] Overview

Parallel is a Slot-1 Nintendo DS flash cartridge. It plays DS-mode software on DS-family and compatible 3DS-family systems. It is not a dual-slot DS/GBA cartridge, and it has no GBA connector. [Manual][P1], [technical entry][P2].

<a id="21102"></a>
## [21102] Product History

Parallel returned EZ-FLASH to DS Slot-1 hardware after the V/Vi generation. It uses a Wood-derived kernel maintained separately for this cartridge. Early community testing found substantial compatibility and microSD-performance limitations, so historical marketing promises should be separated from tested behavior. [Release coverage][P6], [testing][P3].

<a id="21103"></a>
## [21103] Release Date

The retained `2023_` filename preserves the old public path; it is not proof of a 2023 retail launch. A contemporary independent account dates release to January 22, 2024 without specifying a region for that day; separate availability reports are visible by February. The archived English product page has publication metadata **2024-03-04**, and the English manual/kernel were captured that day. Its product photo was uploaded under a November 2023 URL, which dates the asset path, not first sale. Exact manufacturer first-sale day remains unresolved. [Contemporary account][P8], [availability][P7], [archived English product page][P9].

<a id="21104"></a>
## [21104] Hardware Revisions

**Unknown:** a complete manufacturer hardware-revision matrix. The transparent shell exposes the board, but shell or label color cannot establish a new electrical revision. Kernel version 1.06 changes behavior and is not itself a new hardware model. Record component/PCB markings, kernel and console together when reporting a problem. [Technical entry][P2].

<a id="21105"></a>
## [21105] Cartridge Identification

Identify the Slot-1-sized EZ-FLASH Parallel cartridge and its visible board. Confirm the menu uses Parallel files, not an arbitrary R4 distribution. A DS menu icon can be an identification/boot image and should not be treated as the cartridge's actual product name. [Manual][P1], [illustrated review][P4].

<a id="21106"></a>
## [21106] PCB Identification

Compare both sides and full component markings. An independent photographed board identifies Gowin `GW1N-LV9` logic and Puya `P25Q32SH` serial flash. That board identification does not establish that every future batch uses the same components or that every reported lid-sleep problem has the same cause. No complete manufacturer revision register was recovered. [Photographed independent hardware review][P12].

The review’s original component-face JPEG was independently inspected: U1 visibly reads `GW1N-LV9` and `QN48C6/I5` through the fitted transparent shell. This is a through-shell view, not a bare-board teardown. The eight-pin U2 text remains too faint and sideways for a reliable complete pixel transcription here; `P25Q32SH` stays separately attributed to the reviewer. No full BOM or production-wide revision follows. [Original component image][P17].

A separate **uncovered component-face photograph** from NDS Flashcart Index now supplies direct pixel verification: U1 reads `GW1N-LV9` / `QN48C6/I5`, and U2 reads **PUYA / `P25Q32SH`**. Two reviewers independently read the unchanged original. Puya identifies that exact component as **32 Mbit serial NOR flash**, equivalent to **4 MiB nominal chip density**. This is not 4 MiB of RAM, microSD/game storage or a GBA NOR library, and it does not establish every Parallel batch's BOM. The earlier through-shell U2 limitation remains specific to that earlier image. The new photograph is licensed CC BY-NC-SA 4.0 by the publisher; Kei/coderkei added it to the source repository in March 2025, without establishing its camera date or photographer. [Original uncovered photograph][P19], [publisher disclosure][P20], [Puya product page][P21], [component datasheet cover][P22].

A separate original image from **Apache Thunder** shows an uncovered **owner-modified** Parallel board with a conspicuous jumper wire. Its complete IC markings are unreadable; component identities are not transferred from the review sample. The image is an altered-board reference, not a factory wiring diagram or a universal sleep diagnosis/repair recipe. [Original modified-board source][P18], [source image records](../../Resources/Research/Claims/ds_gb_images.json).

<a id="21107"></a>
## [21107] Supported Consoles

DS and DS Lite; DSi/DSi XL; 3DS/2DS-family systems in **DS mode**. Console compatibility is distinct from game compatibility and should be checked on the installed kernel/system version. There is no GBA cartridge connection and no 3DS game execution. [Manual][P1], [platform entries][P2].

<a id="21108"></a>
## [21108] Supported Game Systems

Native platform: Nintendo DS `.nds` software running in DS mode. DSi-enhanced features, DSi-exclusive software and `.3ds` games are not implied by booting on those consoles. GB/GBC/NES/GBA use, where possible through homebrew, is software emulation or a separate Slot-2 workflow, not native Parallel hardware support. [Technical entry][P2], [manual][P1].

<a id="21109"></a>
## [21109] Technical Specifications

| Item | Evidence |
| --- | --- |
| Host slot | DS Slot-1; DS mode on later supported consoles |
| Logic on reviewed board | Gowin `GW1N-LV9` |
| Boot flash on reviewed board | Puya `P25Q32SH`, reported 32 Mbit = 4 MB |
| Kernel | EZ-FLASH Wood-derived distribution |
| Official card baseline | 4-32 GB microSDHC, FAT32, **32 KB allocation units** |
| Extracted kernel | `EZDS.DAT` plus `__ezds/` |

The manual supplies the formatting requirement; the chip inventory is independent and board-specific. No standardized total-power table was established. [Official manual pages 1-2][P10], [hardware review][P12].

<a id="21110"></a>
## [21110] Hardware Components

The reviewed black PCB has a Gowin `GW1N-LV9` FPGA and Puya `P25Q32SH` boot flash. MicroSD stores games and ordinary saves; onboard flash serves a different role and was the component affected by reported older-kernel corruption. There is no documented internal GBA game-loading RAM/NOR subsystem equivalent to Omega. [Board review][P12], [flash-corruption account][P2].

<a id="21111"></a>
## [21111] Memory Specifications

The independent hardware review identifies **32 Mbit = 4 MB serial boot flash** on its inspected board. That is not 4 MB of RAM, not an ordinary game-save allocation and not a GBA NOR library. Exact working-memory mapping and component substitutions across all production remain unknown. A title that corrupts boot flash can stop cartridge detection even when the SD files are intact. [Part identification][P12], [documented failure][P2].

<a id="21112"></a>
## [21112] Storage Compatibility

The original manufacturer manual specifies **4-32 GB microSDHC, FAT32, 32 KB allocation units**. It excludes the ordinary use of larger SDXC/exFAT cards in that documented setup. Larger FAT32 cards are community-reported experiments outside the official baseline. Back up before formatting, and do not apply Junior's affected-FW6 cluster workaround to Parallel: their requirements differ. [Visually reviewed manual page 1][P10], [community tests][P3].

<a id="21113"></a>
## [21113] Battery Information

**Not Applicable:** no user coin-cell save/RTC maintenance is documented for Parallel. DS saves are files on microSD. Do not use Junior or 3in1 battery instructions on this cartridge. A separate Slot-2 expansion can have its own battery and save retention requirements. [Manual][P1], [Slot-2 observations][P4].

<a id="21114"></a>
## [21114] Power Consumption

**Unknown:** a comparable measured power table. The advertised power-saving design does not establish that Parallel is the most efficient DS cartridge. The old guide's minimum-power claim lacked comparative measurements and has been withdrawn. [Advertised features][P7], [independent test context][P3].

<a id="21115"></a>
## [21115] Real-Time Clock

**Not Applicable as a separate user-set cartridge RTC:** DS games normally use the console's time facilities. No Parallel battery-backed clock equivalent to Junior/Omega is documented. When time is wrong in a DS game, first inspect the console clock and game-specific handling. [Manual feature scope][P1].

<a id="21116"></a>
## [21116] Firmware History

The public packages reviewed are labeled kernel releases. Do not invent an independent firmware version number from `EZDS.DAT`. The independent index documents that kernel 1.06 write-protects onboard flash; treat it as having an internal effect, even though normal installation is a card-file replacement. Downgrade and boot-mod behavior are not equivalent to ordinary kernel replacement. [Technical entry][P2].

<a id="21117"></a>
## [21117] Kernel History

| Kernel | Manufacturer evidence |
| --- | --- |
| 1.02 | Listed March 4, 2024; official note acknowledges in-game lid suspend did not work |
| 1.03 | Listed March 15; multiple title-patching fixes |
| 1.04 | Listed March 25; further compatibility fixes |
| 1.05 | Listed April 23; further compatibility fixes; still affected by reported Casper failure |
| 1.06 | April 25-named package, listed by May 2; manufacturer marks it a required upgrade |

These are dated package names and archive observation bounds, not proof of the exact hour/day each version was first public. Actual manufacturer-host captures of March 3/15/22 and April 25 ZIP packages were retrieved and their manifests/configuration read, without execution. The April 17-named 1.05 package capture could not be replayed despite an index record. Independent technical reporting explains the Casper fix and flash-write protection; the official brief changelog does not supply that causal detail. [Official May listing][P11], [March listing][P13], [technical index][P2].

<a id="21118"></a>
## [21118] Official Downloads

The current [manufacturer download page](https://www.ezflash.cn/download/) still lists kernel **1.06** as a required upgrade. The parent agent followed its visible `ezpkernelen20240425.zip` link through an ordinary browser source tab; this agent inspected the resulting ZIP. It is **byte-for-byte identical** to the actual May 2, 2024 archived manufacturer copy.

ZIP: 5444608 bytes, SHA256 `11bad69185f4ee56c0d849f15e658c57d5061157620c8742c2feae3268c8449c`.

The actual root member is `EZDS.dat` (manual: `EZDS.DAT`), 392256 bytes, SHA1 `98eabad4db5ecd591ca491ea7c412c3e2f788dd3`. Keep the complete `__ezds/` directory. Its stock configuration sets `.nds.sav` and leaves soft reset disabled. No kernel was run. [Current package][P15], [archived original][P14], [fingerprints/access method](../../Resources/Research/Claims/ds_gb_packages.json).

The manufacturer-linked Chinese public directory separately lists **`ezpkernel20240425.zip`**, **`ezpkernel20240417.zip`** and **`更新履历.txt`**. Those names differ from the English **`ezpkernelen...zip`** packages inspected here. The December 30 browser audit read the directory only; it did not download or compare these cloud payloads. The visible April17 entry therefore does not resolve the earlier failed English archive replay or prove binary equivalence. [Observed public folder][P16], [listing/access receipt](../../Resources/Research/Claims/official_download_listings.json).

<a id="21119"></a>
## [21119] Required Software

A card reader, FAT32-formatted microSD and the complete Parallel kernel package are required. Do not substitute Wood files from a different cartridge because the interface looks similar. Optional DS homebrew may need compatible DLDI access, and a separate Slot-2 manager is a separate application. [Manual][P1], [independent testing][P3].

<a id="21120"></a>
## [21120] Initial Setup

1. Back up the whole existing card, including all saves and settings.
2. Format a known-good 4-32 GB microSDHC card as FAT32 with **32 KB allocation units**, as specified by the manual.
3. Obtain the complete Parallel kernel; 1.06 is the latest manufacturer listing recovered in this review.
4. Put `EZDS.DAT` and the entire `__ezds/` directory directly at root.
5. Add one known-good `.nds` test file outside the kernel directory, safely eject and insert with power off.
6. Start the cartridge from the console menu. Use A to open folders/launch; left/right pages through the file list.
7. Test saving, powering off and reloading before adding a large library. Record the configured extension/slot.

A file browser and a verified save/reload establish useful initial success. Keep known incompatible diagnostics away from the card. [Manual pages 1-4][P10], [1.06 package][P14], [specific incompatible software][P2].

<a id="21121"></a>
## [21121] Firmware Installation

Back up game saves and settings, then replace the complete Parallel kernel files with a matched release. Preserve your backup so customized settings and skins can be restored selectively. Do not interrupt boot-time activity after installing 1.06, because it has a documented onboard-flash protection effect. This is not the GBA `hold R` update procedure, and there is no `PARALLEL.BIN` step. [Manual][P1], [1.06 internal effect][P2].

<a id="21122"></a>
## [21122] Firmware Recovery

If the console still launches the cartridge but files fail, test a spare FAT32 card with a clean complete Parallel package. If the console no longer detects/boots the cartridge after affected software ran, card-file replacement alone may not repair onboard flash. No universal manufacturer-supported unbrick procedure was verified. Preserve the failing card, version and circumstances; consult manufacturer support or a qualified repairer rather than attempting unverified hot-swap instructions. [Documented flash-corruption failure][P2].

<a id="21123"></a>
## [21123] Directory Structure

```text
/
  EZDS.DAT
  __ezds/
    globalsettings.ini
    cheats/
      usrcheat.dat
    ui/
      ezflash/
  NDS/
    Example.nds
    Example.nds.sav
```

The recovered stock 1.06 configuration explicitly sets `saveext = .nds.sav`; a user can change naming/slots. Confirm settings before restoration. `__ezds` is the official folder, even where a generic index sentence says `__rpg`. Copy the whole matched package, not only its kernel binary. [Official package manifest/configuration][P14], [manual][P10].

<a id="21124"></a>
## [21124] Installing Games

Copy uncompressed `.nds` files outside the kernel directory. Use small folders for an initial test, preserve original files before patching, and match any patch/cheat to the exact game revision. Compressed archives and 3DS images are not ordinary DS launch files. [Manual][P1].

<a id="21125"></a>
## [21125] Launching Games

In the browser use A to open a folder or launch its selected file; up/down scroll and left/right changes page. Y opens game properties. START opens settings, L/R changes its pages, A confirms and B cancels. If a game fails, compare with cheats/reset disabled and a clean file. A single-title failure is not sufficient to diagnose a defective board. [Manual pages 2-6][P10], [title tests][P3].

<a id="21126"></a>
## [21126] Save Management

Ordinary DS save access is redirected to a save file on microSD. Wait until the game's save message/animation finishes before powering off; no universal extra waiting interval was verified. There is no Junior-style battery-backed pending-save backup stage for ordinary DS files. A connected 3in1 is different: its SRAM must be backed up by the selected manager. [Save behavior review][P4], [manual][P1].

<a id="21127"></a>
## [21127] Save File Formats

Wood-style raw game save files, with extension and save-slot options controlled by the kernel. Different games need different payload sizes. Save slots and real-time save states are different features. Record the currently selected slot before concluding a save vanished. Preserve any emulator headers/RTC trailers until a documented conversion is identified. [Menu/save-slot review][P4].

**Community Reported:** the illustrated review reports that the menu's `Copy Slot` operation corrupted its destination save. That report is not a universal hardware defect. Prefer copying backed-up files on a computer until the installed version's slot-copy behavior is verified with expendable test saves. [Reported behavior][P4].

<a id="21128"></a>
## [21128] Save Backup and Restoration

Finish the game's save operation, power off and copy all save-slot files beside the game into a dated computer backup. Also copy kernel settings if they identify the selected slot/extension. To restore, back up the current card file first, replace only the correctly named game/slot file with power off, then verify a recognizable save point. Do not overwrite every slot with one uncertain file. [Save-slot operation][P4].

<a id="21129"></a>
## [21129] Cheat Support

The manufacturer manual documents Wood-format `usrcheat.dat` in `__ezds/cheats/`. Back up the existing database before replacing it, then enable a small compatible code set for the exact game identifier. Failed cheat matching is not fixed by renaming the ROM alone. Keep a clean save before testing codes that modify inventory, story flags or time. [Manual cheat section][P1].

<a id="21130"></a>
## [21130] Theme Support

Community Wood-compatible skins are documented. The manual places extracted interfaces below `__ezds/ui/` and describes selecting the interface in settings. Keep each theme's own files together; an Omega `.skn` or GBA theme binary is not a Parallel skin. Restore the original UI folder if a theme prevents usable navigation. [Manual theme section][P1].

<a id="21131"></a>
## [21131] Thumbnail Support

DS header icons and skin graphics are supported interface elements. A separate Omega-style screenshot thumbnail database is **not documented**. No general per-ROM box-art format was verified for the reviewed stock kernel. [Manual interface sections][P1].

<a id="21132"></a>
## [21132] Save State Support

**Unsupported in the reviewed standard feature set.** Multiple ordinary save slots do not capture a running game state. Do not copy emulator state files into a DS save slot. [Contemporary software analysis][P8], [save-slot review][P4].

<a id="21133"></a>
## [21133] Soft Reset Support

Enable **Reset in Game** under the settings patches page and confirm with A. The original manual gives **L+R+A+B+Down** as the return-to-menu combination. Save in-game first. The manufacturer acknowledges a small chance of a white screen when rerunning a game after reset and recommends a power restart in that case; disable the reset patch when diagnosing title-specific failures. [Manual page 8, visually inspected][P10].

<a id="21134"></a>
## [21134] Sleep Mode Support

**Officially acknowledged limitation:** the March 4 manufacturer download page states that closing the lid to suspend during a game did not work and was being investigated. That note remains attached to the old 1.02 history in the May page; it is not proof that every later build and board was retested. Independent tests/index still report unreliable/nonfunctional sleep. Save and shut down deliberately before a long break. A hardware cause remains a hypothesis, not a confirmed universal diagnosis. [Original official note][P13], [later history][P11], [independent entry][P2], [tests][P3].

<a id="21135"></a>
## [21135] Rumble Support

**Not Applicable to internal hardware:** Parallel has no built-in rumble pack. DS rumble needs a compatible separate Slot-2 device on DS/DS Lite and software that initializes it. DSi/3DS have no Slot-2. [Slot-2 functions observed][P4].

<a id="21136"></a>
## [21136] Link and Multiplayer Compatibility

DS wireless and Download Play compatibility are title/kernel dependent; no complete current matrix was verified. GBA link cables do not connect to the Slot-1 cartridge. For DS-to-GBA game interactions, a separately compatible Slot-2 cartridge/loader is required on DS/DS Lite. Back up both games before a one-time transfer. [Compatibility test scope][P3], [Slot-2 menu functions][P4].

<a id="21137"></a>
## [21137] Emulation Support

GB/GBC/NES and some GBA use can be attempted through separate DS homebrew, subject to the emulator's limitations and Parallel's storage interface. It is not native support and must not be listed as equivalent to a GBA Slot-2 cartridge. A universal emulator compatibility list remains **Unknown**. [Homebrew tests][P3].

<a id="21138"></a>
## [21138] Homebrew Compatibility

DS homebrew compatibility varies. Test ordinary storage access with a simple known build before diagnosing a complex emulator. The independent index warns that `Aging Card NTR` can corrupt onboard flash even with 1.06; do not use it as a casual diagnostic. This is a specific identified incompatible program, not a claim that all homebrew is unsafe. [Technical entry][P2], [tests][P3].

<a id="21139"></a>
## [21139] Additional Features

The kernel offers file browsing, cheats, skins and multiple ordinary save slots. Some review menus expose separate Slot-2 management. The advertised separate 3DS boot/recovery capability is outside this game-loading guide; it is not 3DS game support and does not establish a save-recovery function. [Menu review][P4], [translated features][P7].

<a id="21140"></a>
## [21140] Known Issues

| Issue | Evidence and response |
| --- | --- |
| `Casper's Scare School: Spooky Sports Day` on 1.05 or earlier | Documented onboard-flash corruption risk; use 1.06 for ordinary use |
| `Aging Card NTR` | Independent index warns it remains incompatible |
| Lid sleep | Independently documented nonfunctional/unstable behavior |
| Slow card access/title failures | Community testing; investigate exact title/card/kernel rather than universalizing |
| `Copy Slot` destination damaged | Community report in the illustrated review; preserve every slot and prefer computer backups |

[Technical entry][P2], [testing][P3]. The 1.06 ordinary-use recommendation takes precedence over the index's separate modding preference for 1.05.

<a id="21141"></a>
## [21141] Limitations

No native GBA/3DS execution, save states, internal rumble or Slot-2 connector. FAT32 is required; exFAT is not documented. Sleep and storage-performance shortcomings are documented. Later kernel files cannot be assumed to cure every hardware or title-specific problem. [Manual][P1], [independent entry][P2].

<a id="21142"></a>
## [21142] Troubleshooting

| Symptom | Reversible diagnosis |
| --- | --- |
| No file browser | Check root `EZDS.DAT` and complete `__ezds`, then a spare FAT32 card |
| Save appears missing | Copy every save file; inspect selected slot and extension |
| One game freezes | Disable cheats/reset; compare exact game revision and known compatibility reports |
| Fails after closing lid | Check documented sleep limitation |
| Cartridge no longer detected after a listed incompatible program | Preserve evidence; seek repair/support rather than repeated unrelated firmware |

[Manual][P1], [save menu][P4], [documented failures][P2].

<a id="21143"></a>
## [21143] Hardware Repairs

Clean dry contacts and verify shell alignment with power off before considering board work. No universal repair for flash corruption or sleep behavior was verified. Replacing or programming onboard components requires exact board/part identification and a validated backup, which this guide does not supply. Avoid converting a software symptom into an unsupported recommendation to replace the FPGA. [Hardware-failure scope][P2].

<a id="21144"></a>
## [21144] Frequently Asked Questions

**Is it a DS/GBA combo cartridge?** No. It occupies Slot-1 only.

**What replaces `PARALLEL.BIN`?** The complete kernel consists of `EZDS.DAT` and `__ezds/`.

**Are four save slots save states?** No, they are alternate ordinary game saves.

**Can I assume sleep works after updating?** No; the cited limitation remains relevant. [Manual][P1], [save menu][P4], [technical entry][P2].

<a id="21145"></a>
## [21145] Related Guides

[Visual reference photographs](../../Resources/Images/GB_DS.md#1594).

[Setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [cheats](../../Tutorials/Cheats.md), [themes](../../Tutorials/Creating_Themes.md), [3in1 expansion](../GBA_NDS/2007_EZ-Flash_3in1.md), [troubleshooting](../../Troubleshooting/README.md).

<a id="21146"></a>
## [21146] Sources

- [Manufacturer original English manual, archived PDF][P10]: nine pages; text extracted and pages 1/8 visually inspected
- [Archived manufacturer product page][P9] and [March][P13]/[May][P11] download listings
- [Actual archived 1.06 manufacturer package][P14]: ZIP manifest/default configuration inspected; no executable run
- [NDS Flashcart Index technical entry][P2] and [independent compatibility testing][P3]
- [GBASP operation/save-slot review][P4] and [photographed hardware review][P12]
- [Original through-shell component image][P17] and [Apache Thunder’s original owner-modified board post][P18]: inspected pixels, distinct sample contexts and unknown reuse rights
- [Uncovered Parallel component photograph][P19], [publisher image-reuse disclosure][P20] and [exact Puya P25Q32SH component reference][P21]/[datasheet cover][P22]: literal fitted-part reading and nominal component density, not SD or GBA-game capacity
- [Retailer version listing][P5], [release coverage][P6], [China availability][P7] and [contemporary release account][P8]

The earlier review used indexed manual excerpts; this pass recovered the actual original PDF through its indexed archive snapshot. Official formatting, paths and reset controls now follow that document. A later ordinary parent-browser visit also retrieved the live 1.06 ZIP, confirmed byte-identical to the actual archived original. Independent reports supply the Casper causal explanation and current compatibility concerns. No cartridge was tested for this guide. See the [claim ledger](../../Resources/Research/Claims/ds_gb.json) and [research log](../../Resources/Research/DS_GB_Research_Log.md). Credits: EZ-FLASH, flashcarts.net contributors, GBASP and the named original reviewers/testers.

<a id="21147"></a>
## [21147] Last Verified Date

2027-01-01 for the independently read uncovered Parallel photograph, publisher reuse license and exact Puya component reference; the public-folder and earlier component-image checks retain their December 30 dates, and earlier package/manual checks retain their December 29 dates. Unresolved: exact first retail day, complete revision map, working-memory map, comparable power measurements, exhaustive title/link results and a validated manufacturer unbrick procedure. Manual controls and recovered ZIP contents were reviewed directly; that is not a hardware compatibility test.

[P1]: https://www.ezflash.cn/zip/EZP_E.pdf "Manufacturer Parallel manual"
[P2]: https://nds.flashcarts.net/card/ezflash-parallel "NDS Flashcart Index Parallel technical entry"
[P3]: https://gbatemp.net/threads/testing-the-new-ez-flash-parallel.653423/ "Independent Parallel testing thread"
[P4]: https://gbasp.ru/ezflashparallel-en.html "GBASP Parallel setup and function review"
[P5]: https://www.ezflashomega.com/pages/EZ-Flash-Parallel.html "Retailer Parallel kernel listing"
[P6]: https://retrorgb.com/a-new-flash-cart-for-the-nintendo-ds.html "Contemporary release coverage"
[P7]: https://www.reddit.com/r/flashcarts/comments/1ahs8bd/ "Contemporary China availability and translated official features"
[P8]: https://www.lifehacker101.net/homebrew/ez-flash-parallel-and-gpl/ "January 2024 release-date account and software licensing discussion"

[P9]: http://web.archive.org/web/20240306135104/https://www.ezflash.cn/product/ez-flash-parallel/ "Archived official Parallel product page"
[P10]: http://web.archive.org/web/20240304081433/https://www.ezflash.cn/zip/EZP_E.pdf "Original nine-page Parallel manual"
[P11]: http://web.archive.org/web/20240502132810/https://www.ezflash.cn/download/ "Official Parallel 1.06 listing"
[P12]: https://www.beyondconsoles.tk/2024/03/ez-flash-parallel-review-ezflashcn.html.html "Photographed Parallel board review"
[P13]: http://web.archive.org/web/20240304081419/https://www.ezflash.cn/download/ "Official initial Parallel kernel and sleep limitation"
[P14]: http://web.archive.org/web/20240502132524/https://www.ezflash.cn/zip/ezpkernelen20240425.zip "Original manufacturer Parallel 1.06 ZIP"

[P15]: https://www.ezflash.cn/zip/ezpkernelen20240425.zip "Current official Parallel1.06 ZIP"

[P16]: https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=59756434&fk=05c614 "Manufacturer-linked Chinese public Parallel folder, observed December 30"

[P17]: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhyjNNMdEdRVMlQf534LCWVfedxsOGd_veoCMU5fRHAvoPa5Ad6ij4RvqAAqwNjz0NPxVDunGrI6pD56LSTDSlMCQh8h8kxR0SPKNYsgwcvQuSPsTLgm-C_58QgyVuXqTo_PJ2eT8zu_Jn6iPkQ96PXFph_XTus0QqubLwqC72RexUw9ZnxFuQDCHvzd4J7/s1688/20240322_210239(1).jpg "Original linked Parallel component image through fitted shell; GW1N-LV9 and QN48C6/I5 visibly read"
[P18]: https://gbatemp.net/threads/fixing-ezflash-parallels-sleep-issues-once-and-for-all.678871/ "Apache Thunder original post 1, January 14, 2026 at 05:49:25 UTC; owner-modified Parallel board image"

[P19]: https://nds.flashcarts.net/assets/images/cards/ezflash-parallel/front_pcb.jpg "NDS Flashcart Index original uncovered Parallel component face; GW1N-LV9 and P25Q32SH visibly read"
[P20]: https://nds.flashcarts.net/license.html "Publisher License Disclosure; work licensed CC BY-NC-SA 4.0, with site-engine GPL separately stated"
[P21]: https://www.puyasemi.com/en/h_series653/3177.html "Puya exact P25Q32SH SPI NOR Flash product page, Density 32Mb"
[P22]: https://www.puyasemi.com/download_path/%E6%95%B0%E6%8D%AE%E6%89%8B%E5%86%8C/Flash/P25Q32SH_Datasheet_V2.0.pdf "Exact P25Q32SH datasheet cover: 32M-bit Serial Multi I/O Flash Memory; component nominal density only"
