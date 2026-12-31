<a id="20500"></a>
# [20500] EZ-Flash Reform

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|         ____    ____   ____    ___    ____    __  __         |
|        |  _ \  | ___| | ___|  / _ \  |  _ \  |  \/  |        |
|        | |_) | | |_   | |_   | | | | | |_) | | |\/| |        |
|        |  _ <  | |__  |  _|  | |_| | |  _ <  | |  | |        |
|        |_| \_\ |____| |_|     \___/  |_| \_\ |_|  |_|        |
|                                                              |
|                       EZ-FLASH REFORM                        |
|                   MODEL REFERENCE [20500]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable Models: EZ-Flash Reform; only the revisions identified below.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash IV](2005_EZ-Flash_IV.md) | [Next Section: EZ-Flash IV Lite](2006_EZ-Flash_IV_Lite.md)

Each category is evaluated separately. **Unknown** means no reliable value was located; **Unverified** means a claim or compatibility question remains unresolved. No hardware testing was performed for this guide.

Page contents:

- [20501] [Overview](#20501)
- [20502] [Product History](#20502)
- [20503] [Release Date](#20503)
- [20504] [Hardware Revisions](#20504)
- [20505] [Cartridge Identification](#20505)
- [20506] [PCB Identification](#20506)
- [20507] [Supported Consoles](#20507)
- [20508] [Supported Game Systems](#20508)
- [20509] [Technical Specifications](#20509)
- [20510] [Hardware Components](#20510)
- [20511] [Memory Specifications](#20511)
- [20512] [Storage Compatibility](#20512)
- [20513] [Battery Information](#20513)
- [20514] [Power Consumption](#20514)
- [20515] [Real-Time Clock](#20515)
- [20516] [Firmware History](#20516)
- [20517] [Kernel History](#20517)
- [20518] [Official Downloads](#20518)
- [20519] [Required Software](#20519)
- [20520] [Initial Setup](#20520)
- [20521] [Firmware Installation](#20521)
- [20522] [Firmware Recovery](#20522)
- [20523] [Directory Structure](#20523)
- [20524] [Installing Games](#20524)
- [20525] [Launching Games](#20525)
- [20526] [Save Management](#20526)
- [20527] [Save File Formats](#20527)
- [20528] [Save Backup and Restoration](#20528)
- [20529] [Cheat Support](#20529)
- [20530] [Theme Support](#20530)
- [20531] [Thumbnail Support](#20531)
- [20532] [Save State Support](#20532)
- [20533] [Soft Reset Support](#20533)
- [20534] [Sleep Mode Support](#20534)
- [20535] [Rumble Support](#20535)
- [20536] [Link and Multiplayer Compatibility](#20536)
- [20537] [Emulation Support](#20537)
- [20538] [Homebrew Compatibility](#20538)
- [20539] [Additional Features](#20539)
- [20540] [Known Issues](#20540)
- [20541] [Limitations](#20541)
- [20542] [Troubleshooting](#20542)
- [20543] [Hardware Repairs](#20543)
- [20544] [Frequently Asked Questions](#20544)
- [20545] [Related Guides](#20545)
- [20546] [Sources](#20546)
- [20547] [Last Verified Date](#20547)

<a id="20501"></a>
## [20501] Overview

EZ-Flash Reform is a removable-storage flash cartridge with GBA execution memory and battery-backed pending saves. It uses the EZ4 kernel family but has a smaller board and interchangeable shells. [Contemporary Reform specifications, 2017-11-08](https://blog.livedoor.jp/n3ds/archives/1907322.html)

<a id="20502"></a>
## [20502] Product History

Reform followed IV in 2017, retaining the EZ4 software family while reducing PCB size and adding a replaceable battery. It preceded Omega. [Preserved manufacturer Reform announcement, 2017-10-22](https://www.elotrolado.net/hilo_anunciado-ez-flash-reform_2254865)

<a id="20503"></a>
## [20503] Release Date

Manufacturer announcement date: **2017-10-18**, directly checked in the [archived original announcement](http://web.archive.org/web/20171021111917/http://www.ezflash.cn:80/ez-flash-reform-announced/); the first recovered capture is 2017-10-21. Retail availability is independently recorded in [November 2017](https://blog.livedoor.jp/n3ds/archives/1907322.html). Exact first shipment day remains Unknown; the announcement and sale date are different facts.

<a id="20504"></a>
## [20504] Hardware Revisions

Smaller Reform PCB with full-size GBA and short DS Lite shell options. Shell choice does not change memory capacity. No complete electrically distinct revision list was located. [Preserved manufacturer Reform announcement, 2017-10-22](https://www.elotrolado.net/hilo_anunciado-ez-flash-reform_2254865)

<a id="20505"></a>
## [20505] Cartridge Identification

A smaller board supplied with alternate GBA/DS Lite shell pieces and replaceable cell. Do not mistake it for an Omega based only on cartridge height. [Reform teardown and shell photographs](https://tonchikiroku.com/ez-flash-reform/)

<a id="20506"></a>
## [20506] PCB Identification

The independently viewed original Tonchiki photographs show one blue Reform PCB marked **20170918** and **EZ402_IF_S4**. These are pictured-unit markings, not a comprehensive revision list or proof of a September launch. [Original teardown, images 05/06](https://tonchikiroku.com/ez-flash-reform/). Preserve both board sides and exact chip/cell markings when identifying another unit; a full manufacturer revision cross-reference remains unavailable.

A second original reference is [EZ-Flash2’s manufacturer-posted IV/Reform comparison](https://gbatemp.net/threads/ez-flash-reform-announced.487100/page-4#post-7650809), displayed October 24, 2017. The unchanged 1024-by-588 image labels IV at left and Reform at right. The Reform face shows an empty cell holder, microSD socket and Spansion-marked package. This supplies a source-labelled physical comparison, not both sides of one Reform unit or a verified SRAM density. The following participant’s S71WS512ND0/NOR/PSRAM interpretation remains an attributed report; complete fitted suffixes are not confidently established here.

<a id="20507"></a>
## [20507] Supported Consoles

GBA, GBA SP, Game Boy Micro and original DS/DS Lite GBA slots with the appropriate shell. DSi/3DS have no GBA slot. [Contemporary Reform specifications, 2017-11-08](https://blog.livedoor.jp/n3ds/archives/1907322.html)

<a id="20508"></a>
## [20508] Supported Game Systems

Native GBA. Reform's documented workflow is GBA. Native DS-game loading on Reform was not verified. Do not interpret use in a DS Lite GBA slot as DS-mode support.

<a id="20509"></a>
## [20509] Technical Specifications

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. [Contemporary Reform specifications, 2017-11-08](https://blog.livedoor.jp/n3ds/archives/1907322.html). No RTC is documented for the IV/Reform family. Do not copy the larger Deluxe capacities to standard IV, Lite or Reform.

<a id="20510"></a>
## [20510] Hardware Components

Original photograph 05 visibly shows an **Altera MAX II** logic package; 06 shows the opposite side with a coin-cell holder, card socket and **Spansion**-marked memory package. At the original 570-pixel width, exact memory part numbers/densities and the full logic suffix are not confidently transcribed. [Original Reform teardown photographs](https://tonchikiroku.com/ez-flash-reform/). These views establish real component/board evidence for the pictured unit, while manufacturer schematics and a complete bill of materials remain unavailable.

<a id="20511"></a>
## [20511] Memory Specifications

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. [Contemporary Reform specifications, 2017-11-08](https://blog.livedoor.jp/n3ds/archives/1907322.html). Exact save SRAM/loader capacities for every board revision: Unknown. Mbit values describe bits; divide by eight for the corresponding nominal MiB capacity.

Asie's [independent Reform note](https://wiki.asie.pl/doku.php?id=flashcart:ezflash#ez-flash_reform) names `S71WS512ND0` as a 512 Mbit NOR/128 Mbit PSRAM package. The retrieved note contains no paired board photographs or stated per-unit measurement method. This adds an attributed component reference without establishing usable game-NOR capacity, the separate save-SRAM density or every fitted part/revision. Its IV-specific `M6MGT321S4TP` entry is not assigned to Reform or Lite Deluxe.

<a id="20512"></a>
## [20512] Storage Compatibility

microSD up to 32 GB is listed in contemporary Reform specifications. FAT32 is the EZ4 2.x working format; exFAT support is not documented. [Contemporary Reform specifications, 2017-11-08](https://blog.livedoor.jp/n3ds/archives/1907322.html)

<a id="20513"></a>
## [20513] Battery Information

The [original manufacturer announcement](http://web.archive.org/web/20171021111917/http://www.ezflash.cn:80/ez-flash-reform-announced/) specifies a replaceable CR1220. It retains pending SRAM data; Reform has no hardware RTC. Preserve saves and note polarity before removing the cell. The announcement establishes Reform's replaceable cell, not the cell fitted to older standard IV or Lite boards.

<a id="20514"></a>
## [20514] Power Consumption

Unknown in mA under a documented, comparable test. No measurement was performed for this guide. Product power-saving descriptions do not establish handheld battery runtime; console model, screen modifications, volume and battery condition change the result.

<a id="20515"></a>
## [20515] Real-Time Clock

**No cartridge RTC.** Manufacturer representative EZ-Flash2 explicitly confirmed this for Reform in the [October 2017 announcement thread](https://gbatemp.net/threads/ez-flash-reform-announced.487100/page-4#post-7652544). This Reform-specific statement replaces reliance on the older IV review alone. A software clock patch does not add hardware timekeeping.

<a id="20516"></a>
## [20516] Firmware History

The user-installed EZ4 loader is commonly called kernel or firmware in old documentation. A separately numbered FPGA/firmware update series was not verified. The update filename `ezfla_up.bin` alone does not establish hardware compatibility.

<a id="20517"></a>
## [20517] Kernel History

The original **2017-10-30** manufacturer announcement explicitly adds Reform support in **2.04**. The manufacturer's English Legacy download tab, read through the ordinary browser on **2026-12-30**, still lists EZ4 Kernel **2.05**; an original-host 2.05 archive and its payload were also statically inspected. The exact first-publication day and full original 2.05 changelog remain Unknown. These source observations do not establish a physical update test. [Original 2.04 announcement](https://www.ezflash.cn/ez4kernel-2-04-released/); [manufacturer download listing](https://www.ezflash.cn/download/); [EZ4 software history](Kernel_Updates/2005_EZ-Flash_IV.md).

<a id="20518"></a>
## [20518] Official Downloads

Original entry points: [manufacturer downloads](https://www.ezflash.cn/download/) and [EZ4 tutorial](https://www.ezflash.cn/ez4quicktutorial.html). Earlier automatic requests were blocked; the English Legacy tab and tutorial were subsequently read through the ordinary browser on **2026-12-30**. The [archived tutorial](http://web.archive.org/web/20170726022809/http://www.ezflash.cn:80/ez4quicktutorial.html) and [official-origin 2.05 package](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip) were retrieved separately. A current listing and inspected archive bytes are distinct evidence.

The inspected ZIP contains `KEYSET.CFG`, `ez4quicktutorial.html` and `ezfla_up.bin`. The update binary SHA-1 is `2884e3e622f100250660bc2810245ba552b90cdb`; this identifies the reviewed payload, not every archive using the same filename. No update was executed. Use the exact hardware entry and preserve the installed kernel before writing.

<a id="20519"></a>
## [20519] Required Software

Use a microSD card reader and a matching Reform-supported **2.04/2.05** EZ4 package. This branch patches clean GBA files on the cartridge; EZ4Client preprocessing is not required. [Original Reform support announcement](https://www.ezflash.cn/ez4kernel-2-04-released/); [manufacturer onboard-patching tutorial](https://www.ezflash.cn/ez4quicktutorial.html). Earlier client-based IV hardware workflows are covered in the separate [EZ4 history](Kernel_Updates/2005_EZ-Flash_IV.md).

<a id="20520"></a>
## [20520] Initial Setup

1. Boot the current cartridge once, without skipping any pending save backup.
2. Copy the entire card to a PC and keep a second backup of `SAVER`.
3. Identify the exact board/variant and installed loader version.
4. Use a spare supported card for experiments; do not format the only working card.
5. Choose a matching Reform-supported 2.04/2.05 package and supported FAT32 microSD media.
6. Add one known-working homebrew program or personal dump, then test launch and save persistence.
7. Restart to the menu and let the pending save backup finish before inspecting files.

Success is a stable GBA browser and a save that survives a complete backup/reload cycle.

<a id="20521"></a>
## [20521] Firmware Installation

**Back up pending saves and the full card first.** Use supported FAT32 microSD media and the matching Reform package. Place its `ezfla_up.bin` at the card root, boot into GBA mode while holding `R`, and keep power stable until the update completes. Confirm the displayed version before removing the installer. [Manufacturer EZ4 updater instructions](https://www.ezflash.cn/ez4quicktutorial.html); [Reform support boundary](https://www.ezflash.cn/ez4kernel-2-04-released/). These are documented family-loader instructions, not a physical Reform update test performed for this guide.

<a id="20522"></a>
## [20522] Firmware Recovery

If the update loader still runs, a known-good matching installer and a supported spare card may recover a damaged menu. First test contacts, media and the actual variant. An unsuccessful update does not justify cross-flashing another model. If the loader never starts, no universal safe recovery method was verified; retain the failed package/version details and seek board-specific repair evidence.

<a id="20523"></a>
## [20523] Directory Structure

```text
/
|-- ezfla_up.bin       # matched installer, only while updating
|-- KEYSET.CFG        # optional 2.x GSS settings
|-- GBA/              # chosen GBA library folder
|   `-- Example.gba
|-- PATCH/            # generated by supported 2.x kernels
`-- SAVER/
    `-- Example.sav
```

`SAVER` is documented by historical reviews and later setup research. The official 2.05 ZIP's tutorial literally says `SAVE`, while its update binary contains `/SAVER` at byte offset 5996. This is a source conflict, not an instruction to rename a working folder. Static strings support the path but do not replace a hardware test. Preserve both folders if they already exist, identify the installed kernel and confirm where its newest `.sav` actually appears. [Official-origin reviewed package](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip); [setup research](https://gbasp.ru/ezflash4-en.html). Custom-kernel layouts can differ.

<a id="20524"></a>
## [20524] Installing Games

On the matching Reform-supported 2.04/2.05 kernel, copy clean `.gba` files into a chosen folder. The onboard patch engine creates patch data on first launch. Keep the clean source separately; if replacing a modified ROM under the same filename, back up and remove only its corresponding generated patch so it can be rebuilt. Compatible homebrew/emulator builds should follow their authors' loader and save instructions. [Manufacturer onboard-patching tutorial](https://www.ezflash.cn/ez4quicktutorial.html); [original Reform support announcement](https://www.ezflash.cn/ez4kernel-2-04-released/).

<a id="20525"></a>
## [20525] Launching Games

Standard IV, Lite and Reform have a 16 MiB PSRAM ceiling; use NOR for larger supported games. In the GBA browser `A` launches to PSRAM and `SELECT` writes to NOR. Do not interrupt NOR writes. Legacy NOR management removes the newest entry first; `START` can erase all NOR contents. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="20526"></a>
## [20526] Save Management

The game updates battery-backed save memory, not a file on the card during gameplay. On the next loader startup, the pending save is copied to `SAVER`. Save in-game, let the game finish, restart into the menu, and wait for backup. In the GBA loader, `L` can skip backup; do not hold it during this step. A battery failure can lose the newest unbacked progress. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/); [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="20527"></a>
## [20527] Save File Formats

Normal raw `.sav` files are associated with the game basename under `SAVER`. Original save type may be SRAM, EEPROM or FLASH but is handled by the loader/client patch. Exact padded length depends on the game/client/kernel; preserve the original and compare a newly generated save before conversion. A fixed 128 KiB rule for every game was not verified.

<a id="20528"></a>
## [20528] Save Backup and Restoration

1. Export the current in-game save before changing games, replacing a battery, updating software or repairing storage.
2. Keep an untouched copy and a second dated copy on another device.
3. Associate each file with the exact game and ROM revision.
4. Restore a copy through the correct client or documented save location.
5. Load the game and verify progress before replacing any other backup.

**Never delete or overwrite the only copy of a save.** Save states and normal battery saves are different formats. See [save management](../../Docs/Save.md).

<a id="20529"></a>
## [20529] Cheat Support

**Unverified:** a Reform-specific stock cheat workflow. The documented Reform **2.04/2.05** branch processes clean GBA files on the cartridge; older EZ4Client cheat instructions for 2006 IV hardware do not establish a supported Reform cheat procedure. [Reform software requirements](#20519); [original Reform-support announcement](https://www.ezflash.cn/ez4kernel-2-04-released/).

External trainer-patched GBA files are not ruled out, but their compatibility with the selected game and Reform kernel was not established here. Keep clean files and untouched saves, and disable optional patches when diagnosing compatibility. The [historical IV review](https://gbatemp.net/threads/ez-flash-iv-review.32250/) documents separate older hardware; it is not Reform qualification.

<a id="20530"></a>
## [20530] Theme Support

EZ4 custom skins normally modify a complete `ezfla_up.bin`, so installing a skin can also change the loader version. Check the supported board and underlying kernel version before flashing. No verified generic `THEMES` folder or interchangeable Omega theme format. [Community EZ4 kernel documentation and tooling](https://github.com/pejal-git/ez4-kernel)

<a id="20531"></a>
## [20531] Thumbnail Support

Unsupported in the documented stock menu. Omega thumbnail folders and image specifications do not apply to this cartridge.

<a id="20532"></a>
## [20532] Save State Support

Unsupported as a documented stock EZ4 feature. Do not confuse ordinary saves, sleep, soft reset or a GBA emulator's own save states with a cartridge-wide state engine.

<a id="20533"></a>
## [20533] Soft Reset Support

Supported on compatible games through GSS in later EZ4 kernels. Documented default: `L + Up + B`. `L + B` at game launch bypasses the GSS patch; `L + A` requests hard-reset loading in the documented 2.x workflow. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="20534"></a>
## [20534] Sleep Mode Support

GSS provides software sleep on compatible games. Documented defaults: `L + R + Start` enters sleep and `Start + Select` wakes. `KEYSET.CFG` can configure supported kernels. Bypass GSS to diagnose hangs. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="20535"></a>
## [20535] Rumble Support

Unsupported as a built-in cartridge feature. Do not confuse this cartridge with the EZ-Flash 3-in-1 expansion pack.

<a id="20536"></a>
## [20536] Link and Multiplayer Compatibility

GBA link behavior depends on the game and patch; DS/DS Lite cannot provide a GBA cable port. Historical DS Download Play/Wi-Fi compatibility is separate and incomplete. Games dependent on unusual original-cartridge accessories require additional research. The cartridge is not an Omega DE-style Mode B link/rumble expansion.

<a id="20537"></a>
## [20537] Emulation Support

Use standalone GBA emulator compilations for GB/GBC/NES and other systems. Stock IV/Reform does not offer Omega's built-in emulator browser. The compiled file must fit the execution memory. Emulator-specific save behavior needs the emulator readme. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="20538"></a>
## [20538] Homebrew Compatibility

GBA homebrew uses Reform's normal GBA loader, subject to save and patch compatibility. **Unknown:** Reform-specific DS-mode homebrew support. Older IV instructions for `.ds.gba` builds and DS loaders do not establish that capability on the 2017 Reform. Its documented workflow is GBA, including use in DS Lite's GBA slot. [Original Reform announcement](http://web.archive.org/web/20171021111917/http://www.ezflash.cn:80/ez-flash-reform-announced/); [historical IV review, separate hardware](https://gbatemp.net/threads/ez-flash-iv-review.32250/).

<a id="20539"></a>
## [20539] Additional Features

Interchangeable shell pieces and a socketed replacement cell distinguish Reform from the older IV, without adding RTC. [Preserved manufacturer Reform announcement, 2017-10-22](https://www.elotrolado.net/hilo_anunciado-ez-flash-reform_2254865)

<a id="20540"></a>
## [20540] Known Issues

Possible failures include card/adapter detection, old generated patches, optional reset-patch conflicts, lost pending saves and exhausted save batteries. Do not label PSRAM or NOR defective without repeating the failure across clean games, supported cards and another compatible console.

<a id="20541"></a>
## [20541] Limitations

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. No hardware RTC, stock cartridge-wide states, direct-to-card saves or built-in rumble. The pending save depends on battery retention until the next loader backup.

<a id="20542"></a>
## [20542] Troubleshooting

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

<a id="20543"></a>
## [20543] Hardware Repairs

Start by cleaning accessible contacts with the console off and checking the shell and connectors. Back up saves before opening the cartridge. A board photograph, component marking and measured fault are needed before selecting a replacement part. No complete manufacturer repair schematic was located. Do not treat a blank screen alone as proof that a particular chip has failed.

<a id="20544"></a>
## [20544] Frequently Asked Questions

**Why does the battery not give me a clock?** Save retention and RTC are different functions. This family has pending save memory but no documented hardware RTC.

**Must I return to the menu before powering off?** The battery normally retains the pending save through shutdown. You must still boot the loader and finish its backup before removing the card, changing games or relying on a file backup. A failing battery changes that risk.

**Are all IV variants identical?** No. Deluxe has more execution memory, Compact lacks ordinary GBA support, and the old Lite boards have their own compatibility questions.

<a id="20545"></a>
## [20545] Related Guides

[Setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [directory structures](../../Docs/Directory_Structure.md), [tools](../../Docs/Recommended_Tools.md), [troubleshooting](../../Troubleshooting/README.md), [glossary](../../Docs/Glossary.md).

[Authentic photographs and identification references](../../Resources/Images/Legacy.md#1568). Photograph coverage is specific to the pictured units.

<a id="20546"></a>
## [20546] Sources

- [Contemporary Reform specifications, 2017-11-08](https://blog.livedoor.jp/n3ds/archives/1907322.html).
- [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/).
- [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html).
- [Community EZ4 kernel documentation and tooling](https://github.com/pejal-git/ez4-kernel).
- [MiniSD update and SDHC discussion, 2021](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/).
- [Historical EZ4 kernel guide and changelog collection](https://www.elotrolado.net/hilo_nuevo-update-kernel-2-05-para-ez4-y-goomba-color-05-04-2019_2070973).
- [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/).
- [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/).
- [Preserved Deluxe/Compact announcement and specifications](https://www.gameboy-advance.net/ds-lite/ezflash-4-lite-microsd.htm).
- [Preserved manufacturer Reform announcement, 2017-10-22](https://www.elotrolado.net/hilo_anunciado-ez-flash-reform_2254865).
- [Manufacturer download directory, browser listing checked 2026-12-30](https://www.ezflash.cn/download/).
- [Manufacturer EZ4/Reform tutorial, browser text checked 2026-12-30](https://www.ezflash.cn/ez4quicktutorial.html).

Evidence labels apply to the claim beside the citation. A manufacturer description reproduced by another site is preserved official material, not a newly tested result. Contemporary reviewer tests are attributed to the reviewer. Unsourced earlier guide claims were not carried forward as established facts.

<a id="20547"></a>
## [20547] Last Verified Date

General documentary review: **2026-12-29**. The manufacturer-posted IV/Reform board comparison and Reform-specific no-RTC statement were checked on **2026-12-30**; exact component densities and complete revisions remain unresolved. The homebrew wording was checked for Reform-specific DS-support limits on **2026-12-30**; older IV procedures remain separate evidence. Other source and photograph records retain their individual review dates. Original manufacturer pages and selected archives were recovered during the audit; unretrieved material is identified at the relevant source. This is documentation research, not hardware testing or certification of every download. Remaining unknowns are recorded above.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash IV](2005_EZ-Flash_IV.md) | [Next Section: EZ-Flash IV Lite](2006_EZ-Flash_IV_Lite.md)
