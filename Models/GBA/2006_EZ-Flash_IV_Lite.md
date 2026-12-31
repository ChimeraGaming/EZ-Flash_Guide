<a id="22000"></a>
# [22000] EZ-Flash IV Lite

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|        ___  __     __      _      ___   _____   ____         |
|       |_ _| \ \   / /     | |    |_ _| |_   _| | ___|        |
|        | |   \ \ / /      | |     | |    | |   | |_          |
|        | |    \ V /       | |__   | |    | |   | |__         |
|       |___|    \_\        |____| |___|   |_|   |____|        |
|                                                              |
|                       EZ-FLASH IV LITE                       |
|                   MODEL REFERENCE [22000]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable Models: EZ-Flash IV Lite; only the revisions identified below.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash Reform](2017_EZ-Flash_Reform.md) | [Next Section: EZ-Flash IV Lite Compact](2006_EZ-Flash_IV_Lite_Compact.md)

Each category is evaluated separately. **Unknown** means no reliable value was located; **Unverified** means a claim or compatibility question remains unresolved. No hardware testing was performed for this guide.

Page contents:

- [22001] [Overview](#22001)
- [22002] [Product History](#22002)
- [22003] [Release Date](#22003)
- [22004] [Hardware Revisions](#22004)
- [22005] [Cartridge Identification](#22005)
- [22006] [PCB Identification](#22006)
- [22007] [Supported Consoles](#22007)
- [22008] [Supported Game Systems](#22008)
- [22009] [Technical Specifications](#22009)
- [22010] [Hardware Components](#22010)
- [22011] [Memory Specifications](#22011)
- [22012] [Storage Compatibility](#22012)
- [22013] [Battery Information](#22013)
- [22014] [Power Consumption](#22014)
- [22015] [Real-Time Clock](#22015)
- [22016] [Firmware History](#22016)
- [22017] [Kernel History](#22017)
- [22018] [Official Downloads](#22018)
- [22019] [Required Software](#22019)
- [22020] [Initial Setup](#22020)
- [22021] [Firmware Installation](#22021)
- [22022] [Firmware Recovery](#22022)
- [22023] [Directory Structure](#22023)
- [22024] [Installing Games](#22024)
- [22025] [Launching Games](#22025)
- [22026] [Save Management](#22026)
- [22027] [Save File Formats](#22027)
- [22028] [Save Backup and Restoration](#22028)
- [22029] [Cheat Support](#22029)
- [22030] [Theme Support](#22030)
- [22031] [Thumbnail Support](#22031)
- [22032] [Save State Support](#22032)
- [22033] [Soft Reset Support](#22033)
- [22034] [Sleep Mode Support](#22034)
- [22035] [Rumble Support](#22035)
- [22036] [Link and Multiplayer Compatibility](#22036)
- [22037] [Emulation Support](#22037)
- [22038] [Homebrew Compatibility](#22038)
- [22039] [Additional Features](#22039)
- [22040] [Known Issues](#22040)
- [22041] [Limitations](#22041)
- [22042] [Troubleshooting](#22042)
- [22043] [Hardware Repairs](#22043)
- [22044] [Frequently Asked Questions](#22044)
- [22045] [Related Guides](#22045)
- [22046] [Sources](#22046)
- [22047] [Last Verified Date](#22047)

<a id="22001"></a>
## [22001] Overview

EZ-Flash IV Lite is a removable-storage flash cartridge with GBA execution memory and battery-backed pending saves. It is a DS Lite-sized hardware design, not the later full-size microSD IV or Reform. [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/)

<a id="22002"></a>
## [22002] Product History

The Lite family adapted the IV design to the DS Lite cartridge opening. Lite, Lite Compact and Lite Deluxe are separate variants with materially different memory or GBA support. The Compact/Deluxe redesign was reviewed in September 2006. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22003"></a>
## [22003] Release Date

The manufacturer's August 31 retrospective places the Lite launch in **June 2006**. Its original Chinese IV announcement dated April 15 describes the microSD Lite as still in development. [Original retrospective](http://web.archive.org/web/20061109073954id_/http://www.ezflash.cn:80/en/article.asp?id=39); [April development notice](http://web.archive.org/web/20060615194053id_/http://www.ezflash.cn:80/cn/article.asp?id=34).

A May 26 GBAtemp post discusses casing-free prototype pictures; a May 29 reply repeats a mid-June estimate. Those are preview and forecast evidence. In a separate original discussion, **strid3r reports receipt by June 20, 2006**, and Paladin21 reports receipt that week on June 24. These are attributed owner reports, not an independently verified exact first-sale day, which remains Unknown. [Preserved May discussion, posts 1 and 16](http://web.archive.org/web/20140917120006id_/http://gbatemp.net/threads/news-on-ez4-lite-m3-professional.32496/); [HardForum receipt reports, posts 38 and 39](https://hardforum.com/threads/ds-media-player.1065714/).

The observed Winsunx product page still shows preorder wording in its July 9 capture. That later stock-page state cannot disprove earlier receipts or establish universal availability. [Original retailer page, captured July 9](http://web.archive.org/web/20060709213138id_/http://www.winsunx.com:80/list.php?mod=721).

<a id="22004"></a>
## [22004] Hardware Revisions

This page covers EZ-Flash IV Lite only. Do not identify it as Deluxe merely because it has a glossy DS Lite shell. PCB comparison and the actual menu's capabilities matter. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22005"></a>
## [22005] Cartridge Identification

Short DS Lite cartridge with side-loading microSD and a Lite/Compact/Deluxe label. Compare source photographs and read PCB markings before replacing a shell. [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/)

<a id="22006"></a>
## [22006] PCB Identification

A comprehensive official PCB marking/revision cross-reference was not located. Preserve clear photographs of both sides, connector, battery, PSRAM and NOR markings. Use the hardware photographs in [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/). A PCB manufacture date does not establish the family's launch date.

<a id="22007"></a>
## [22007] Supported Consoles

DS Lite in its supplied short shell. Electrical GBA mode does not guarantee that the original shell fits GBA/SP/Micro or original DS; do not force it into another slot. Rehousing requires verified board clearance. [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/)

<a id="22008"></a>
## [22008] Supported Game Systems

Native GBA. Historical DS-mode loading is documented for the early IV/Lite range, requiring its old loader, EZ4Client and a suitable DS boot environment. It does not follow that a modern GBA kernel retains every old DS feature. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="22009"></a>
## [22009] Technical Specifications

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/). No RTC is documented for the IV/Reform family. Do not copy the larger Deluxe capacities to standard IV, Lite or Reform.

<a id="22010"></a>
## [22010] Hardware Components

Memory-card interface, loader/control logic, game-execution memory where fitted, battery-backed save memory and GBA/Slot-2 connector. Manufacturer board schematics and a full bill of materials were not located.

<a id="22011"></a>
## [22011] Memory Specifications

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/). The original 2007 family manual describes **4 Mbit (512 KiB) SRAM** for its historical save workflow; this is a manufacturer family-level specification, not verification of every later board. Exact loader and revision-specific fitted parts remain gaps. [Original manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip), section 3.3. Mbit values describe bits; divide by eight for the corresponding nominal MiB capacity.

<a id="22012"></a>
## [22012] Storage Compatibility

microSD. The early Lite-family loader used standard-capacity FAT16 cards; do not assume modern SDHC support on every Lite/Compact/Deluxe revision. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/)

<a id="22013"></a>
## [22013] Battery Information

Battery-backed pending saves are documented, but exact cell chemistry and mounting vary by board and are not safely inferred from the shell. [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/). Inspect the existing cell and circuit before repair. Do not fit a non-rechargeable replacement to an unidentified charging circuit.

<a id="22014"></a>
## [22014] Power Consumption

Unknown in mA under a documented, comparable test. No measurement was performed for this guide. Product power-saving descriptions do not establish handheld battery runtime; console model, screen modifications, volume and battery condition change the result.

<a id="22015"></a>
## [22015] Real-Time Clock

Unsupported in the documented IV hardware design; Reform retains this limitation. An RTC ROM patch changes game behavior but does not add hardware timekeeping. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="22016"></a>
## [22016] Firmware History

The user-installed EZ4 loader is commonly called kernel or firmware in old documentation. A separately numbered FPGA/firmware update series was not verified. The update filename `ezfla_up.bin` alone does not establish hardware compatibility.

<a id="22017"></a>
## [22017] Kernel History

Original Lite-family loaders and EZ4Client are historically documented. Stock Kernel 2.05 on this exact variant was not independently verified during this review. Preserve the working loader and confirm board-specific support before upgrading. [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/) See [EZ4 software history](Kernel_Updates/2005_EZ-Flash_IV.md).

<a id="22018"></a>
## [22018] Official Downloads

[Manufacturer download directory, browser listing checked 2026-12-30](https://www.ezflash.cn/download/); [Manufacturer EZ4/Reform tutorial, browser text checked 2026-12-30](https://www.ezflash.cn/ez4quicktutorial.html). The directory and live tutorial were read through the ordinary browser on December 30. The tutorial retains its `SAVE` folder text and inconsistent capacity units; the actual captured 2.05 payload uses `/SAVER`. Do not assume an entry labelled IV MicroSD covers Lite Compact, Lite Deluxe or every historical Lite board.

<a id="22019"></a>
## [22019] Required Software

For the original GBA workflow, use EZ4Client to prepare games and saves for a revision-compatible loader, plus a microSD card reader. GBA-mode use does not require a DS PassMe device. Historical DS-mode files additionally require the appropriate DS boot environment. Modern 2.xx compatibility must be checked for the exact Lite/Deluxe board; the shared family name does not qualify every update. [Contemporary Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/); [Deluxe/Compact review](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/).

<a id="22020"></a>
## [22020] Initial Setup

1. Boot the current cartridge once, without skipping any pending save backup.
2. Copy the entire card to a PC and keep a second backup of `SAVER`.
3. Identify the exact board/variant and installed loader version.
4. Use a spare supported card for experiments; do not format the only working card.
5. For Lite-family hardware, preserve the working legacy loader and confirm support before selecting a newer one.
6. Add one known-working homebrew program or personal dump, then test launch and save persistence.
7. Restart to the menu and let the pending save backup finish before inspecting files.

Success is a stable browser and a save that survives a complete backup/reload cycle. For Compact, use a compatible historical DS-mode test rather than a GBA game.

<a id="22021"></a>
## [22021] Firmware Installation

**Back up pending saves and the full card first.** This Lite-family page does not prescribe 2.05 for unverified boards. Use a package whose readme explicitly supports the variant. Original miniSD update media can need standard-capacity FAT16 even when normal operation after updating uses FAT32 SDHC. Follow the exact package readme, not a generic formatting rule. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/); [MiniSD update and SDHC discussion, 2021](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/)

<a id="22022"></a>
## [22022] Firmware Recovery

If the update loader still runs, a known-good matching installer and a supported spare card may recover a damaged menu. First test contacts, media and the actual variant. An unsuccessful update does not justify cross-flashing another model. If the loader never starts, no universal safe recovery method was verified; retain the failed package/version details and seek board-specific repair evidence.

<a id="22023"></a>
## [22023] Directory Structure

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

`SAVER` is the normal-save directory documented by historical reviews and later setup research. Earlier guide text also said `SAVE`; that inconsistent shorthand must not cause users to rename a working directory. Legacy DS packages may add other files. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="22024"></a>
## [22024] Installing Games

On a verified 2.x GBA kernel, copy clean `.gba` files into a chosen folder. The first launch creates patch data. For game files requiring conversion on older kernels, use the matching EZ4Client and keep the clean source and patched output separate. If replacing a modified ROM under the same filename, back up and remove only its corresponding generated patch so it can be rebuilt. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

**Historical EZ4Client workflow:** transfer both the prepared game and the client's generated `saver/<game-basename>.sav` to the card. Preserve an existing save before processing the same game again. The original manual says this matching file is required for backup and loading; deleting or omitting it can lose progress. This save-stub requirement belongs to the older client/loader workflow. It does not establish 2.x support on this Lite board or require manually creating blank saves on a modern loader. [Original family manual, sections 2.2 item 6 and 3.3](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

**Compatible homebrew and emulators:** the original family manual directs homebrew, emulator and MoonShell builds to be copied directly, without EZ4Client conversion. Follow the program author's loader/build and supporting-file requirements. This is a separate path from client-prepared games and their generated saves. [Original manual, section 2.2 item 2 and section 2.4.1](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

<a id="22025"></a>
## [22025] Launching Games

Standard IV, Lite and Reform have a 16 MiB PSRAM ceiling; use NOR for larger supported games. In the GBA browser `A` launches to PSRAM and `SELECT` writes to NOR. Do not interrupt NOR writes. Legacy NOR management removes the newest entry first; `START` can erase all NOR contents. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="22026"></a>
## [22026] Save Management

The game updates battery-backed save memory, not a file on the card during gameplay. On the next loader startup, the pending save is copied to `SAVER`. Save in-game, let the game finish, restart into the menu, and wait for backup. In the GBA loader, `L` can skip backup; do not hold it during this step. A battery failure can lose the newest unbacked progress. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/); [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22027"></a>
## [22027] Save File Formats

Normal raw `.sav` files are associated with the game basename under `SAVER`. Original save type may be SRAM, EEPROM or FLASH but is handled by the loader/client patch. Exact padded length depends on the game/client/kernel; preserve the original and compare a newly generated save before conversion. A fixed 128 KiB rule for every game was not verified.

<a id="22028"></a>
## [22028] Save Backup and Restoration

1. Export the current in-game save before changing games, replacing a battery, updating software or repairing storage.
2. Keep an untouched copy and a second dated copy on another device.
3. Associate each file with the exact game and ROM revision.
4. Restore a copy through the correct client or documented save location.
5. Load the game and verify progress before replacing any other backup.

**Never delete or overwrite the only copy of a save.** Save states and normal battery saves are different formats. See [save management](../../Docs/Save.md).

<a id="22029"></a>
## [22029] Cheat Support

The original EZ4Client family manual documents choosing a compatible `.cht` file and patching supported GBA games. This is client-side cheat preparation, distinct from later GSS and a runtime Omega cheat browser. No universal cheat-code conversion accuracy is established. Test clean games and untouched saves while diagnosing compatibility. [Original 2007 manufacturer client/manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip), section 2.2.

<a id="22030"></a>
## [22030] Theme Support

EZ4 custom skins normally modify a complete `ezfla_up.bin`, so installing a skin can also change the loader version. Check the supported board and underlying kernel version before flashing. No verified generic `THEMES` folder or interchangeable Omega theme format. [Community EZ4 kernel documentation and tooling](https://github.com/pejal-git/ez4-kernel)

<a id="22031"></a>
## [22031] Thumbnail Support

Unsupported in the documented stock menu. Omega thumbnail folders and image specifications do not apply to this cartridge.

<a id="22032"></a>
## [22032] Save State Support

Unsupported as a documented stock EZ4 feature. Do not confuse ordinary saves, sleep, soft reset or a GBA emulator's own save states with a cartridge-wide state engine.

<a id="22033"></a>
## [22033] Soft Reset Support

Historical EZ4Client patches use **Up+L+A+B** for GBA reset and **A+B+Select+Start** for supported DS reset, according to the original family manual. GBA keys can be customized up to four buttons; DS keys cannot in that documented client. [Original 2007 manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip), section 2.2.

Later stock 2.02+ GSS has a different GBA default, **L+Up+B**. GSS configuration and modern kernel compatibility must be checked for the exact board. Do not assume that one combination applies to every kernel or already-patched game.

<a id="22034"></a>
## [22034] Sleep Mode Support

DS lid sleep in DS mode and GBA software sleep are different mechanisms. Later GSS support for this exact Lite-family setup is Unverified; do not assume standard-IV instructions apply.

<a id="22035"></a>
## [22035] Rumble Support

Unsupported as a built-in cartridge feature. Do not confuse this cartridge with the EZ-Flash 3-in-1 expansion pack.

<a id="22036"></a>
## [22036] Link and Multiplayer Compatibility

GBA link behavior depends on the game and patch; DS/DS Lite cannot provide a GBA cable port. Historical DS Download Play/Wi-Fi compatibility is separate and incomplete. Games dependent on unusual original-cartridge accessories require additional research. The cartridge is not an Omega DE-style Mode B link/rumble expansion.

<a id="22037"></a>
## [22037] Emulation Support

Use standalone GBA emulator compilations for GB/GBC/NES and other systems. Stock IV/Reform does not offer Omega's built-in emulator browser. The compiled file must fit the execution memory. Emulator-specific save behavior needs the emulator readme. [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html)

<a id="22038"></a>
## [22038] Homebrew Compatibility

A 2006 tested setup ran DS homebrew such as Moonshell, but filesystem write support was limited in that review. Compatibility is tied to the old loader and build; it is not evidence that every modern `.nds` application works. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

The manufacturer released **EZ4FATLIB on 2006-09-15** for DS-homebrew SD access and explicitly named IV, Lite, Deluxe and Compact. This is historical DS-library support, not proof every modern kernel or SDHC mode works on every variant. [Original EZ4FATLIB announcement](http://web.archive.org/web/20070111133911id_/http://www.ezflash.cn:80/en/article.asp?id=40).

<a id="22039"></a>
## [22039] Additional Features

The Deluxe adds execution/NOR capacity. Compact reduces the feature set for DS use. Shell gloss is an identification clue, not a performance specification. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/)

<a id="22040"></a>
## [22040] Known Issues

Possible failures include card/adapter detection, old generated patches, optional reset-patch conflicts, lost pending saves and exhausted save batteries. The Lite review documents a tight card opening and mechanical pressure around the battery; that observation is specific to its sample, not a universal defect. [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/)

<a id="22041"></a>
## [22041] Limitations

128 Mbit (16 MiB) PSRAM and 256 Mbit (32 MiB) NOR. No hardware RTC, stock cartridge-wide states, direct-to-card saves or built-in rumble. Modern SDHC/kernel behavior on every Lite-family board remains Unverified.

<a id="22042"></a>
## [22042] Troubleshooting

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

<a id="22043"></a>
## [22043] Hardware Repairs

Start by cleaning accessible contacts with the console off and checking the shell and connectors. Back up saves before opening the cartridge. A board photograph, component marking and measured fault are needed before selecting a replacement part. No complete manufacturer repair schematic was located. Do not treat a blank screen alone as proof that a particular chip has failed.

<a id="22044"></a>
## [22044] Frequently Asked Questions

**Why does the battery not give me a clock?** Save retention and RTC are different functions. This family has pending save memory but no documented hardware RTC.

**Must I return to the menu before powering off?** The battery normally retains the pending save through shutdown. You must still boot the loader and finish its backup before removing the card, changing games or relying on a file backup. A failing battery changes that risk.

**Are all IV variants identical?** No. Deluxe has more execution memory, Compact lacks ordinary GBA support, and the old Lite boards have their own compatibility questions.

<a id="22045"></a>
## [22045] Related Guides

[Setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [directory structures](../../Docs/Directory_Structure.md), [tools](../../Docs/Recommended_Tools.md), [troubleshooting](../../Troubleshooting/README.md), [glossary](../../Docs/Glossary.md).

[Authentic photographs and identification references](../../Resources/Images/Legacy.md#1565). Photograph coverage is specific to the pictured units.

<a id="22046"></a>
## [22046] Sources

- [Original Chinese IV announcement describing Lite development, April 15, 2006](http://web.archive.org/web/20060615194053id_/http://www.ezflash.cn:80/cn/article.asp?id=34).
- [Preserved May 26/29 Lite prototype and release-estimate discussion](http://web.archive.org/web/20140917120006id_/http://gbatemp.net/threads/news-on-ez4-lite-m3-professional.32496/).
- [Original June 20/24 owner receipt reports, posts 38 and 39](https://hardforum.com/threads/ds-media-player.1065714/).
- [Observed Winsunx product 721 page, July 9 capture](http://web.archive.org/web/20060709213138id_/http://www.winsunx.com:80/list.php?mod=721).

- [shaunj 66, tested EZ-Flash IV Lite review](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/).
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

Evidence labels apply to the claim beside the citation. A manufacturer description reproduced by another site is preserved official material, not a newly tested result. Contemporary reviewer tests are attributed to the reviewer. Unsourced earlier guide claims were not carried forward as established facts.

<a id="22047"></a>
## [22047] Last Verified Date

General documentation review: **2026-12-29**. Targeted development, receipt chronology and historical client save-file follow-up: **2026-12-30**. Original manufacturer text, the archived May discussion, dated HardForum owner posts and the original family manual's save-file requirement were read. Exact first sale and all-region availability remain unresolved. No physical cartridge was tested.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash Reform](2017_EZ-Flash_Reform.md) | [Next Section: EZ-Flash IV Lite Compact](2006_EZ-Flash_IV_Lite_Compact.md)
