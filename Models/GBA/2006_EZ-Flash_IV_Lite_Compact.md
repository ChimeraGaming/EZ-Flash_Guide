<a id="22100"></a>
# [22100] EZ-Flash IV Lite Compact

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|    ____    ___    __  __   ____       _       ____   _____   |
|   / ___|  / _ \  |  \/  | |  _ \     / \     / ___| |_   _|  |
|  | |     | | | | | |\/| | | |_) |   / _ \   | |       | |    |
|  | |___  | |_| | | |  | | |  __/   / ___ \  | |___    | |    |
|   \____|  \___/  |_|  |_| |_|     /_/   \_\  \____|   |_|    |
|                                                              |
|                   EZ-FLASH IV LITE COMPACT                   |
|                   MODEL REFERENCE [22100]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable Models: EZ-Flash IV Lite Compact; only the revisions identified below.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash IV Lite](2006_EZ-Flash_IV_Lite.md) | [Next Section: EZ-Flash IV Lite Deluxe](2006_EZ-Flash_IV_Lite_Deluxe.md)

Each category is evaluated separately. **Unknown** means no reliable value was located; **Unverified** means a claim or compatibility question remains unresolved. No hardware testing was performed for this guide.

Page contents:

- [22101] [Overview](#22101)
- [22102] [Product History](#22102)
- [22103] [Release Date](#22103)
- [22104] [Hardware Revisions](#22104)
- [22105] [Cartridge Identification](#22105)
- [22106] [PCB Identification](#22106)
- [22107] [Supported Consoles](#22107)
- [22108] [Supported Game Systems](#22108)
- [22109] [Technical Specifications](#22109)
- [22110] [Hardware Components](#22110)
- [22111] [Memory Specifications](#22111)
- [22112] [Storage Compatibility](#22112)
- [22113] [Battery Information](#22113)
- [22114] [Power Consumption](#22114)
- [22115] [Real-Time Clock](#22115)
- [22116] [Firmware History](#22116)
- [22117] [Kernel History](#22117)
- [22118] [Official Downloads](#22118)
- [22119] [Required Software](#22119)
- [22120] [Initial Setup](#22120)
- [22121] [Firmware Installation](#22121)
- [22122] [Firmware Recovery](#22122)
- [22123] [Directory Structure](#22123)
- [22124] [Installing Games](#22124)
- [22125] [Launching Games](#22125)
- [22126] [Save Management](#22126)
- [22127] [Save File Formats](#22127)
- [22128] [Save Backup and Restoration](#22128)
- [22129] [Cheat Support](#22129)
- [22130] [Theme Support](#22130)
- [22131] [Thumbnail Support](#22131)
- [22132] [Save State Support](#22132)
- [22133] [Soft Reset Support](#22133)
- [22134] [Sleep Mode Support](#22134)
- [22135] [Rumble Support](#22135)
- [22136] [Link and Multiplayer Compatibility](#22136)
- [22137] [Emulation Support](#22137)
- [22138] [Homebrew Compatibility](#22138)
- [22139] [Additional Features](#22139)
- [22140] [Known Issues](#22140)
- [22141] [Limitations](#22141)
- [22142] [Troubleshooting](#22142)
- [22143] [Hardware Repairs](#22143)
- [22144] [Frequently Asked Questions](#22144)
- [22145] [Related Guides](#22145)
- [22146] [Sources](#22146)
- [22147] [Last Verified Date](#22147)

<a id="22101"></a>
## [22101] Overview

EZ-Flash IV Lite Compact is a DS-oriented Slot-2 cartridge. Its stock loader rejects ordinary GBA games; do not apply the standard IV GBA capability table to it. It is a DS Lite-sized hardware design, not the later full-size microSD IV or Reform. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/)

<a id="22102"></a>
## [22102] Product History

The Lite family adapted the IV design to the DS Lite cartridge opening. Lite, Lite Compact and Lite Deluxe are separate variants with materially different memory or GBA support. The Compact/Deluxe redesign was reviewed in September 2006. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22103"></a>
## [22103] Release Date

The original manufacturer announcement is dated **2006-08-31 23:06**, with a planned September launch. Independent hardware reviews followed in September. Exact first sale day remains Unknown. [Original Deluxe/Compact announcement](http://web.archive.org/web/20061109073954id_/http://www.ezflash.cn:80/en/article.asp?id=39); [Yorke's September 15 review](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/).

<a id="22104"></a>
## [22104] Hardware Revisions

This page covers EZ-Flash IV Lite Compact only. Do not identify it as Deluxe merely because it has a glossy DS Lite shell. PCB comparison and the actual menu's capabilities matter. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22105"></a>
## [22105] Cartridge Identification

Short DS Lite cartridge with side-loading microSD and a Lite/Compact/Deluxe label. Compare source photographs and read PCB markings before replacing a shell. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/)

<a id="22106"></a>
## [22106] PCB Identification

A comprehensive official PCB marking/revision cross-reference was not located. Preserve clear photographs of both sides, connector, battery, PSRAM and NOR markings. For Compact, the stock loader's no-GBA message is documented; do not infer memory solely from an unverified wiki estimate. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22107"></a>
## [22107] Supported Consoles

DS Lite physical shell and Slot-2. No DSi/3DS Slot-2. Ordinary stock GBA execution is unsupported on Compact even though its connector is GBA-shaped. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22108"></a>
## [22108] Supported Game Systems

Historical DS-mode programs after client processing, with a compatible PassMe/FlashMe/nopass setup and old loader. The documented stock Compact loader does not run ordinary GBA titles. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22109"></a>
## [22109] Technical Specifications

Exact fitted PSRAM/NOR capacity: Unknown; ordinary stock GBA loading is unsupported. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/). No RTC is documented for the IV/Reform family. Do not copy the larger Deluxe capacities to standard IV, Lite or Reform.

<a id="22110"></a>
## [22110] Hardware Components

Memory-card interface, loader/control logic, game-execution memory where fitted, battery-backed save memory and GBA/Slot-2 connector. The Compact omits the normal GBA feature set; precise absent chip inventory remains Unknown. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/)

<a id="22111"></a>
## [22111] Memory Specifications

Exact fitted PSRAM/NOR capacity: Unknown; ordinary stock GBA loading is unsupported. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/). Exact save SRAM/loader capacities for every board revision: Unknown. Mbit values describe bits; divide by eight for the corresponding nominal MiB capacity.

<a id="22112"></a>
## [22112] Storage Compatibility

microSD. The early Lite-family loader used standard-capacity FAT16 cards; do not assume modern SDHC support on every Lite/Compact/Deluxe revision. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/)

<a id="22113"></a>
## [22113] Battery Information

The contemporary joint Deluxe/Compact review documents the physical models and save-backup workflow. Exact fitted cell chemistry, charging circuit and part number by board remain Unverified; the ordinary IV Lite review is not sufficient proof of those components on Compact/Deluxe. Identify the actual cell and circuit before repair. Do not substitute a primary CR cell into a circuit that charges its retention cell. [Bernie Yee's Deluxe/Compact review](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/).

<a id="22114"></a>
## [22114] Power Consumption

Unknown in mA under a documented, comparable test. No measurement was performed for this guide. Product power-saving descriptions do not establish handheld battery runtime; console model, screen modifications, volume and battery condition change the result.

<a id="22115"></a>
## [22115] Real-Time Clock

Unsupported in the documented IV hardware design; Reform retains this limitation. An RTC ROM patch changes game behavior but does not add hardware timekeeping. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="22116"></a>
## [22116] Firmware History

The user-installed EZ4 loader is commonly called kernel or firmware in old documentation. A separately numbered FPGA/firmware update series was not verified. The update filename `ezfla_up.bin` alone does not establish hardware compatibility.

<a id="22117"></a>
## [22117] Kernel History

Original Lite-family loaders and EZ4Client are historically documented. Stock Kernel 2.05 on this exact variant was not independently verified during this review. Preserve the working loader and confirm board-specific support before upgrading. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/) See [EZ4 software history](Kernel_Updates/2005_EZ-Flash_IV.md).

<a id="22118"></a>
## [22118] Official Downloads

[Manufacturer download directory, browser listing checked 2026-12-30](https://www.ezflash.cn/download/); [Manufacturer EZ4/Reform tutorial, browser text checked 2026-12-30](https://www.ezflash.cn/ez4quicktutorial.html). The directory and live tutorial were read through the ordinary browser on December 30. The tutorial retains its `SAVE` folder text and inconsistent capacity units; the actual captured 2.05 payload uses `/SAVER`. Do not assume an entry labelled IV MicroSD covers Lite Compact, Lite Deluxe or every historical Lite board.

<a id="22119"></a>
## [22119] Required Software

Historical EZ4Client plus a revision-compatible loader for DS-mode files; old DS boot hardware/software is also needed. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="22120"></a>
## [22120] Initial Setup

1. Boot the current cartridge once, without skipping any pending save backup.
2. Copy the entire card to a PC and keep a second backup of `SAVER`.
3. Identify the exact board/variant and installed loader version.
4. Use a spare supported card for experiments; do not format the only working card.
5. For Lite-family hardware, preserve the working legacy loader and confirm support before selecting a newer one.
6. Add one known-working homebrew program or personal dump, then test launch and save persistence.
7. Restart to the menu and let the pending save backup finish before inspecting files.

Success is a stable browser and a save that survives a complete backup/reload cycle. For Compact, use a compatible historical DS-mode test rather than a GBA game.

<a id="22121"></a>
## [22121] Firmware Installation

**Back up pending saves and the full card first.** This Lite-family page does not prescribe 2.05 for unverified boards. Use a package whose readme explicitly supports the variant. Original miniSD update media can need standard-capacity FAT16 even when normal operation after updating uses FAT32 SDHC. Follow the exact package readme, not a generic formatting rule. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/); [MiniSD update and SDHC discussion, 2021](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/)

<a id="22122"></a>
## [22122] Firmware Recovery

If the update loader still runs, a known-good matching installer and a supported spare card may recover a damaged menu. First test contacts, media and the actual variant. An unsuccessful update does not justify cross-flashing another model. If the loader never starts, no universal safe recovery method was verified; retain the failed package/version details and seek board-specific repair evidence.

<a id="22123"></a>
## [22123] Directory Structure

```text
Historical card, schematic only:
/
|-- ezfla_up.bin       # only a verified Compact-compatible installer
|-- NDS/              # chosen folder for prepared DS-mode files
`-- SAVER/            # save output used by historical EZ4 workflow
```

Actual client/package files and DS-mode loader requirements vary. No modern 2.xx `PATCH`/GSS GBA layout is qualified here for Compact. Preserve the original complete card and observe the selected loader's actual save output rather than renaming directories. The manufacturer's historical product description expressly says Compact was designed without ordinary GBA support. [Archived manufacturer products](http://web.archive.org/web/20080829223614/http://www.ezflash.cn:80/products2.htm); [contemporary joint review](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/).

<a id="22124"></a>
## [22124] Installing Games

Use the matching historical EZ4Client for compatible DS game files requiring conversion, and preserve its output and save allocations. GBA ROMs rejected by the Compact loader do not become supported by changing their extension. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

Transfer both the prepared game and the client's generated `saver/<game-basename>.sav` to the card. Preserve any existing progress before processing the same game again. The original family manual requires this matching save file for backup and loading; omitting or deleting it can lose progress. This is the historical EZ4Client/DS-loader workflow, not a modern 2.x GBA setup for Compact. [Original family manual, sections 2.2 item 6 and 3.3](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

**Compatible DS-mode homebrew:** the original family manual directs compatible homebrew, emulator and MoonShell builds to direct copy, without EZ4Client conversion. Use a build supported by the historical DS loader and preserve the author's required supporting files. Compact's ordinary GBA limitation still applies. [Original manual, section 2.2 item 2 and section 2.4.1](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

<a id="22125"></a>
## [22125] Launching Games

Start through the supported historical DS loader and compatible DS boot environment. Stock GBA loading is unsupported. A white screen from a GBA launch is not evidence of failed RAM. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22126"></a>
## [22126] Save Management

The game updates battery-backed save memory, not a file on the card during gameplay. On the next historical DS-loader startup, the pending save is copied to the matching file in `saver`. Save in-game, let the game finish, restart into the menu, and wait for backup. A battery failure can lose the newest unbacked progress. [Contemporary Deluxe/Compact review](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/).

The original family manual distinguishes **automatic** and **forced** backup in the DS interface. In automatic mode, any key or a touchscreen press can skip backup; forced mode does not permit this interruption. Leave the controls alone until backup finishes. This is the historical DS workflow, not the later GBA loader's `L` shortcut. The matching client-created save file must remain on the card. [Original family manual, section 3.3](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

<a id="22127"></a>
## [22127] Save File Formats

The historical EZ4Client creates `saver/<game-basename>.sav` alongside its prepared game output. That matching file is required for the documented DS loader's save backup and loading; it is not disposable patch data. Copy and preserve both game and save output, retaining any existing progress before resending a game. Exact padded size depends on the game/client/loader; a single fixed save length for all Compact games was not verified. This historical requirement does not qualify a modern 2.x GBA loader for Compact. [Original family manual, sections 2.2 item 6 and 3.3](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

<a id="22128"></a>
## [22128] Save Backup and Restoration

1. Export the current in-game save before changing games, replacing a battery, updating software or repairing storage.
2. Keep an untouched copy and a second dated copy on another device.
3. Associate each file with the exact game and ROM revision.
4. Restore a copy through the correct client or documented save location.
5. Load the game and verify progress before replacing any other backup.

**Never delete or overwrite the only copy of a save.** Save states and normal battery saves are different formats. See [save management](../../Docs/Save.md).

<a id="22129"></a>
## [22129] Cheat Support

Historical EZ4Client accepts GBA cheat files and applies patches before writing. This is not an Omega-style runtime cheat browser. For Compact's DS-only workflow, cheat support in its exact loader is Unverified. Disable cheats while diagnosing compatibility. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="22130"></a>
## [22130] Theme Support

EZ4 custom skins normally modify a complete `ezfla_up.bin`, so installing a skin can also change the loader version. Check the supported board and underlying kernel version before flashing. No verified generic `THEMES` folder or interchangeable Omega theme format. [Community EZ4 kernel documentation and tooling](https://github.com/pejal-git/ez4-kernel)

<a id="22131"></a>
## [22131] Thumbnail Support

Unsupported in the documented stock menu. Omega thumbnail folders and image specifications do not apply to this cartridge.

<a id="22132"></a>
## [22132] Save State Support

Unsupported as a documented stock EZ4 feature. Do not confuse ordinary saves, sleep, soft reset or a GBA emulator's own save states with a cartridge-wide state engine.

<a id="22133"></a>
## [22133] Soft Reset Support

Historical client reset options exist for supported software, but the later GSS hotkeys were not verified on every Lite-family board/loader. Read the exact package instructions. [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/)

<a id="22134"></a>
## [22134] Sleep Mode Support

DS lid sleep in DS mode and GBA software sleep are different mechanisms. Later GSS support for this exact Lite-family setup is Unverified; do not assume standard-IV instructions apply.

<a id="22135"></a>
## [22135] Rumble Support

Unsupported as a built-in cartridge feature. Do not confuse this cartridge with the EZ-Flash 3-in-1 expansion pack.

<a id="22136"></a>
## [22136] Link and Multiplayer Compatibility

GBA link behavior depends on the game and patch; DS/DS Lite cannot provide a GBA cable port. Historical DS Download Play/Wi-Fi compatibility is separate and incomplete. Compact has no documented stock GBA mode. The cartridge is not an Omega DE-style Mode B link/rumble expansion.

<a id="22137"></a>
## [22137] Emulation Support

Only emulators built for the verified historical DS environment should be considered. Ordinary GBA emulator compilations remain subject to Compact's lack of GBA support.

<a id="22138"></a>
## [22138] Homebrew Compatibility

A 2006 tested setup ran DS homebrew such as Moonshell, but filesystem write support was limited in that review. Compatibility is tied to the old loader and build; it is not evidence that every modern `.nds` application works. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

The manufacturer released **EZ4FATLIB on 2006-09-15** for DS-homebrew SD access and explicitly named IV, Lite, Deluxe and Compact. This is historical DS-library support, not proof every modern kernel or SDHC mode works on every variant. [Original EZ4FATLIB announcement](http://web.archive.org/web/20070111133911id_/http://www.ezflash.cn:80/en/article.asp?id=40).

<a id="22139"></a>
## [22139] Additional Features

The Deluxe adds execution/NOR capacity. Compact reduces the feature set for DS use. Shell gloss is an identification clue, not a performance specification. [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/)

<a id="22140"></a>
## [22140] Known Issues

Possible failures include card/adapter detection, old generated patches, optional reset-patch conflicts, lost pending saves and exhausted save batteries. Do not label PSRAM or NOR defective without repeating the failure across clean games, supported cards and another compatible console.

<a id="22141"></a>
## [22141] Limitations

Stock Compact rejects GBA titles, lacks the documented Deluxe memory feature set and relies on legacy DS-mode tools. Unsupported GBA functionality cannot be recovered by using an Omega kernel. [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/)

<a id="22142"></a>
## [22142] Troubleshooting

| Symptom | Reversible diagnosis | Safe next action |
| --- | --- | --- |
| Missing Nintendo logo | Test clean contacts and another compatible console | Keep card and saves unchanged |
| Card/FAT error | Confirm card format and revision; test a spare card/adapter | Back up before formatting any original media |
| Prepared DS file does not start | Confirm Compact-compatible historical loader and DS boot requirements | Preserve the working card; compare the selected client's instructions |
| Crash after replacing a prepared game | Check historical client/patch-library version and matching output | Back up progress before preparing a fresh copy; retain its generated save file |
| Latest save missing | Check matching `saver/<basename>.sav` and whether automatic backup was skipped | Stop launching other games; copy surviving files; let backup finish without key/touch input |
| Settings reset | Inspect save-battery retention | Back up before board-specific battery work |

Repeated failure across cards and consoles raises a hardware possibility, not a confirmed chip diagnosis. For Compact, rejection of ordinary GBA software is expected behavior.

<a id="22143"></a>
## [22143] Hardware Repairs

Start by cleaning accessible contacts with the console off and checking the shell and connectors. Back up saves before opening the cartridge. A board photograph, component marking and measured fault are needed before selecting a replacement part. No complete manufacturer repair schematic was located. Do not treat a blank screen alone as proof that a particular chip has failed.

<a id="22144"></a>
## [22144] Frequently Asked Questions

**Why does the battery not give me a clock?** Save retention and RTC are different functions. This family has pending save memory but no documented hardware RTC.

**Must I return to the menu before powering off?** The battery normally retains the pending save through shutdown. You must still boot the loader and finish its backup before removing the card, changing games or relying on a file backup. A failing battery changes that risk.

**Are all IV variants identical?** No. Deluxe has more execution memory, Compact lacks ordinary GBA support, and the old Lite boards have their own compatibility questions.

<a id="22145"></a>
## [22145] Related Guides

[Setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [directory structures](../../Docs/Directory_Structure.md), [tools](../../Docs/Recommended_Tools.md), [troubleshooting](../../Troubleshooting/README.md), [glossary](../../Docs/Glossary.md).

[Authentic photographs and identification references](../../Resources/Images/Legacy.md#1566). Photograph coverage is specific to the pictured units.

<a id="22146"></a>
## [22146] Sources

- [yorke, Deluxe/Compact hardware review, 2006-09-15](https://gbatemp.net/threads/review-ez-flash-4-deluxe-compact.37042/).
- [Dirtie, tested EZ-Flash IV review, 2006-05-18](https://gbatemp.net/threads/ez-flash-iv-review.32250/).
- [EZ-Flash IV setup research](https://gbasp.ru/ezflash4-en.html).
- [Community EZ4 kernel documentation and tooling](https://github.com/pejal-git/ez4-kernel).
- [MiniSD update and SDHC discussion, 2021](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/).
- [Historical EZ4 kernel guide and changelog collection](https://www.elotrolado.net/hilo_nuevo-update-kernel-2-05-para-ez4-y-goomba-color-05-04-2019_2070973).
- [Bernie Yee, tested Deluxe/Compact review, 2006-09-12](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/).
- [Preserved Deluxe/Compact announcement and specifications](https://www.gameboy-advance.net/ds-lite/ezflash-4-lite-microsd.htm).
- [Preserved manufacturer Reform announcement, 2017-10-22](https://www.elotrolado.net/hilo_anunciado-ez-flash-reform_2254865).
- [Contemporary Reform specifications, 2017-11-08](https://blog.livedoor.jp/n3ds/archives/1907322.html).
- [Manufacturer download directory, browser listing checked 2026-12-30](https://www.ezflash.cn/download/).
- [Manufacturer EZ4/Reform tutorial, browser text checked 2026-12-30](https://www.ezflash.cn/ez4quicktutorial.html).

Evidence labels apply to the claim beside the citation. A manufacturer description reproduced by another site is preserved official material, not a newly tested result. Contemporary reviewer tests are attributed to the reviewer. Unsourced earlier guide claims were not carried forward as established facts.

<a id="22147"></a>
## [22147] Last Verified Date

General documentary review: **2026-12-29**. The original family manual's historical DS backup controls and required client-created save file were re-read on **2026-12-30**. Other source and photograph records retain their individual review dates. Original manufacturer pages and selected archives were recovered during the audit; unretrieved material is identified at the relevant source. This is documentation research, not hardware testing or certification of every download. Remaining unknowns are recorded above.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash IV Lite](2006_EZ-Flash_IV_Lite.md) | [Next Section: EZ-Flash IV Lite Deluxe](2006_EZ-Flash_IV_Lite_Deluxe.md)
