<a id="20100"></a>
# [20100] EZ-Flash I

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|                             ___                              |
|                            |_ _|                             |
|                             | |                              |
|                             | |                              |
|                            |___|                             |
|                                                              |
|                          EZ-FLASH I                          |
|                   MODEL REFERENCE [20100]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable Models: EZ-Flash I; only the revisions identified below.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Next Section: EZ-Flash II](2003_EZ-Flash_II.md)

Each category is evaluated separately. **Unknown** means no reliable value was located; **Unverified** means a claim or compatibility question remains unresolved. No hardware testing was performed for this guide.

Page contents:

- [20101] [Overview](#20101)
- [20102] [Product History](#20102)
- [20103] [Release Date](#20103)
- [20104] [Hardware Revisions](#20104)
- [20105] [Cartridge Identification](#20105)
- [20106] [PCB Identification](#20106)
- [20107] [Supported Consoles](#20107)
- [20108] [Supported Game Systems](#20108)
- [20109] [Technical Specifications](#20109)
- [20110] [Hardware Components](#20110)
- [20111] [Memory Specifications](#20111)
- [20112] [Storage Compatibility](#20112)
- [20113] [Battery Information](#20113)
- [20114] [Power Consumption](#20114)
- [20115] [Real-Time Clock](#20115)
- [20116] [Firmware History](#20116)
- [20117] [Kernel History](#20117)
- [20118] [Official Downloads](#20118)
- [20119] [Required Software](#20119)
- [20120] [Initial Setup](#20120)
- [20121] [Firmware Installation](#20121)
- [20122] [Firmware Recovery](#20122)
- [20123] [Directory Structure](#20123)
- [20124] [Installing Games](#20124)
- [20125] [Launching Games](#20125)
- [20126] [Save Management](#20126)
- [20127] [Save File Formats](#20127)
- [20128] [Save Backup and Restoration](#20128)
- [20129] [Cheat Support](#20129)
- [20130] [Theme Support](#20130)
- [20131] [Thumbnail Support](#20131)
- [20132] [Save State Support](#20132)
- [20133] [Soft Reset Support](#20133)
- [20134] [Sleep Mode Support](#20134)
- [20135] [Rumble Support](#20135)
- [20136] [Link and Multiplayer Compatibility](#20136)
- [20137] [Emulation Support](#20137)
- [20138] [Homebrew Compatibility](#20138)
- [20139] [Additional Features](#20139)
- [20140] [Known Issues](#20140)
- [20141] [Limitations](#20141)
- [20142] [Troubleshooting](#20142)
- [20143] [Hardware Repairs](#20143)
- [20144] [Frequently Asked Questions](#20144)
- [20145] [Related Guides](#20145)
- [20146] [Sources](#20146)
- [20147] [Last Verified Date](#20147)

<a id="20101"></a>
## [20101] Overview

EZ-Flash I is a fixed-capacity GBA flash cartridge programmed through an external USB writer and EZClient. It has no memory-card slot. The old guide called this family "EZ-Flash Advance". That name is ambiguous: EZF-Advance is a separate product and must not receive EZ-Flash software. [Historical research: original EZ-Flash I, II and III](https://gbasp.ru/ezflashhistory1-en.html)

<a id="20102"></a>
## [20102] Product History

The early project became the EZ-Flash/EZ-Cart line. A historical reconstruction distinguishes the original white cartridge from the later transparent revision and from Borden's separate EZF-Advance project. This lineage is secondary historical research, not a manufacturer serial-number register. [Historical research: original EZ-Flash I, II and III](https://gbasp.ru/ezflashhistory1-en.html)

<a id="20103"></a>
## [20103] Release Date

2002 according to historical research; first customer shipments are placed in May. The former 2001 title confused the project's origin with a verified commercial launch. Exact launch day: Unknown. [Historical research: original EZ-Flash I, II and III](https://gbasp.ru/ezflashhistory1-en.html)

**Contemporary retailer report:** Romman.net's homepage captured **2002-06-05** reports its EZ-Flash product is already sold out and another production batch is expected after 15 days. This supplies a retailer-reported sales/stock bound by that capture, earlier than the manufacturer notice below. The notice itself is undated; it is not transaction proof, a first-sale day, or authentication of the secondary June 2 sell-out account. Its [June 6 product capture](http://web.archive.org/web/20020606065952id_/http://www.romman.net:80/gbx/) identifies the USB EZ-Writer/EZ-Cart 256M product and reproduces the original I features. The original Borden homepage later directs orders to Romman, confirming the distributor relationship. [Retailer stock notice, June 5 capture](http://web.archive.org/web/20020605064122id_/http://www.romman.net:80/index.asp); [secondary June 2 account](https://gbasp.ru/historyofflash2-en.html).

The later **512 Mbit I variant** has a direct manufacturer milestone: its article dated **2003-05-23 17:15:35** says it was already on sale, with 512 Mbit flash and 4 Mbit SRAM. This is a capacity-variant availability bound, not the first release day for the entire I family. [Original I 512 announcement](http://web.archive.org/web/20030815204834id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=253&BigClassName=%b2%fa%c6%b7%cd%c6%bc%f6&SmallClassName=EZFlash%cf%b5%c1%d0&SpecialID=0).

The original manufacturer homepage captured **2002-09-27** says stock has arrived. This establishes availability by that capture; it does not date first sale or independently confirm the secondary May shipment account. [Original Borden homepage](http://web.archive.org/web/20020927031630id_/http://www.ezflash.com.cn:80/).

<a id="20104"></a>
## [20104] Hardware Revisions

| Revision | Historical identification | Caveat |
| --- | --- | --- |
| Original white EZ-Cart | Early CaiBird-BDN branding | Do not assume later software compatibility |
| Transparent revision | Original October 17, 2002 download capture already lists separate Transparent and Classic 1.07b clients | Earlier than the secondary November-ready bound; exact first retail day and PCB inventory remain unresolved |
| I 512 Mbit capacity variant | Manufacturer May 2003 article describes a new shell mold; June 2003 article specifies four 128 Mbit BGA flash packages | Original photographed PCB/chip suffix inventory remains incomplete |

[Historical research: original EZ-Flash I, II and III](https://gbasp.ru/ezflashhistory1-en.html)

The original software distinction is documented directly by the [2002 manufacturer download page](http://web.archive.org/web/20021017101140id_/http://www.ezflash.com.cn:80/download.htm). Identify the hardware and matching client branch before writing.

<a id="20105"></a>
## [20105] Cartridge Identification

EZ-Cart/EZ-Flash I; white or transparent early shell and matching external writer. Photograph the label and writer before attempting software installation. Similar shell dimensions do not establish that two writers or drivers are interchangeable.

<a id="20106"></a>
## [20106] PCB Identification

A complete revision list remains Unknown. One photographed classic-white board in [GBASP's historical article](https://gbasp.ru/ezflashhistory1-en.html), [PCB photo](https://gbasp.ru/img/ezflashhistory1/image10.webp), has a Panasonic VL2020 rechargeable cell, two Intel 28F640J3A120 flash packages and an ICSI IC62LV2568LL-70H SRAM marking. The [original Intel datasheet, page 66](https://media.digikey.com/pdf/Data%20Sheets/Intel%20PDFs/28F128%2C320%2C640J3A.pdf) identifies 28F640J3A as 64 Mbit, giving 128 Mbit nominal flash across the two packages. These identify the photographed unit only. Other capacities and transparent-shell boards require their own markings/photos; shell color alone is not a PCB revision code.

A separate original PCB close-up shows literal **EZ-Cart 128/256** and **CaiBird-BDN 2002** silkscreen on a blue board. This partial reverse view exposes traces and contacts, not fitted memory faces; it does not distinguish the installed 128/256 Mbit capacity or establish a manufacturing date. [Original PCB marking photograph](https://gbasp.ru/img/ezflashhistory1/image13.webp). Photograph inspected 2026-12-30.

<a id="20107"></a>
## [20107] Supported Consoles

GBA, GBA SP and other consoles with a compatible GBA slot and physical cartridge fit. DS/DS Lite use GBA mode for GBA programs. DSi and 3DS lack a GBA slot. Historical DS-mode loading is a separate, loader-dependent function and is not native Slot-1 compatibility.

<a id="20108"></a>
## [20108] Supported Game Systems

Native GBA executables (`.gba`). GB, GBC, NES and other systems require a GBA emulator, with the emulator's compatibility limits. Later EZClient offers historical DS-loader options requiring an appropriate DS boot environment; this is not a promise of complete Nintendo DS game support. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20109"></a>
## [20109] Technical Specifications

NOR game storage, battery-backed save memory and a USB writer interface. No microSD, PSRAM loading cache or FRAM save design is established for this family. A full chip-level specification covering both I revisions was not located.

The original manufacturer V1.05 manual lists an EZ-Writer measuring **61 × 62 × 21 mm**, connected by a standard **USB A-B cable** and powered through USB. It does not guarantee hub operation. This specification is for that original writer. [Original manual, hardware sections](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm).

<a id="20110"></a>
## [20110] Hardware Components

Cartridge NOR, save memory, battery, cartridge interface and associated logic; separate USB writer and cable. Writer revisions have different compatibility. Verify chip markings for replacement parts. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

[Reiner Ziegler hardware notes](https://reinerziegler.de.mirrors.gg8.se/GBA/gba.htm) separately describe a 256 Mbit unit with two Intel 28F128J3A packages, IS62LV2568LL SRAM and Xilinx XCR3128XL VQ100 logic. This is preserved independent documentation, not another board inspected for this guide; its SRAM marking must not be substituted for the photographed 128 Mbit unit above.

An [attributed NewWise teardown](https://bbs.newwise.com/thread-21468-1-1.html) by curator **左眼看着过去** names an original-I **128M old-white** unit and reports two `28F640J3A` chips, `XCR3128XL / VQ100`, `Panasonic Japan VL2020` and board text `EZ-Cart 128/256 / Ca1B1rd-BDN 2002`. The [Intel ordering table, printed page 66](https://media.digikey.com/pdf/Data%20Sheets/Intel%20PDFs/28F128%2C320%2C640J3A.pdf) defines the 640 family as **64 Mbit**; that reference does not independently verify this owner's fitted parts. No photograph was certified from this report. The claimed September 2002 old-white identity is the owner's statement, not a manufacturer date; the compiled post's initial header does not date each contribution. [Review limits](../../Resources/Research/Legacy_Research_Log.md#16364).

<a id="20111"></a>
## [20111] Memory Specifications

Early 128/256 Mbit units provide 16/32 MiB nominal ROM storage. The **original I 512 Mbit model is explicitly documented**, with **512 Mbit flash (64 MiB) and 4 Mbit SRAM (512 KiB)** in the manufacturer's 2003-05-23 article. A separate June 12 article describes its four 128 Mbit BGA flash packages. These are model-specific manufacturer specifications, while the complete fitted-chip/PCB inventory remains unverified. [Original I 512 specification](http://web.archive.org/web/20030815204834id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=253&BigClassName=%b2%fa%c6%b7%cd%c6%bc%f6&SmallClassName=EZFlash%cf%b5%c1%d0&SpecialID=0); [manufacturer design explanation](http://web.archive.org/web/20030702163538id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=259&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0).

One photographed classic-white board has ICSI **IC62LV2568LL-70H** SRAM. The [matching original ICSI datasheet, page 1](https://datasheet.datasheetarchive.com/originals/library/Datasheet-022/DSA00382793.pdf) specifies 256K×8, equal to 2 Mbit/256 KiB on this unit. Its two Intel 28F640J3A120 packages provide 128 Mbit nominal NOR. These observations do not establish every I capacity's save allocation.

The contemporary FAQ's reproduced manual assigns 2 Mbit saver to 128/256 Mbit carts and 4 Mbit to 512 Mbit carts, but uses a shared I/II context. [Archived FAQ](http://web.archive.org/web/20060623170006/http://www.sosuke.com:80/ezflash/wiki/index.php/EZFlash_II_FAQ). Loader, logo and optional SMS storage reduce usable ROM space. A 64 Mbit prototype remains a reported unreleased design rather than confirmed retail hardware.

The original manufacturer manual V1.05 explicitly specifies **2 Mbit saves on both its 128 Mbit and 256 Mbit cartridges**. This supports a broader historical value for those listed capacities than the single photograph alone; it does not override the later 512 Mbit model's 4 Mbit specification. [Original capacity specification](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm).

<a id="20112"></a>
## [20112] Storage Compatibility

Fixed onboard NOR. No SD, miniSD, microSD, SDHC or SDXC support. FAT32/exFAT and allocation-unit recommendations are Not Applicable.

<a id="20113"></a>
## [20113] Battery Information

A photographed classic-white I board has a Panasonic **VL2020** cell. Panasonic identifies VL2020 as a **vanadium lithium rechargeable** cell, nominal **3 V, 20 mAh**, with 20 mm diameter and 2 mm height before tabs. This is a concrete per-unit identification, not a universal I replacement part. [Photographed board](https://gbasp.ru/img/ezflashhistory1/image10.webp); [Panasonic VL2020 specification](https://energy.panasonic.com/ap/business/products/coin-rechargeable/vl/models/VL2020).

The older FAQ calls its battery lithium-ion and gives eight-hour charging/three-week retention estimates. Those historical generalizations must not override the actual marked cell or Panasonic's charging requirements. Identify the exact board, cell terminals, polarity and charging circuit before replacement. A same-size primary CR-series cell is not a compatible substitute for an unidentified rechargeable circuit. Export saves before removing power from SRAM.

<a id="20114"></a>
## [20114] Power Consumption

Unknown in mA under a documented, comparable test. No measurement was performed for this guide. Product power-saving descriptions do not establish handheld battery runtime; console model, screen modifications, volume and battery condition change the result.

For a limited owner-reported runtime comparison involving an original-I example, see [the PowerStar power section](2003_EZ-Flash_II.md#20214).

<a id="20115"></a>
## [20115] Real-Time Clock

Unsupported in the original I feature set documented by the history source; RTC was an addition to II. A Pokémon clock patch does not add physical RTC hardware. [Historical research: original EZ-Flash I, II and III](https://gbasp.ru/ezflashhistory1-en.html)

<a id="20116"></a>
## [20116] Firmware History

No separate SD-based firmware installer. The loader and game compilation are generated by EZClient. A comprehensive manufacturer firmware revision table was not located. Never try an Omega or EZ4 update on this cartridge.

<a id="20117"></a>
## [20117] Kernel History

EZClient is the PC writer application, not an SD-card kernel. The [manufacturer's captured 2008 directory](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm) lists 3.25 and links `ezc325.zip`; this exact official URL's 2006 archive package was retrieved and listed during this review without executing it. A contemporary preserved client thread lists 3.26 and multiple intermediate releases. See [the expanded I/II history](Kernel_Updates/2001_EZ-Flash_Advance.md) for dates, driver distinctions and unresolved chronology. Archive capture dates are not original release dates.

The earlier [retailer software page captured June 14, 2002](http://web.archive.org/web/20020614032954id_/http://www.romman.net:80/gbx/default.asp?content=ez_soft) already lists early original-I Client **1.00 through 1.05** history and links three language packages for **1.05**. This establishes the retailer's listing by that capture, not individual first-release dates or authenticated package bytes. Its five exposed client/driver URLs returned no successful capture rows in the bounded follow-up. The later Classic/Transparent branch labels belong to the 1.07b/c history, not this early listing.

The original February 2003 Client 2.00a beta branch also has a recovered English package. Its extracted `EZWriter.exe` contains **2.00a** in dialog resources and `2, 0, 0, a` in textual version fields, while the fixed numeric fields read `2.0.0.0`. The bundled `BL.bin` has loader identifiers but no established public version number. These are static observations of captured bytes, not a runtime or hardware test. [Original-host package](http://web.archive.org/web/20030409065805id_/http://www.ezflash.com.cn:80/download/Client200aEng.rar); [package hashes and resource locators](../../Resources/Research/Claims/legacy_packages.json).

<a id="20118"></a>
## [20118] Official Downloads

Current entry point: [manufacturer downloads](https://www.ezflash.cn/download/). The Legacy Products tab was read in the ordinary browser on 2026-12-30 and lists **EZClient 3.25** for **I / II**, linking `https://www.ezflash.cn/zip/ezc325.zip`. This supersedes the earlier blocked-request observation; this recheck inspected the listing, not the current download bytes. Historical primary evidence: [manufacturer software directory, 2008 capture](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm), identifying EZClient 3.25 at `http://www.ezflash.cn/zip/ezc325.zip`. An official-origin archived 3.25 package was statically inspected; no driver/application was executed. Match the writer and cartridge before using a preserved package; an archive listing alone does not prove modern host compatibility.

<a id="20119"></a>
## [20119] Required Software

EZClient plus the driver matching the specific writer and package. Historical supported Windows versions are 9x/NT/2000/XP; modern 64-bit driver compatibility is Unverified. A legacy Windows guest with USB passthrough may help, but is not guaranteed. Historical software boundary: EZWriter 2.x and later unified EZClient are separate from the early II-only EZ2Writer 1.x. The manufacturer explicitly warns against using II Writer on I cartridges. [Original II-only warning](http://web.archive.org/web/20031008190542id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=266&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0). [Contemporary EZClient 3.08/3.09 changelogs, 2004-08-27](https://tweakers.net/downloads/7149/ezclient-309.html)

Client 1.08 unified the older white and transparent I branches, but its original announcement also warns that a new authentication check affects early white cartridges. A genuine early white cart being rejected is therefore not proof of a failed cell or fake cartridge. Preserve its working software before migration; no current manufacturer upgrade service is established. [Original December 2002 compatibility warning](http://web.archive.org/web/20021208040127id_/http://www.ezflash.com.cn:80/download.htm).

<a id="20120"></a>
## [20120] Initial Setup

1. Keep the existing cartridge contents intact until saves can be exported.
2. Record cartridge capacity, label and writer type.
3. Install a complete matching EZClient/driver package in an appropriate Windows environment.
4. Connect the writer and confirm stable detection and correct capacity.
5. Export saves before any write, format or loader change.
6. Add one small GBA homebrew program as the first controlled test after backups.
7. Complete the write without disconnecting the cartridge; test the menu and program on the console.

Success is correct detection, a completed write and a working program. If detection is intermittent, stop before writing and follow troubleshooting.

For the original EZ-Writer, green means idle/ready; red means initialization or a read/write operation. Wait for the operation to finish before inserting/removing a cartridge or disconnecting power. The original manual warns of cartridge or PC-file corruption during red activity. Use a direct USB connection while diagnosing hub-related failures. [Original writer operation section](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm).

<a id="20121"></a>
## [20121] Firmware Installation

Use EZClient's loader/compilation functions with the matching writer. There is no root-directory kernel file to copy. Rebuilding a compilation can erase data, so export saves first. A blank or unidentified cartridge should not be formatted merely to discover which model it is.

<a id="20122"></a>
## [20122] Firmware Recovery

Reconnect using a known-working matching writer, cable, client and driver. Export every readable save before repairing the loader. If correct capacity cannot be detected reliably, stop: a format can destroy recoverable contents and does not fix a mismatched writer. A universal recovery key combination was not located.

<a id="20123"></a>
## [20123] Directory Structure

There is no removable-card directory tree. Keep the complete original client/driver/resources together and place exported saves outside the installation. The recovered 3.25 package has `EZClient.exe`, `EZ_Mode.exe`, `USB_Drivers/`, `Sysbin/EZLoader_GBA.bin` and `Sysbin/EZNDSLoader.nds.gba`; old package names differ. The cartridge receives a generated compilation rather than copied folders. [Original-host 3.25 package](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip).

Early Client asks for a default ROM directory and stores that setting in `Client.ini`. Its whole-cart and bulk save operations depend on that directory and game-name matching. Preserve the working folder, configuration and backups together; use a copied working directory for experiments. [Original manual, Software Manual/General](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm).

<a id="20124"></a>
## [20124] Installing Games

Add a clean GBA executable to EZClient, check its reported save type and capacity, select required loader/patch options, then write through the USB writer. Leave enough capacity for the menu. Test without optional cheats first. Before replacing the game list, export existing saves. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

The original Client displays a save allocation for each added program. Its manual warns that zero or insufficient allocation can overwrite another program's save, especially for unrecognized homebrew or multi-game emulator compilations. Confirm actual requirements before writing; a historical example size is not a universal default. [Original manual, Main Grid item 5](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm).

A [maker FAQ captured on April 6, 2004](http://web.archive.org/web/20040406072322id_/http://www.ezflash.cn:80/showfaqc.asp?id=9) attributes that historical cartridge workflow's arbitrary-ROM deletion limitation to contiguous FLASHROM storage and writes, distinguishing it from an ordinary USB flash drive. The answer gives no exact deletion order or rebuild procedure and does not enumerate every model, capacity or client version. Keep this as 2004 I/II-era documentation, rather than a universal flash-device rule.

<a id="20125"></a>
## [20125] Launching Games

Insert the programmed cartridge with the console off. Select a title in the installed loader. A single-game compilation may start directly when the loader option is omitted. Do not assume a cartridge is empty only because it boots straight into one game. [SimonB, EZ-Flash 2 Power Star review, 2004-07-28](https://www.gbadev.org/index.php?showinfo=1285)

Original 1.07b documentation distinguishes **A** for a warm launch and **B** for a cold launch from the cartridge menu. Its cold-launch support replaces long displayed names in that version. This is menu launch behavior, separate from in-game soft-reset patch keys. [Original 1.07b change list](http://web.archive.org/web/20021017101140id_/http://www.ezflash.com.cn:80/download.htm).

<a id="20126"></a>
## [20126] Save Management

Game save data is held in the cartridge's battery-backed memory. There is no automatic microSD backup. EZClient's `Backup Save` exports and `Write Save` restores the selected game's save. Save inside the game and let its save operation finish before shutdown. Export before changing the game list or replacing the battery. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20127"></a>
## [20127] Save File Formats

EZClient exports normal `.sav` data. The game's emulated save type and size matter, not just the extension. A preserved FAQ notes that some SRAM transfers include padding and that VisualBoyAdvance battery-import functions distinguish formats. Work on copies; do not truncate a save simply because another game uses a smaller size. [Preserved EZ-Flash II PowerStar FAQ](https://www.gameboy-advance.net/flash_card/manual/ez-flash-2-powerstar-7-faq.htm)

Early Client also uses **`.ezf`**, a container holding the program image and its save. `Backup Current ROM` still produces an EZF container if a different extension is typed; renaming it does not create a raw `.gba` or `.sav`. A save-only operation can instead produce `.sav`, or update the save section of an existing matching EZF. [Original manual, Backup items 1–4](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm).

The retailer's June 14, 2002 listing already describes separate **`.sav` backup/write under Client 1.04**, alongside its EZF handling. That is an early documented coexistence of the formats, not an exact 1.04 release date or a rule that an arbitrary container can be imported as raw save data. [Retailer 1.04 history block](http://web.archive.org/web/20020614032954id_/http://www.romman.net:80/gbx/default.asp?content=ez_soft).

**Version boundary:** Client 1.08 dated December 5, 2002 explicitly removes EZF support. Keep the original client and container backup together; do not apply the early manual's EZF operations to a later client that no longer supports them. [Original 1.08 changes](http://web.archive.org/web/20021208040127id_/http://www.ezflash.com.cn:80/download.htm).

<a id="20128"></a>
## [20128] Save Backup and Restoration

1. Export the current in-game save before changing games, replacing a battery, updating software or repairing storage.
2. Keep an untouched copy and a second dated copy on another device.
3. Associate each file with the exact game and ROM revision.
4. Restore a copy through the correct client or documented save location.
5. Load the game and verify progress before replacing any other backup.

**Never delete or overwrite the only copy of a save.** Save states and normal battery saves are different formats. See [save management](../../Docs/Save.md).

The original EZWriter 2.03 article warns that VBA can rewrite an imported battery save on exit. Convert a copy and retain the untouched cartridge export; matching filenames alone is not a universal format conversion. [Original save-conversion warning](http://web.archive.org/web/20030702163725id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=260&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0).

In early Client, `Backup Only All Savers` can modify an existing matching `.ezf` in the configured ROM directory instead of creating a new `.sav`. Copy that entire directory first, then export into a separate working copy. For current-save backup, do not select an unrelated `.ezf`: the manual warns this damages its contents. `Update Only All Savers` cannot compare file age and may replace newer cartridge progress with an older PC save. Prefer a checked per-game restoration after exporting the current cart save. [Original manual, Update item 2 and Backup items 3–4](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm).

<a id="20129"></a>
## [20129] Cheat Support

Client-applied cheats and Game Hunter/CHT/VBA-related workflows are documented for II; compatibility differs by client and game. For I, client cheat functions are documented but a complete per-revision test matrix is Unknown. These are not Omega `.cht` files guaranteed to work unchanged. [Preserved EZ-Flash II feature and manual index](https://www.gameboy-advance.net/flash_card/ez-flash-2-powerstar.htm); [Contemporary EZClient 3.08/3.09 changelogs, 2004-08-27](https://tweakers.net/downloads/7149/ezclient-309.html)

<a id="20130"></a>
## [20130] Theme Support

EZClient can compile a menu background and startup logo into EZLoader. The manufacturer's recovered 3.02 history describes BMP input at **240×160** in 16/24/32-bit BMP variants. This is an old client input requirement, not proof any arbitrary modern BMP encoding works. Loader/logo/SMS data consumes ROM space. [Original package history](http://web.archive.org/web/20051224020640/http://www.ezflash.cn:80/zip/ezc312.zip).

Preserve the working loader and saves before rebuilding. There is no verified runtime `THEMES` directory or interchangeable Omega skin format for the original loader. Modern II Writer's light/dark custom menu is a separate community implementation.

<a id="20131"></a>
## [20131] Thumbnail Support

Unsupported in the documented stock menu. Omega thumbnail folders and image specifications do not apply to this cartridge.

<a id="20132"></a>
## [20132] Save State Support

The original manufacturer comparison captured February 7, 2005 marks **Instant Save unavailable for I**, while marking it available for III. No later stock I implementation was verified. SMS normal-save backup and an emulator's own states are separate features. The comparison's HTML and the later recovered prohibition/check icons were inspected; no hardware state engine was tested. [Original comparison](http://web.archive.org/web/20050207220016id_/http://www.ezflash.cn:80/productc.asp).

<a id="20133"></a>
## [20133] Soft Reset Support

Optional EZClient-patched reset is documented by the [contemporary I/II FAQ](http://web.archive.org/web/20060623170006/http://www.sosuke.com:80/ezflash/wiki/index.php/EZFlash_II_FAQ): **R+A+B+Select+Start** returns to EZLoader; **A+B+Select+Start** resets the game. These combinations apply only when the corresponding patch is installed and working. The original May 2003 manufacturer note instead describes four-key loader return on newer I hardware, limited to games that support it. Match the installed hardware/client documentation rather than applying one historical key combination to every I unit. [Original newer-I reset description](http://web.archive.org/web/20030612180945id_/http://ezflash.cn:80/ReadNews.asp?NewsID=244&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0). BOMA is an alternative historical reset patch with its own compatibility limits. Try an unmodified launch while diagnosing crashes or link problems.

The [manufacturer FAQ preserved on April 6, 2004](http://web.archive.org/web/20040406191842id_/http://www.ezflash.cn:80/showfaqe.asp?id=23) independently records the five-key loader return and four-key game reset described by the later community FAQ. This strengthens their documentary provenance; the undated answer does not identify the exact client/hardware transition from the earlier four-key maker instructions.

<a id="20134"></a>
## [20134] Sleep Mode Support

Unverified as a universal stock feature for I/II. A game's own sleep mode is separate from a client-injected feature. Do not use III or EZ4 GSS instructions without evidence for this loader.

<a id="20135"></a>
## [20135] Rumble Support

Unsupported as a built-in cartridge feature. Do not confuse this cartridge with the EZ-Flash 3-in-1 expansion pack.

<a id="20136"></a>
## [20136] Link and Multiplayer Compatibility

GBA link operation depends on the game, save patch and hardware connection. Test a clean game without optional patches first. The DS and DS Lite have no GBA link-cable connector, so running a GBA game in Slot-2 does not give those consoles GBA cable multiplayer. A complete game-by-game compatibility matrix was not located.

<a id="20137"></a>
## [20137] Emulation Support

GBA emulator executables or client-built emulator compilations are required for non-GBA systems. A GB or NES file alone is not native GBA software. Emulator save containers may differ from native cartridge saves. [Preserved EZ-Flash II feature and manual index](https://www.gameboy-advance.net/flash_card/ez-flash-2-powerstar.htm)

<a id="20138"></a>
## [20138] Homebrew Compatibility

Use a GBA executable intended for real hardware. A homebrew program can require its own save patch or filesystem support; the fact that commercial games load does not establish compatibility with every application. Test a copy of existing saves and retain the developer's original readme.

<a id="20139"></a>
## [20139] Additional Features

The Savegame Management System (SMS) can keep additional normal-save copies on the cartridge when configured in the client. This consumes cartridge space and does not replace an external backup. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20140"></a>
## [20140] Known Issues

Community Reported: writer/client driver mismatches, intermittent cartridge detection, obsolete online update services and battery depletion. Similar symptoms can have several causes. Do not describe all units as defective. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20141"></a>
## [20141] Limitations

The entire game library must fit the fixed NOR capacity, including loader overhead. Transfers require a compatible writer and legacy driver. No hot-swappable storage, in-menu download service, hardware rumble or Omega thumbnail system. Modern OS support and exact battery replacements remain revision-specific.

<a id="20142"></a>
## [20142] Troubleshooting

| Symptom | Reversible diagnosis | Next step |
| --- | --- | --- |
| Writer absent | Inspect cable, USB port and matching package driver | Test a known-compatible Windows environment |
| Wrong capacity | Reseat with power off; verify writer revision | Do not format or write until identified |
| Intermittent detection | Check contacts and stable USB connection | Export immediately once reads are reliable |
| Game fails after rewrite | Test without optional patches | Restore previous working loader/package |
| Save lost after shutdown | Export any surviving save; examine battery | Identify charging circuit before replacement |

The client's obsolete online updater is not a dependable recovery mechanism. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20143"></a>
## [20143] Hardware Repairs

Start by cleaning accessible contacts with the console off and checking the shell and connectors. Back up saves before opening the cartridge. A board photograph, component marking and measured fault are needed before selecting a replacement part. No complete manufacturer repair schematic was located. Do not treat a blank screen alone as proof that a particular chip has failed.

<a id="20144"></a>
## [20144] Frequently Asked Questions

**Can I add a larger memory card?** No; storage is fixed onboard NOR.

**Is EZF-Advance the same cartridge?** No. Similar historical names do not make clients, cables or firmware interchangeable.

**Does a dead battery erase ROMs?** NOR retains programmed games without the save battery, but save retention can fail. Back up any surviving saves before repair.

<a id="20145"></a>
## [20145] Related Guides

[Setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [directory structures](../../Docs/Directory_Structure.md), [tools](../../Docs/Recommended_Tools.md), [troubleshooting](../../Troubleshooting/README.md), [glossary](../../Docs/Glossary.md).

[Authentic photographs and identification references](../../Resources/Images/Legacy.md#1561). Photograph coverage is specific to the pictured units.

<a id="20146"></a>
## [20146] Sources

- [Original manufacturer product/capability comparison, February 2005 capture](http://web.archive.org/web/20050207220016id_/http://www.ezflash.cn:80/productc.asp).
- [Romman.net stock notice, June 5, 2002 capture](http://web.archive.org/web/20020605064122id_/http://www.romman.net:80/index.asp) and [June 6 product page](http://web.archive.org/web/20020606065952id_/http://www.romman.net:80/gbx/): contemporary retailer-origin reports, not manufacturer announcements or independently checked transactions.
- [Romman.net early Client history and 1.05 package listing, June 14, 2002 capture](http://web.archive.org/web/20020614032954id_/http://www.romman.net:80/gbx/default.asp?content=ez_soft): retailer-origin text; listed payload bytes remain unrecovered.
- [Original-host English Client 2.00a beta package, extracted for static inspection](http://web.archive.org/web/20030409065805id_/http://www.ezflash.com.cn:80/download/Client200aEng.rar).
- [Historical research: original EZ-Flash I, II and III](https://gbasp.ru/ezflashhistory1-en.html).
- [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html).
- [SimonB, EZ-Flash 2 Power Star review, 2004-07-28](https://www.gbadev.org/index.php?showinfo=1285).
- [Preserved EZ-Flash II PowerStar feature description](https://www.videogameobsession.com/videogame/hk/EZFlashII/index.htm).
- [Preserved EZ-Flash II PowerStar FAQ](https://www.gameboy-advance.net/flash_card/manual/ez-flash-2-powerstar-7-faq.htm).
- [Preserved EZ-Flash II feature and manual index](https://www.gameboy-advance.net/flash_card/ez-flash-2-powerstar.htm).
- [Contemporary EZClient 3.08/3.09 changelogs, 2004-08-27](https://tweakers.net/downloads/7149/ezclient-309.html).
- [Manufacturer download directory, browser listing checked 2026-12-30](https://www.ezflash.cn/download/).

Evidence labels apply to the claim beside the citation. A manufacturer description reproduced by another site is preserved official material, not a newly tested result. Contemporary reviewer tests are attributed to the reviewer. Unsourced earlier guide claims were not carried forward as established facts.

Original author/manufacturer sources: [Borden 2002 homepage](http://web.archive.org/web/20020927031630id_/http://www.ezflash.com.cn:80/), [Caibird-BDN manual V1.05](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm), [Chinese manual capture](http://web.archive.org/web/20021017102108id_/http://www.ezflash.com.cn:80/help.htm), [Classic/Transparent client directory](http://web.archive.org/web/20021208130854id_/http://www.ezflash.com.cn:80/download_eng.htm), [earlier Chinese client directory](http://web.archive.org/web/20021017101140id_/http://www.ezflash.com.cn:80/download.htm). Independent hardware notes: [Reiner Ziegler](https://reinerziegler.de.mirrors.gg8.se/GBA/gba.htm). These documents establish historical behavior and specifications within their stated scope; availability by capture is distinct from first release.

<a id="20147"></a>
## [20147] Last Verified Date

General documentary review: **2026-12-29**. Follow-up source and photograph records retain their individual review dates. Original manufacturer pages and selected archives were recovered during the audit; unretrieved material is identified at the relevant source. This is documentation research, not hardware testing or certification of every download. Remaining unknowns are recorded above.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Next Section: EZ-Flash II](2003_EZ-Flash_II.md)

Targeted PCB/photo follow-up: 2026-12-30. The earlier category review date remains separate; no hardware execution was performed.

Targeted Client 2.00a extraction/resource follow-up: **2026-12-30**. The earlier tar filter limitation was resolved with the existing extractor; no historical software was executed.

Targeted original manufacturer capability-comparison review: **2026-12-30**. The documented 2005 stock-state classification does not establish every later unofficial implementation.

Targeted original-I availability provenance review: **2026-12-30**. A contemporary retailer stock report now supplies the June 5 capture bound; the exact first sale and secondary May/June 2 dates remain unverified by a dated original notice or transaction record.

Targeted early-client source follow-up: **2026-12-30**. The June 14 retailer listing moves the known 1.05/history bound earlier, with 1.04 separate-save handling explicitly scoped. No early client/driver payload was recovered or executed in this follow-up.
