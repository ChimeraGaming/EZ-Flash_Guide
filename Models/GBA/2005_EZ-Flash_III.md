<a id="20300"></a>
# [20300] EZ-Flash III

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|                       ___   ___   ___                        |
|                      |_ _| |_ _| |_ _|                       |
|                       | |   | |   | |                        |
|                       | |   | |   | |                        |
|                      |___| |___| |___|                       |
|                                                              |
|                         EZ-FLASH III                         |
|                   MODEL REFERENCE [20300]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable Models: EZ-Flash III; only the revisions identified below.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash II](2003_EZ-Flash_II.md) | [Next Section: EZ-Flash IV](2005_EZ-Flash_IV.md)

Each category is evaluated separately. **Unknown** means no reliable value was located; **Unverified** means a claim or compatibility question remains unresolved. No hardware testing was performed for this guide.

Page contents:

- [20301] [Overview](#20301)
- [20302] [Product History](#20302)
- [20303] [Release Date](#20303)
- [20304] [Hardware Revisions](#20304)
- [20305] [Cartridge Identification](#20305)
- [20306] [PCB Identification](#20306)
- [20307] [Supported Consoles](#20307)
- [20308] [Supported Game Systems](#20308)
- [20309] [Technical Specifications](#20309)
- [20310] [Hardware Components](#20310)
- [20311] [Memory Specifications](#20311)
- [20312] [Storage Compatibility](#20312)
- [20313] [Battery Information](#20313)
- [20314] [Power Consumption](#20314)
- [20315] [Real-Time Clock](#20315)
- [20316] [Firmware History](#20316)
- [20317] [Kernel History](#20317)
- [20318] [Official Downloads](#20318)
- [20319] [Required Software](#20319)
- [20320] [Initial Setup](#20320)
- [20321] [Firmware Installation](#20321)
- [20322] [Firmware Recovery](#20322)
- [20323] [Directory Structure](#20323)
- [20324] [Installing Games](#20324)
- [20325] [Launching Games](#20325)
- [20326] [Save Management](#20326)
- [20327] [Save File Formats](#20327)
- [20328] [Save Backup and Restoration](#20328)
- [20329] [Cheat Support](#20329)
- [20330] [Theme Support](#20330)
- [20331] [Thumbnail Support](#20331)
- [20332] [Save State Support](#20332)
- [20333] [Soft Reset Support](#20333)
- [20334] [Sleep Mode Support](#20334)
- [20335] [Rumble Support](#20335)
- [20336] [Link and Multiplayer Compatibility](#20336)
- [20337] [Emulation Support](#20337)
- [20338] [Homebrew Compatibility](#20338)
- [20339] [Additional Features](#20339)
- [20340] [Known Issues](#20340)
- [20341] [Limitations](#20341)
- [20342] [Troubleshooting](#20342)
- [20343] [Hardware Repairs](#20343)
- [20344] [Frequently Asked Questions](#20344)
- [20345] [Related Guides](#20345)
- [20346] [Sources](#20346)
- [20347] [Last Verified Date](#20347)

<a id="20301"></a>
## [20301] Overview

The EZ-Flash III combines an onboard NAND game library, PSRAM for loading and NOR for persistent executable storage. It uses EZ3Manager and a USB writer, not a memory card. Its normal saves and Instant Save states are separate data. [Opium, tested EZ-Flash III 1 Gbit review, 2005-03-13](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)

<a id="20302"></a>
## [20302] Product History

III moved the line beyond fixed NOR compilations by adding NAND library storage, compression and Instant Save. Later software added a separate DS loader. This was a GBA product with historical DS support, not a Slot-1 card. [Opium, tested EZ-Flash III 1 Gbit review, 2005-03-13](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/); [DS Database, tested EZ-Flash III 8 Gbit review, 2007-12-25](https://dsdatabase.org/ezflashiii.html)

<a id="20303"></a>
## [20303] Release Date

The recovered manufacturer announcement is explicitly dated **2004-09-10 15:41:34**, titled EZ-FLASH 3 released. This verifies the announcement day previously supported only by secondary history. It does not establish the first shipment or first sale in every region. [Original announcement, captured 2004-09-14](http://web.archive.org/web/20040914003341/http://www.ezflash.cn:80/shownewse.asp?id=30).

A [Winsunx retailer advertisement captured **2004-09-16**](http://web.archive.org/web/20040916094550id_/http://www.winsunx.com:80/index.php?mod=productID_72) names EZ Flasher III - 1GB at US$138 and claims usual dispatch within 24 hours. This establishes advertising and a dispatch claim by that capture, not the advertisement's original publication day, an observed transaction or shipment, or the exact first sale. Actual first sale/shipment remains **Unknown**.

A later 1 Gbit retail offer was reported on **2004-12-04** in a contemporary discussion; the following reply reproduces its specification. Opium's independent hardware review is dated **2005-03-13**. These are separate offer/review milestones. The retained 2005 filename preserves existing links. [December 2004 discussion](https://gathering.tweakers.net/forum/list_messages/942567/1); [Opium's 1 Gbit review](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/).

**2Gb capacity-specific index record:** the [Chinese maker news index captured September 1, 2005](http://web.archive.org/web/20050901002800id_/http://www.ezflash.cn:80/newsc.asp) links **EZ3 2Gb 上市** to `shownewsc.asp?id=72` and labels it **2005-7-6 10:28:09**. The [August 28 download-index capture](http://web.archive.org/web/20050828162531id_/http://www.ezflash.cn:80/downloadc.asp) separately preserves the same title/link. The Chinese article body, displayed timezone and immutable first-publication time remain unestablished; this is not first-sale, shipment, manufacture or fitted-component proof. The [July 29 owner-receipt report](https://gbadev.net/forum-archive/thread/13/3303.html) remains a separate attributed receipt-based bound. [Index review and limits](../../Resources/Research/Legacy_Research_Log.md#16366).

The separately preserved [full English notice, **EZ3 2Gb out**](http://web.archive.org/web/20050810081817id_/http://www.ezflash.cn:80/shownewse.asp?id=73), labels itself **2005-7-6 10:35:48** and advertises **2 Gbits (256 Mbytes)** of EZ-Disk. This English body was newly examined after the index follow-up; the Chinese article body remains unrecovered. The two localized times have no established timezone and are kept separate.

Its nearly **4 Gbits** wording describes compression marketing, not a larger fitted device or guaranteed usable capacity. The final dealer sentence inconsistently names **EZ2 2Gb**; the headline and main introduction identify **EZ3**. That inconsistent line does not establish a 2 Gbit EZ-Flash II. No first transaction, manufacture date, fitted-part inventory or save format follows. [Full-notice scope and source correction](../../Resources/Research/Legacy_Research_Log.md#16367).

<a id="20304"></a>
## [20304] Hardware Revisions

1, 2, 4 and 8 Gbit NAND versions are documented. WikiTemp records an `EZ395 2005.12` PCB on 4/8 Gbit examples and reports early software/board compatibility differences. Treat those as Community Reported until the exact board and package are matched. A 512 Mbit variant is mentioned in retrospective material but lacks equivalent identification evidence here. [WikiTemp EZ-Flash III revision and save notes](https://wiki.gbatemp.net/wiki/EZ-Flash_III)

<a id="20305"></a>
## [20305] Cartridge Identification

Typically a translucent orange standard-size GBA cartridge, with capacity printed on the label and a separate EZ-Writer II. The 8 Gbit package was independently reviewed in 2007. Label capacity means bits, not bytes. [DS Database, tested EZ-Flash III 8 Gbit review, 2007-12-25](https://dsdatabase.org/ezflashiii.html)

An original Chinese installation-manual photograph shows the amber USB writer with cable and green status LED; adjacent driver screens name EZ-Writer2. The photograph has no readable underside type label or chip markings. Use its primary context as a reference, without treating shell color as proof of Writer2/Writer3 identity. [Original package/manual](http://web.archive.org/web/20060108201143/http://www.ezflash.cn:80/zip/ez3managerv1.zip); [embedded-figure evidence](../../Resources/Research/Claims/legacy_images.json).

<a id="20306"></a>
## [20306] PCB Identification

Community Reported: `EZ395 2005.12` on documented 4/8 Gbit boards. Photograph both faces and compare memory markings. The board date is not the product's initial release date. [WikiTemp EZ-Flash III revision and save notes](https://wiki.gbatemp.net/wiki/EZ-Flash_III)

<a id="20307"></a>
## [20307] Supported Consoles

GBA, GBA SP, Game Boy Micro and DS/DS Lite GBA mode. DS mode additionally needs compatible boot hardware/software such as an appropriate PassMe/EZ-Pass or FlashMe arrangement; a GBA-slot cart cannot fit DSi/3DS. [DS Database, tested EZ-Flash III 8 Gbit review, 2007-12-25](https://dsdatabase.org/ezflashiii.html)

<a id="20308"></a>
## [20308] Supported Game Systems

Native GBA executables. Historical native DS-mode loading is conditional on the loader and boot environment. Non-GBA/DS systems require a suitable emulator, not direct execution of `.gb`, `.gbc` or `.nes` files.

<a id="20309"></a>
## [20309] Technical Specifications

NAND is a library, not the memory from which GBA code executes. PSRAM provides temporary fast loading; NOR retains installed games. The loader occupies a separate flash region. The installed NAND capacity must be checked for the cartridge in hand. [Opium, tested EZ-Flash III 1 Gbit review, 2005-03-13](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)

<a id="20310"></a>
## [20310] Hardware Components

NAND, PSRAM, NOR, loader flash, save retention memory, RTC/battery circuitry and cartridge interface; external USB writer. Original developer software includes read/write, erase and verify operations, but software names alone are not a chip-level bill of materials. [Original developer EZ3Manager source](https://github.com/ez-flash/ez3manage)

<a id="20311"></a>
## [20311] Memory Specifications

| Area | Documented capacity | Role |
| --- | --- | --- |
| NAND/EZ-Disk | 1/2/4/8 Gbit variants | 128/256/512 MiB/1 GiB nominal library |
| PSRAM | 128 Mbit (16 MiB) | Volatile game loading |
| NOR/Fast | 256 Mbit (32 MiB) | Persistent games |
| Loader flash | 32 Mbit (4 MiB) | Boot/menu |
| Save SRAM | 2 Mbit (256 KiB), manufacturer 2005 FAQ | Historical III value; every later capacity/PCB not physically qualified |

The 1 Gbit review reports reserved NAND space for saves. Usable library capacity is therefore smaller than the chip label. [Opium, tested EZ-Flash III 1 Gbit review, 2005-03-13](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/); [WikiTemp EZ-Flash III revision and save notes](https://wiki.gbatemp.net/wiki/EZ-Flash_III)

The [manufacturer's 2005-11-23 FAQ](http://web.archive.org/web/20060222131426id_/http://www.ezflash.cn:80/en/article.asp?id=15) explicitly includes III among its 2 Mbit SRAM cartridges. This is stronger than an unresolved-density label, but does not identify every later fitted chip.

The GBA loader actually extracted from [the captured 2.22 package](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar) also describes **2 Mbit SRAM** in its embedded help. This independently checks another manufacturer artifact against the FAQ, without measuring fitted chips. The same help retains old 1 Gbit example wording; it must not be read as an exhaustive capacity/revision specification.

For the explicitly named **EZ3-2G** SKU, a [Kick Trading retailer listing captured October 23, 2005](http://web.archive.org/web/20051023080909id_/http://www.kicktrading.ca:80/product_info.php?cPath=24&products_id=38) advertises a **256 Mbit standard-flash region** and separate **32 Mbit loader flash**. Its SMS description places save copies within EZ-Disk, selectable before launch and deletable on GBA. This is retailer-advertised context for the 2G listing, not a fitted NOR specification or completed backup. It names no save directory or raw format. The displayed July 18 catalog-addition date is not proof of first sale. [Source and remaining limits](../../Resources/Research/Legacy_Research_Log.md#16363).

<a id="20312"></a>
## [20312] Storage Compatibility

Fixed onboard NAND and NOR. No SD/microSD. FAT32/exFAT or cluster settings on a PC cannot add storage compatibility.

<a id="20313"></a>
## [20313] Battery Information

A rechargeable retention battery is documented. It preserves pending save data across shutdown. Exact chemistry, voltage and replacement part by PCB revision: Unknown. Do not install a primary CR cell in a circuit that charges it. The historical initial-charge instruction is not a guarantee that a decades-old cell is safe or healthy. [WikiTemp EZ-Flash III revision and save notes](https://wiki.gbatemp.net/wiki/EZ-Flash_III)

<a id="20314"></a>
## [20314] Power Consumption

Unknown in mA under a documented, comparable test. No measurement was performed for this guide. Product power-saving descriptions do not establish handheld battery runtime; console model, screen modifications, volume and battery condition change the result.

<a id="20315"></a>
## [20315] Real-Time Clock

Supported in the independently reviewed GBA feature set. Exact RTC IC and backup circuit by board revision: Unknown. Clock-dependent game problems should be investigated separately from file corruption. [Opium, tested EZ-Flash III 1 Gbit review, 2005-03-13](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)

<a id="20316"></a>
## [20316] Firmware History

EZ3 OS/EZPDA is written through the manager to the cartridge's loader region. It is separate from the Windows program, USB driver and DS loader. No SD-based updater applies. A complete mapping of all OS versions to board/capacity revisions is still Unknown. [Expanded component and release history](Kernel_Updates/2005_EZ-Flash_III.md).

The captured 2.22 package has separate GBA and NDS loader files. Its NDS member contains a literal **`[SD]NDSLoader V1.72`**, while the companion client still names NDS OS 1.04. Neither label is a hardware-observed installed version. The package's GBA loader is byte-identical to the captured 2.10/2.20 GBA members; its public version number was not established. [Actual captured package](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar); [member hashes and exact offsets](../../Resources/Research/Claims/legacy_packages.json).

<a id="20317"></a>
## [20317] Kernel History

EZ3Manager is the PC application. The recovered history includes original-host packages and dated community records for intermediate 1.10/2.00/2.01/2.02/2.03/2.04/2.06/2.07 branches, plus later betas/fixes and 2.21/2.22. English and Chinese manufacturer indices both date the 2.06 announcement to **2005-08-23**, with separate localized timestamps; the full notices and original package bytes remain missing. A filename alone cannot date a release. Capture dates, edited mirror posts and stale embedded version fields are distinguished in [the software history](Kernel_Updates/2005_EZ-Flash_III.md#51101).

A separate [Winsunx-distributed `ez3manager20.zip`, captured **2005-11-08**](http://web.archive.org/web/20051108220803id_/http://www.winsunx.com:80/GBABACKUP/ez3manager20.zip), contains compiled **EZManager 2.0** labels while its static PE file/product version remains **1.0.0.1**. It is retailer-hosted evidence, not authenticated untouched manufacturer first-release bytes. The manufacturer's February 4 announcement, August 31 retailer listing, November 8 archive capture and internal ZIP timestamps are separate observations. The bundled loader's public OS version was not established. This static inspection does not qualify every writer/board/host or resolve the missing 2.06/2.21 payloads. [Package and date details](Kernel_Updates/2005_EZ-Flash_III.md#51101).

<a id="20318"></a>
## [20318] Official Downloads

Current original entry point: [manufacturer downloads](https://www.ezflash.cn/download/); its Legacy tab was read through the ordinary browser on December 30 and retains the 2.22 listing. The actual [archived manufacturer directory](http://web.archive.org/web/20161106144955/http://www.ezflash.cn:80/download/) identifies `ez3manager222.rar`. The [original-host package](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar) was retrieved and successfully extracted for static inspection, SHA-256 `c3cc900dd9d65fc60b0aa84d4146d528af9320fc77c2f859f8dc7b8195398daa`.

Its manifest has `New_EZManage.exe`, `sysbin/loader_GBA.bin`, `sysbin/loader_NDS.bin`, USB drivers and `EZ_Mode.exe`. Original [EZ3Manager source](https://github.com/ez-flash/ez3manage) is separately available. Static package/source inspection is not execution testing or proof that every board accepts the package.

The 2.22 manifest contains no readme or MHT manual. Its client title identifies 2.22, while an About label says 2.02 and PE fields say 2.09 Beta1. A complete package and a correct version field are different questions; preserve the matched captured components and do not select a loader solely from a stale label.

<a id="20319"></a>
## [20319] Required Software

EZ3Manager, matching EZ-Writer driver, the writer and its USB cable. Keep `sysbin`, OS, skin and language resources together. Original source includes legacy Windows/MFC code; modern 64-bit driver support was not verified. [Original developer EZ3Manager source](https://github.com/ez-flash/ez3manage)

<a id="20320"></a>
## [20320] Initial Setup

1. Identify the NAND capacity and writer.
2. If the existing EZPDA starts, let its pending SRAM-to-NAND save backup finish without holding `L`, then preserve the cartridge contents.
3. Install a complete matching manager/driver package in a compatible Windows environment.
4. Connect directly to a stable USB port and confirm correct detection.
5. Export all readable normal saves, numbered save copies and Instant Save data, including files outside `Saver` where present.
6. Install/repair the OS only if needed, after backups.
7. Transfer one GBA test program and confirm that the menu launches it.

The [original English manual, Console usage](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip) requires the next EZPDA startup to copy pending RAM progress into storage. If the existing OS cannot start, preserve every readable file; a NAND export alone does not establish that the latest pending SRAM progress was backed up.

A repeated format prompt or incorrect capacity is a reason to stop and investigate, not evidence that a format is safe.

**Verify individual Read exports.** The [inspected manager source](https://github.com/ez-flash/ez3manage/blob/a4383bae7931fc53eb2c96cb57866c9502b2e5e0/new_ezmanagedlg.cpp#L4321-L4407) takes the first selected entry for the shown **Read** command; it does not loop over every highlighted row. Export individual files and confirm each expected output instead of assuming that a multi-selection was fully copied. This source observation does not restrict the separate **Backup Saver Folder** workflow or prove every retail build behaves identically. The shown read does not check completion, so file length alone is not a successful-transfer test.

<a id="20321"></a>
## [20321] Firmware Installation

Use EZ3Manager's cartridge OS functions after confirming the hardware. Back up NAND files and saves before changing OS/loader resources. Keep power and USB stable until completion. Successful installation means the GBA menu opens and the cartridge reports its correct capacity.

<a id="20322"></a>
## [20322] Firmware Recovery

First try stable detection with the matching driver, cable and writer. Export what can be read. Manager source includes diagnostic/erase/verify functions; those may be destructive. A utility named `EZ3Check` in an archive is not permission to erase the only recoverable saves. No universal recovery process for all board revisions was verified. [Original developer EZ3Manager source](https://github.com/ez-flash/ez3manage)

<a id="20323"></a>
## [20323] Directory Structure

```text
PC package (2.22 manifest):
    New_EZManage.exe
    EZ_Mode.exe
    USB_Drivers/
    langdata/
    sysbin/loader_GBA.bin
    sysbin/loader_NDS.bin
Cartridge logical regions:
    EZ-Disk (NAND library)
    Saver/               # automatic and numbered normal saves
    NOR/Fast games
    Boot/OS region
```

The [original English manual](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip) describes the early EZ-Disk as FAT16 with 8.3 filenames. This does not mean a user should mount it as an ordinary removable card or format it in a generic disk tool. The manager controls its internal storage. Names/files vary by release; earlier packages use `loader.bin`, later ones split GBA/NDS loaders.

<a id="20324"></a>
## [20324] Installing Games

Use EZ3Manager to add GBA files to NAND or NOR. Choose save patching and optional compression/features for the game. Back up before rewriting. Keep uncompressed originals on the PC. A game larger than 16 MiB cannot run from the 16 MiB PSRAM just because its compressed file fits in NAND. [Opium, tested EZ-Flash III 1 Gbit review, 2005-03-13](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)

<a id="20325"></a>
## [20325] Launching Games

The [original English EZPDA manual](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip) documents **A** for a hard-reset launch and **L+A** for a faster software-reset launch with lower compatibility. These are III launch controls, distinct from IV GSS. If a game fails, test the standard hard-reset path with cheats/Instant Save disabled. Games above 16 MiB exceed the PSRAM and belong in the 32 MiB NOR region; NAND library capacity does not enlarge PSRAM.

<a id="20326"></a>
## [20326] Save Management

The [original English manual](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip), Console usage, explicitly says a pending RAM save is backed up on the next EZPDA start; **L** skips that backup. Save in-game, wait for completion, restart normally and allow backup before changing games or exporting. Battery loss can destroy progress that was not yet copied to NAND.

The manual describes automatic `.sav` and numbered `.s01` through `.s99` normal-save copies. Within the relevant EZ-Disk/save view, **L+R**, position selection and **A** store the current RAM save; selecting a save file and **A** loads it. This is normal-save slot management, separate from Instant Save states. Preserve every numbered file when exporting the Saver directory.

The older English manual and the captured 2.22 GBA loader's embedded help differ on the numbered-save shortcut: the manual says **L+R**, while the help says **START** in the Saver view. The manuals were reused unchanged across several packages, and embedded help can also retain older text. Confirm the installed loader's prompts and preserve external copies before a save-slot operation; neither shortcut is asserted as universal. [Captured loader/help](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar).

<a id="20327"></a>
## [20327] Save File Formats

Normal game data uses `.sav`; the original manual also documents `.s01` through `.s99` manual copies. They are not the same as `.inv` Instant Save data identified by [FAST6191's edited original FAQ](http://web.archive.org/web/20070228123519id_/http://ezflash.sosuke.com/viewtopic.php?t=173) and [community revision notes](https://wiki.gbatemp.net/wiki/EZ-Flash_III). File size depends on the game/save configuration. Do not pad, truncate or rename a state file into a normal save merely to satisfy a guessed fixed size. [Original manual](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip).

A [self-identified 2Gb owner](https://web.archive.org/web/20140917145934id_/http://gbatemp.net/threads/where-does-ez3-store-game-saves.57214/#post-729958) initially asks about retained progress after formatting with no visible saver files, then [reports saving/restoring `.sav` files](https://web.archive.org/web/20140917145934id_/http://gbatemp.net/threads/where-does-ez3-store-game-saves.57214/#post-730690) on August 8, 2007. This is owner-reported filename/use context, not verified raw encoding, byte length, file location, state format or a PC-export destination. The installed client/loader was not reported; a later 2.08 suggestion was not confirmed.

<a id="20328"></a>
## [20328] Save Backup and Restoration

1. Let the existing working EZPDA finish pending SRAM backup without holding `L`, then export the current normal, numbered and state data before changing games, replacing a battery, updating software or repairing storage. [Original manual, Console usage](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip).
2. Keep an untouched copy and a second dated copy on another device.
3. Associate each file with the exact game and ROM revision.
4. Restore a copy through the correct client or documented save location.
5. Load the game and verify progress before replacing any other backup.

**Never delete or overwrite the only copy of a save.** Save states and normal battery saves are different formats. See [save management](../../Docs/Save.md).

**Include state files outside `Saver` where present.** The original Chinese manual's EZ-Disk screenshot shows a root-level `.inv` example alongside `Saver`. Exporting the entire readable EZ-Disk avoids omitting that kind of state file. The displayed 512 KBytes is one sample, not a required size for every state. [Original package/manual screenshot](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip).

**Capacity-identified 8 Gbit example:** the [original DS Database review](https://dsdatabase.org/ezflashiii.html) links an [EZManager 2.22 / driver 1.54 screenshot](https://web.archive.org/web/20160613094022id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/untitled12.jpg) showing a `1024MB EZ-DISK` footer, capital-S `Saver` folder and separate root `.inv` entries labelled `512 KBytes`. A [second capture](https://web.archive.org/web/20160613093558id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/untitled1-1.jpg) repeats the listing but only shows a transfer at 71%. These are visible software examples from the reviewed capacity, not parsed file formats, completed-transfer proof, fitted memory measurements or every-loader qualification. The folder contents and raw-save wrappers remain unshown.

<a id="20329"></a>
## [20329] Cheat Support

The [original manual](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip) documents selecting a compatible `.cht` file in the manager and patching the game. Optional cheats and Instant Save depend on XCODE and enable software reset as part of their patch path. In-game **L+R+Start** enables cheats and **L+R+Select** disables them. Disabling a cheat does not necessarily undo values it has already changed in the game save. Test an untouched normal-save copy and clean launch when diagnosing compatibility.

<a id="20330"></a>
## [20330] Theme Support

The original EZ3Manager package contains `SoftCrystal.ssk` and `SkinPlusPlusDLL.dll`; source code loads these into the **Windows application** with `InitializeSkin`. Those files are evidence for PC-client appearance, not a GBA-menu skin format. The earlier guide's inference from those resources was too broad. [Original client implementation](https://github.com/ez-flash/ez3manage/blob/master/new_ezmanage.cpp).

Cartridge skins use a separate workflow: the manufacturer's **2004-11-23 EZPDA ROMBuilder instructions** specify 24-bit BMP resources under `/.shell/bmp`, retaining exact names/dimensions, a matching `RomBuildPro.rom`, and a compiled `loader.bin` no larger than 4 MiB. They explicitly require backing up the original loader. [Original ROMBuilder instructions](http://web.archive.org/web/20041124174336/http://www.ezflash.cn:80/shownewse.asp?id=46).

The [later Sosuke guide](http://web.archive.org/web/20070217035026/http://ezflash.sosuke.com:80/about11.html) names output `loader_GBA.bin`, retaining `loader.bin` for 2.08 and earlier. This changes cartridge OS code; export saves and retain the complete original package. A documented historical workflow does not qualify every board/OS combination. Omega `.skn` and thumbnail folders are separate formats.

<a id="20331"></a>
## [20331] Thumbnail Support

Unsupported in the documented stock menu. Omega thumbnail folders and image specifications do not apply to this cartridge.

<a id="20332"></a>
## [20332] Save State Support

Supported through the manager's **Instant Save** option for compatible patched GBA games. The [original manual](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip) gives **L+R+Select+B** to save and **L+R+Select+A** to load. Grayed-out options can mean missing XCODE support. Community records identify `.inv` state data. Keep ordinary in-game saves as the primary backup; state compatibility across ROM revisions, patches and OS updates is not guaranteed.

The original **Manager 2.0 announcement dated 2005-02-04** explicitly introduces this feature and warns that it does not work with every game. It must not be assumed present in the original 2004 beta/1.x software. [Manufacturer 2.0 announcement](http://web.archive.org/web/20050204153610id_/http://www.ezflash.cn:80/shownewse.asp?id=57).

<a id="20333"></a>
## [20333] Soft Reset Support

Optional patched reset is documented in [the original manual](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip): **R+A+B+Select+Start** returns to EZPDA; **A+B+Select+Start** restarts the current game. Cheats/Instant Save can also enable the reset patch. This is different from the later IV default **L+Up+B**. Disable optional patches when testing an incompatible game.

<a id="20334"></a>
## [20334] Sleep Mode Support

Manager-applied sleep is described in the 8 Gbit hardware review. This is software patching, not a physical DS lid sensor in GBA mode. Game compatibility and hotkeys need the installed package's documentation. [DS Database, tested EZ-Flash III 8 Gbit review, 2007-12-25](https://dsdatabase.org/ezflashiii.html)

<a id="20335"></a>
## [20335] Rumble Support

Unsupported as a built-in cartridge feature. Do not confuse this cartridge with the EZ-Flash 3-in-1 expansion pack.

<a id="20336"></a>
## [20336] Link and Multiplayer Compatibility

GBA link operation depends on the game, save patch and hardware connection. Test a clean game without optional patches first. The DS and DS Lite have no GBA link-cable connector, so running a GBA game in Slot-2 does not give those consoles GBA cable multiplayer. A complete game-by-game compatibility matrix was not located.

<a id="20337"></a>
## [20337] Emulation Support

GBA emulator compilations can run within PSRAM/NOR capacity. PocketNES-style `.gba` builds are documented; GB/GBC files do not run natively. Emulator compatibility is separate from native GBA hardware compatibility. [WikiTemp EZ-Flash III revision and save notes](https://wiki.gbatemp.net/wiki/EZ-Flash_III)

<a id="20338"></a>
## [20338] Homebrew Compatibility

Use a GBA executable intended for real hardware. A homebrew program can require its own save patch or filesystem support; the fact that commercial games load does not establish compatibility with every application. Test a copy of existing saves and retain the developer's original readme.

Developer references include the public [EZ3Manager](https://github.com/ezflash-team/ez3manage) and [EZPDA](https://github.com/ezflash-team/ez3pda) repositories. FAST6191 also points to an [archived SDK 1.1 ZIP in this original forum reply](https://gbatemp.net/threads/pceadvance-cd-rom-support-howto-required.610542/). That ZIP remains an unverified package lead; its contents and equality to the original maker-hosted SDK RAR were not established. The separately inspected EZPDA source/project bundle is not automatically SDK 1.1.

<a id="20339"></a>
## [20339] Additional Features

EZPDA includes text/image viewing, an English-learning application for Chinese speakers, recent-text handling and time/language setup. The manager can synchronize the cartridge clock to the PC. Compression applies to NAND/EZ-Disk programs rather than NOR and adds decompression delay. The manual's 50–60% size statement is an estimate, not a guaranteed ratio. [Original English manual](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip).

<a id="20340"></a>
## [20340] Known Issues

Community Reported: software/board version mismatches, state incompatibility and obsolete online-update messages. Independently observed in the 8 Gbit review: short displayed filenames, slow transfers and incomplete DS compatibility. These are limits of documented setups, not proof every unit has a hardware defect. [DS Database, tested EZ-Flash III 8 Gbit review, 2007-12-25](https://dsdatabase.org/ezflashiii.html); [WikiTemp EZ-Flash III revision and save notes](https://wiki.gbatemp.net/wiki/EZ-Flash_III)

<a id="20341"></a>
## [20341] Limitations

Fixed storage; proprietary writer and old driver; 16 MiB PSRAM; capacity consumed by OS/save data; incomplete historical DS support. No microSD, direct SD save write, native GB/GBC execution, hardware rumble or verified stock thumbnail browser.

<a id="20342"></a>
## [20342] Troubleshooting

| Symptom | Check first | Preserve before escalation |
| --- | --- | --- |
| Wrong NAND size | Writer driver and manager/board match | All readable saves; stop writes |
| Repeated format request | USB stability and clean contacts | Export before any format |
| Large game will not launch | Uncompressed size versus 16 MiB PSRAM | Use confirmed NOR path |
| Instant Save crashes | Optional patch/XCODE compatibility | Keep normal save and state separately |
| Save absent after shutdown | Pending backup and retention battery | Export survivors before battery work |
| DS loader fails | DS boot environment and correct loader | Test ordinary GBA operation separately |

Do not kill the manager during an active NAND/NOR write simply because the interface looks idle.

<a id="20343"></a>
## [20343] Hardware Repairs

Start by cleaning accessible contacts with the console off and checking the shell and connectors. Back up saves before opening the cartridge. A board photograph, component marking and measured fault are needed before selecting a replacement part. No complete manufacturer repair schematic was located. Do not treat a blank screen alone as proof that a particular chip has failed.

<a id="20344"></a>
## [20344] Frequently Asked Questions

**Does 8G mean 8 GB?** No. The 8 Gbit model has 1 GiB nominal NAND, with some space reserved.

**Can compression run a 32 MiB game in PSRAM?** No. Decompressed code must fit the 16 MiB execution memory; use NOR where supported.

**Can a manager upgrade replace a bad battery?** No. Software cannot retain volatile memory across loss of its backup power.

<a id="20345"></a>
## [20345] Related Guides

[Setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [directory structures](../../Docs/Directory_Structure.md), [tools](../../Docs/Recommended_Tools.md), [troubleshooting](../../Troubleshooting/README.md), [glossary](../../Docs/Glossary.md).

[Authentic photographs and identification references](../../Resources/Images/Legacy.md#1563). Photograph coverage is specific to the pictured units.

<a id="20346"></a>
## [20346] Sources

- [Full English 2Gb manufacturer notice, actual August 10, 2005 capture](http://web.archive.org/web/20050810081817id_/http://www.ezflash.cn:80/shownewse.asp?id=73): displayed July 6 timestamp, advertised EZ-Disk capacity and compression/dealer-line limits.
- [Original Chinese 2Gb notice title/date in the news index, September 1, 2005 capture](http://web.archive.org/web/20050901002800id_/http://www.ezflash.cn:80/newsc.asp), with the [same title/link in the August 28 download index](http://web.archive.org/web/20050828162531id_/http://www.ezflash.cn:80/downloadc.asp); full notice body unrecovered in this bounded pass.
- [Original-host 2.22 package, successfully extracted for client/loader metadata](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar).
- [Original Chinese manufacturer index, 2.06 article link and localized timestamp; capture 2005-09-01](http://web.archive.org/web/20050901002800id_/http://www.ezflash.cn:80/newsc.asp).
- [Historical research: original EZ-Flash I, II and III](https://gbasp.ru/ezflashhistory1-en.html).
- [Opium, tested EZ-Flash III 1 Gbit review, 2005-03-13](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/).
- [WikiTemp EZ-Flash III revision and save notes](https://wiki.gbatemp.net/wiki/EZ-Flash_III).
- [DS Database, tested EZ-Flash III 8 Gbit review, 2007-12-25](https://dsdatabase.org/ezflashiii.html).
- [Original developer EZ3Manager source](https://github.com/ez-flash/ez3manage).
- [Manufacturer download directory, browser listing checked 2026-12-30](https://www.ezflash.cn/download/).

Evidence labels apply to the claim beside the citation. A manufacturer description reproduced by another site is preserved official material, not a newly tested result. Contemporary reviewer tests are attributed to the reviewer. Unsourced earlier guide claims were not carried forward as established facts.


Current manufacturer-source account: [ezflash-team/ez3manage](https://github.com/ezflash-team/ez3manage) and [ezflash-team/ez3pda](https://github.com/ezflash-team/ez3pda), forks of the older ez-flash repositories. Reviewed III source blobs match and latest observed commits remain 2018-04-10; this account move is not a new cartridge software release.

Retailer-origin evidence, kept separate from manufacturer releases: [Winsunx product advertisement, captured September 16, 2004](http://web.archive.org/web/20040916094550id_/http://www.winsunx.com:80/index.php?mod=productID_72); [Winsunx download listing, captured August 31, 2005](http://web.archive.org/web/20050831080954id_/http://www.winsunx.com:80/indexgbabackuptools.php?mod=download); [actual retailer Manager 2.0 ZIP, captured November 8, 2005](http://web.archive.org/web/20051108220803id_/http://www.winsunx.com:80/GBABACKUP/ez3manager20.zip). [Inspection and provenance limits](../../Resources/Research/Legacy_Research_Log.md#16353).

<a id="20347"></a>
## [20347] Last Verified Date

General documentary review: **2026-12-29**. Follow-up source and photograph records retain their individual review dates. Original manufacturer pages and selected archives were recovered during the audit; unretrieved material is identified at the relevant source. This is documentation research, not hardware testing or certification of every download. Remaining unknowns are recorded above.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash II](2003_EZ-Flash_II.md) | [Next Section: EZ-Flash IV](2005_EZ-Flash_IV.md)

Targeted package extraction and component follow-up: **2026-12-30**. Installed 7-Zip resolved selected-member RAR filter limits; no historical software or hardware was executed.

Winsunx advertisement and retailer-package static follow-up: **2026-12-30**. Capture/member dates and retailer provenance remain distinct from original release and shipment dates.

Targeted 2Gb maker-index title/date review: **2027-01-01**. A retained index passage was newly examined and rehashed; no new full notice body, physical specimen or software payload was acquired.

Full English 2Gb notice follow-up: **2027-01-01**. The same retained page was re-examined beyond its sidebar, with a fresh digest-matched capture check; this scopes the earlier missing-full-notice wording to the Chinese article.
