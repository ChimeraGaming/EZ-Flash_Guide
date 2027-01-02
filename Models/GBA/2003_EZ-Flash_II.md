<a id="20200"></a>
# [20200] EZ-Flash II

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|                          ___   ___                           |
|                         |_ _| |_ _|                          |
|                          | |   | |                           |
|                          | |   | |                           |
|                         |___| |___|                          |
|                                                              |
|                         EZ-FLASH II                          |
|                   MODEL REFERENCE [20200]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable Models: EZ-Flash II; only the revisions identified below.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash I](2002_EZ-Flash_I.md) | [Next Section: EZ-Flash III](2005_EZ-Flash_III.md)

Each category is evaluated separately. **Unknown** means no reliable value was located; **Unverified** means a claim or compatibility question remains unresolved. No hardware testing was performed for this guide.

Page contents:

- [20201] [Overview](#20201)
- [20202] [Product History](#20202)
- [20203] [Release Date](#20203)
- [20204] [Hardware Revisions](#20204)
- [20205] [Cartridge Identification](#20205)
- [20206] [PCB Identification](#20206)
- [20207] [Supported Consoles](#20207)
- [20208] [Supported Game Systems](#20208)
- [20209] [Technical Specifications](#20209)
- [20210] [Hardware Components](#20210)
- [20211] [Memory Specifications](#20211)
- [20212] [Storage Compatibility](#20212)
- [20213] [Battery Information](#20213)
- [20214] [Power Consumption](#20214)
- [20215] [Real-Time Clock](#20215)
- [20216] [Firmware History](#20216)
- [20217] [Kernel History](#20217)
- [20218] [Official Downloads](#20218)
- [20219] [Required Software](#20219)
- [20220] [Initial Setup](#20220)
- [20221] [Firmware Installation](#20221)
- [20222] [Firmware Recovery](#20222)
- [20223] [Directory Structure](#20223)
- [20224] [Installing Games](#20224)
- [20225] [Launching Games](#20225)
- [20226] [Save Management](#20226)
- [20227] [Save File Formats](#20227)
- [20228] [Save Backup and Restoration](#20228)
- [20229] [Cheat Support](#20229)
- [20230] [Theme Support](#20230)
- [20231] [Thumbnail Support](#20231)
- [20232] [Save State Support](#20232)
- [20233] [Soft Reset Support](#20233)
- [20234] [Sleep Mode Support](#20234)
- [20235] [Rumble Support](#20235)
- [20236] [Link and Multiplayer Compatibility](#20236)
- [20237] [Emulation Support](#20237)
- [20238] [Homebrew Compatibility](#20238)
- [20239] [Additional Features](#20239)
- [20240] [Known Issues](#20240)
- [20241] [Limitations](#20241)
- [20242] [Troubleshooting](#20242)
- [20243] [Hardware Repairs](#20243)
- [20244] [Frequently Asked Questions](#20244)
- [20245] [Related Guides](#20245)
- [20246] [Sources](#20246)
- [20247] [Last Verified Date](#20247)

<a id="20201"></a>
## [20201] Overview

EZ-Flash II is a fixed-capacity GBA flash cartridge programmed through an external USB writer and EZClient. It has no memory-card slot. PowerStar is an EZ-Flash II revision, not a cartridge with a different kernel family. [SimonB, EZ-Flash 2 Power Star review, 2004-07-28](https://www.gbadev.org/index.php?showinfo=1285)

<a id="20202"></a>
## [20202] Product History

EZ-Flash II followed the original EZ-Flash and added hardware save emulation and RTC. PowerStar changed the memory power requirements. Surviving sources disagree about early branding and writer interchangeability; identify the board and working software instead of assuming that similar names prove compatibility. [SimonB, EZ-Flash 2 Power Star review, 2004-07-28](https://www.gbadev.org/index.php?showinfo=1285)

<a id="20203"></a>
## [20203] Release Date

The original Chinese manufacturer announcement is dated **2003-06-12 23:49:55**. The English announcement followed on **2003-06-30**. These are localized publication dates; neither proves the first shipment or first sale in every region. [Original Chinese II announcement](http://web.archive.org/web/20030702163538id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=259&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0); [English announcement](http://web.archive.org/web/20030711090833/http://www.ezflash.cn:80/english/).

The Chinese **PowerStar** announcement is dated **2003-09-03 09:42:55**, followed by its English posting on **2003-09-04**. Recovering both original pages resolves the earlier secondary-date uncertainty without forcing the two publication dates to match. [Original Chinese PowerStar announcement](http://web.archive.org/web/20031001112122id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=274+&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%d7%ee%d0%c2%bb%ee%b6%af&SpecialID=0); [English posting](http://web.archive.org/web/20031001153328/http://www.ezflash.cn:80/english/).

A Jandaman retailer storefront captured **2004-02-16** already advertises II 512 Mbit, under a displayed February 07 news heading and a February 12, 2004 last-updated line; its bestseller list names 512 Mbit PowerStar. This establishes retailer advertising by the capture date. It does not prove the exact publication day, first sale, a transaction or shipment. [Original retailer storefront](http://web.archive.org/web/20040216050404id_/http://www.jandaman.com:80/Merchant2/merchant.mvc?Screen=SFNT&Store_Code=JIVGA&AFFIL=Y28i4W3r).

Separate manufacturer milestones follow: a **2004-03-11** article says 512 Mbit PowerStar was released days earlier; the **1 Gbit** announcement is dated **2004-06-24**. Neither dates the earliest 128/256 Mbit units. [512 Mbit article](http://web.archive.org/web/20040612021349id_/http://www.ezflash.cn:80/shownewse.asp?id=6); [1 Gbit article](http://web.archive.org/web/20040710063416/http://www.ezflash.cn:80/shownewse.asp?id=14).

The original Chinese 512 Mbit PowerStar notice is earlier than its English localization: **2004-03-10 11:55:21**, reporting that shipment had begun in recent days. This is a by-notice shipment bound, without an exact first shipment/sale day. [Original Chinese 512 Mbit notice](http://web.archive.org/web/20040406074009id_/http://www.ezflash.cn:80/shownewsc.asp?id=3).

<a id="20204"></a>
## [20204] Hardware Revisions

| Revision | Manufacturer evidence | Software/identification limit |
| --- | --- | --- |
| Original II | PowerStar announcement contrasts 3.3 V flash with the new 1.8 V product | Do not infer board revision solely from a front label |
| PowerStar first version | Manufacturer 2003-10-10 statement says **four chips on the reverse side** | Statement directs this version to historical `ezdriverps.zip` |
| PowerStar second version | Same statement says **two chips on the reverse side**, upgraded directly from original II and similar in appearance | Statement directs this version to historical `ezdriver.zip` |

[Original PowerStar announcement](http://web.archive.org/web/20031001153328/http://www.ezflash.cn:80/english/); [manufacturer clarification, About EZ2 PowerStar](http://web.archive.org/web/20031202145929/http://www.ezflash.cn:80/english/). This establishes a real contemporary revision distinction that the old generic PowerStar label omitted. It is not a claim that every later writer uses those exact old drivers, and package filenames alone cannot identify an unknown board.

The March 10, 2004 client announcement specifically requires **driver 1.50 for the new II 512 Mbit hardware**, while the product notice says it works with previously sold writers. These are different compatibility questions: a physically compatible writer still needs the matching historical software/driver. They do not qualify all unknown writers or modern operating systems. [Original software requirement](http://web.archive.org/web/20040406074528id_/http://www.ezflash.cn:80/shownewsc.asp?id=4); [product notice](http://web.archive.org/web/20040406074009id_/http://www.ezflash.cn:80/shownewsc.asp?id=3).

A [NewWise contribution credited to Wonder_W](https://bbs.newwise.com/thread-21468-1-1.html) calls the owner's unit **`ez2ps256第二版`**. This preserves the contributor's second-version wording; the compact **256** token is not an expanded capacity unit or measurement. No label/PCB photograph confirms the maker-defined second type or its capacity range, so the capacity question remains unresolved. The compiled first-post header does not date this individual contribution. [Source limits](../../Resources/Research/Legacy_Research_Log.md#16364).

The [manufacturer's March 11, 2006 packaging notice](https://web.archive.org/web/20060514203906id_/http://www.ezflash.cn:80/cn/article.asp?id=28) says driver CDs had been omitted since February 2006 and new factory packs instead included a website-download reminder card. It also says the PowerStar star-shaped box sticker was removed by default because the then-current EZ range used PowerStar technology. This dated policy does not authenticate an II board or PowerStar subtype from a missing disc/sticker, date an individual cartridge, or specify fitted parts or measured power. It does not qualify older dealer stock or later hardware.

<a id="20205"></a>
## [20205] Cartridge Identification

EZ-Flash II or EZ-Flash II PowerStar; separate external EZ-Writer. Photograph the label and writer before attempting software installation. Similar shell dimensions do not establish that two writers or drivers are interchangeable.

The original Chinese I/II driver manual includes a purple translucent writer photograph with its cable attached. Its underside type label and fitted chips are not readable, so it does not establish Writer3 identity or a complete writer-revision matrix. [Original 3.25 package/manual](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip); [embedded-figure evidence](../../Resources/Research/Claims/legacy_images.json).

The [manufacturer's original 512 Mbit PowerStar photograph](http://web.archive.org/web/20041014234726id_/http://www.ezflash.cn:80/images/ez2-512.jpg), linked from its [Chinese announcement](http://web.archive.org/web/20040406074009id_/http://www.ezflash.cn:80/shownewsc.asp?id=3), shows a closed translucent cartridge with PowerStar branding and a `512Mb` label. Its exterior does not identify the four-chip versus two-chip PowerStar type or the A12 board designation. Unknown reuse rights keep it as an original-source link.

<a id="20206"></a>
## [20206] PCB Identification

Unknown as a complete revision list. Compare both sides of the board and all flash/battery markings with the source photographs. A cartridge sold without its original writer requires identification before any erase or write. [SimonB, EZ-Flash 2 Power Star review, 2004-07-28](https://www.gbadev.org/index.php?showinfo=1285)

SimonB's original PowerStar review includes a reverse-board photograph with **EZ230** lettering, four large packages and a coin cell. The 190-pixel source is too small for reliable complete chip numbers; its small date-like text appears 2003-08 but remains qualified. This is one photographed unit, not a complete revision or driver map. [Original July 2004 review photograph](https://www.gbadev.org/hardware/ezf204s.jpg). Photograph inspected 2026-12-30.

The original August 9, 2004 manufacturer notice names an **A12** II circuit-board revision and says EZClient 3.07 fixes its misidentification as an I cartridge. This is a documented board designation; the notice does not map it to every capacity, chip or shell, and no matching A12 photograph was established here. [Original A12 notice](http://web.archive.org/web/20040810001239id_/http://www.ezflash.cn:80/shownewsc.asp?id=21).

A [Yahoo Japan listing scheduled October 26, 2023](https://auctions.yahoo.co.jp/jp/auction/n1111354937) presents a cartridge labelled **EZ-Flash II / EZ-Cart / 1Gb** and a rear view with literal board print **EZ A11 / 2004-03** visible through the closed shell. The description instead writes **1GB** and says no writer was available, so tests beyond boot were not performed. These source-presented views are not a serial-authenticated bare-board pair: full chip markings, fitted density, an A12 or PowerStar subtype, and manufacture date remain unestablished. The lower FlashAdvance cartridge is a separate product. [Original front photograph](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0410/users/81dd3494fbcc5eab02ca389a4cd40b33dcb0ebf8/i-img783x1000-1698238070jkdfdr53678.jpg); [original rear photograph](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0410/users/81dd3494fbcc5eab02ca389a4cd40b33dcb0ebf8/i-img979x1200-16982380705lwmwi964253.jpg).

<a id="20207"></a>
## [20207] Supported Consoles

GBA, GBA SP and other consoles with a compatible GBA slot and physical cartridge fit. DS/DS Lite use GBA mode for GBA programs. DSi and 3DS lack a GBA slot. Historical DS-mode loading is a separate, loader-dependent function and is not native Slot-1 compatibility.

<a id="20208"></a>
## [20208] Supported Game Systems

Native GBA executables (`.gba`). GB, GBC, NES and other systems require a GBA emulator, with the emulator's compatibility limits. Later EZClient offers historical DS-loader options requiring an appropriate DS boot environment; this is not a promise of complete Nintendo DS game support. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20209"></a>
## [20209] Technical Specifications

NOR game storage, battery-backed save memory and a USB writer interface. No microSD, PSRAM loading cache or FRAM save design is established for this family. RTC and hardware save emulation are documented for II. [Preserved EZ-Flash II PowerStar feature description](https://www.videogameobsession.com/videogame/hk/EZFlashII/index.htm)

<a id="20210"></a>
## [20210] Hardware Components

Cartridge NOR, save memory, battery, cartridge interface and associated logic; separate USB writer and cable. Writer revisions have different compatibility. Verify chip markings for replacement parts. [SimonB, EZ-Flash 2 Power Star review, 2004-07-28](https://www.gbadev.org/index.php?showinfo=1285)

<a id="20211"></a>
## [20211] Memory Specifications

The manufacturer product pages captured **February 4, 2005 (English)** and **February 7, 2005 (Chinese)** list **128, 256 and 512 Mbit plus 1 Gbit**, equivalent to 16, 32, 64 and 128 MiB nominal ROM storage. These are localizations from the same publisher, not independent physical measurements. [English capacity list](http://web.archive.org/web/20050204081541id_/http://www.ezflash.cn:80/producte.asp); [Chinese capacity list](http://web.archive.org/web/20050207220016id_/http://www.ezflash.cn:80/productc.asp).

A [preserved third-party feature description](https://www.videogameobsession.com/videogame/hk/EZFlashII/index.htm) also advertises **768 Mbit** (96 MiB nominal), but an actual sold board remains **Unverified** and its fitted save capacity **Unknown**. Generic 4 Mbit save-memory advertising cannot be assigned to that capacity. Absence from the examined manufacturer catalogs does not prove the variant never existed.

| Cartridge ROM capacity | Historical saver specification | Qualification |
| --- | --- | --- |
| 128/256 Mbit | 2 Mbit (256 KiB) | Reproduced manual in contemporary I/II FAQ; modern II Writer author also tests 256 KiB on a 256 Mbit PowerStar |
| 512 Mbit | 4 Mbit (512 KiB) | Reproduced manual in contemporary FAQ |
| 1 Gbit | 8 Mbit (1 MiB), manufacturer advertised | Original 2004-06-24 launch announcement; chip inventory of every sold board remains unverified |
| 768 Mbit, third-party advertised | Unknown by exact board | Actual board availability and original save-capacity record remain unverified |

The [original 1 Gbit announcement](http://web.archive.org/web/20040710063416/http://www.ezflash.cn:80/shownewse.asp?id=14) explicitly lists 8 Mbit saver space. This resolves the manufacturer specification for that capacity; it does not turn the generic 4 Mbit feature description into an all-board measurement.

[Archived I/II FAQ, Cart Section](http://web.archive.org/web/20060623170006/http://www.sosuke.com:80/ezflash/wiki/index.php/EZFlash_II_FAQ); [II Writer original compatibility/backup documentation](https://github.com/tinaut1986/ezflash2-writer). Saver capacity is shared cartridge memory, not automatically the size of each exported game save. Available ROM space also depends on the loader and optional SMS allocation.

The original Chinese 1 Gbit announcement also explicitly specifies **8 Mbit SRAM**, agreeing with the separately recovered English article. These are two localizations from the same manufacturer, not independent physical measurements. No 6 Mbit value for the advertised 768 Mbit cartridge was inferred. [Chinese announcement, 2004-06-24 09:49:28](http://web.archive.org/web/20040625084303id_/http://www.ezflash.cn:80/shownewsc.asp?id=13).

The targeted 2026-12-30 follow-up read the English catalog, a maker-linked setup page and three original Jandaman storefront captures. None supplies a 768 Mbit SRAM specification or identifies a corresponding board. The storefronts are not established as exhaustive inventories, and the already cataloged product image is not a newly identified specimen. [Bounded source search and remaining limits](../../Resources/Research/Legacy_Research_Log.md#16339).

<a id="20212"></a>
## [20212] Storage Compatibility

Fixed onboard NOR. No SD, miniSD, microSD, SDHC or SDXC support. FAT32/exFAT and allocation-unit recommendations are Not Applicable.

<a id="20213"></a>
## [20213] Battery Information

A rechargeable save-retention battery is described in preserved documentation. RTC is also present on II. [Preserved EZ-Flash II PowerStar FAQ](https://www.gameboy-advance.net/flash_card/manual/ez-flash-2-powerstar-7-faq.htm) **Do not replace a rechargeable cell with a non-rechargeable CR-series coin cell without confirming and addressing the charging circuit.** A matching diameter does not prove electrical compatibility.

A separately identified [256Mb PowerStar owner reply](https://gbatemp.net/threads/ez-flash-ii-power-star-some-questions-after-8-years.348703/post-4730955) presents the labelled front shell and one exposed board face in a [single photograph](http://i.imgur.com/6zXFcZZ.jpg). The visible marks include **ELITEMT / LP62S2048X** at U3 and **Panasonic / VL2020** on the tabbed cell. This is Psxphile's 256Mb unit, identified in his [earlier post](https://gbatemp.net/threads/ez-flash-ii-power-star-some-questions-after-8-years.348703/post-4730589), rather than the thread starter's separate 1Gbit report. The opposite PCB face, complete part suffixes/densities, charging circuit and first/second PowerStar or A12 mapping remain unestablished. The discussion does not document a completed battery replacement; this photograph is not a universal cell or replacement prescription.

<a id="20214"></a>
## [20214] Power Consumption

Unknown in mA under a documented, comparable test. No measurement was performed for this guide. Product power-saving descriptions do not establish handheld battery runtime; console model, screen modifications, volume and battery condition change the result.

The original PowerStar article claims **50% lower working current** and **60% longer use time**, alongside 1.8 V BGA flash and a lower-power CPLD. Those are manufacturer comparative claims without a documented measurement setup or absolute current here, not independently verified results. [Original manufacturer claims](http://web.archive.org/web/20031001112122id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=274+&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%d7%ee%d0%c2%bb%ee%b6%af&SpecialID=0).

The June 24, 2004 1 Gbit article claims consumption equal to the 256 Mbit PowerStar. It supplies no absolute current or comparable test method, so this remains a manufacturer comparison rather than a measured all-capacity result. [Original 1 Gbit article](http://web.archive.org/web/20040625084303id_/http://www.ezflash.cn:80/shownewsc.asp?id=13).

A [dated owner comparison](https://gbadev.net/forum-archive/thread/17/2609.html) reports **about 6 h 30 min** for **EZ2 PS 512**, after an **8-hour original-I 256** result. Mill describes the same fully charged GBA SP, light on and the same title-screen workload, with roughly ±10-minute observation uncertainty. These are unequal-capacity, owner-reported runtimes, without battery health, fitted-board or client identification; they establish neither exact current nor a universal PowerStar advantage. No test was performed for this guide.

<a id="20215"></a>
## [20215] Real-Time Clock

The original manufacturer II announcement explicitly adds a built-in real-time clock. EZ2Writer 1.01's 2003-07-26 release note fixes PC-side RTC modification. OriginalII clock support is therefore documented before later EZClient releases. [Original II announcement](http://web.archive.org/web/20030711090833/http://www.ezflash.cn:80/english/); [EZ2Writer 1.01 announcement](http://web.archive.org/web/20030820212659/http://www.ezflash.cn:80/english/).

Save contents and clock state should both be checked after a depleted battery or compilation rewrite. Clock-adjustment procedures depend on client/loader. The modern unofficial II Writer has its own documented clock tool; it is not evidence of one universal historical RTC-reset procedure.

<a id="20216"></a>
## [20216] Firmware History

No separate SD-based firmware installer. The loader and game compilation are generated by EZClient. A comprehensive manufacturer firmware revision table was not located. Never try an Omega or EZ4 update on this cartridge.

<a id="20217"></a>
## [20217] Kernel History

EZClient is the PC writer application, not an SD-card kernel. The [manufacturer's captured 2008 directory](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm) lists 3.25 and links `ezc325.zip`; this exact official URL's 2006 archive package was retrieved and listed during this review without executing it. A contemporary preserved client thread lists 3.26 and multiple intermediate releases. See [the expanded I/II history](Kernel_Updates/2001_EZ-Flash_Advance.md) for dates, driver distinctions and unresolved chronology. Archive capture dates are not original release dates.

<a id="20218"></a>
## [20218] Official Downloads

Current entry point: [manufacturer downloads](https://www.ezflash.cn/download/). The Legacy Products tab was read in the ordinary browser on 2026-12-30 and lists **EZClient 3.25** for **I / II**, linking `https://www.ezflash.cn/zip/ezc325.zip`. This supersedes the earlier blocked-request observation; this recheck inspected the listing, not the current download bytes. Historical primary evidence: [manufacturer software directory, 2008 capture](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm), identifying EZClient 3.25 at `http://www.ezflash.cn/zip/ezc325.zip`. An official-origin archived 3.25 package was statically inspected; no driver/application was executed. Match the writer and cartridge before using a preserved package; an archive listing alone does not prove modern host compatibility.

<a id="20219"></a>
## [20219] Required Software

For the original workflow, use EZClient plus the matching writer driver. Historical Windows 9x/NT/2000/XP support is documented; the old unsigned 32-bit driver is a separate limitation from current third-party replacements. A legacy Windows guest with USB passthrough may help but is not guaranteed. [Contemporary 3.09 record](https://tweakers.net/downloads/7149/ezclient-309.html).

Early EZ2Writer 1.x was a separate II-only branch. For its 1.02 release, the manufacturer distinguishes standard-II driver 1.3 from a PowerStar-specific driver; the PowerStar driver entry warns other users not to install it. Preserve an existing working package and match the exact hardware before changing drivers. [Original branch/driver labels](http://web.archive.org/web/20031001134554id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=277&BigClassName=%cf%e0%b9%d8%cf%c2%d4%d8&SmallClassName=EZFlash%cf%e0%b9%d8&SpecialID=0), [PowerStar-only driver warning](http://web.archive.org/web/20031001131913id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=276+&BigClassName=%cf%e0%b9%d8%cf%c2%d4%d8&SmallClassName=EZFlash%cf%e0%b9%d8&SpecialID=0).

[EZ-Flash II Writer by tinaut1986](../../Resources/Community/EZFlash_II_Writer.md) is a modern community alternative with its own PC application, RAM-loaded writer firmware and optional GBA menu. v0.7.9 is offered for Windows 10/11 x64, Linux x86-64 and macOS; only the AMD-pair 256 Mbit PowerStar is author-tested for full physical operation. Other chips and larger capacities have explicit untested limits. The custom menu addresses only the first 32 MB on larger carts. Read its exact compatibility table before changing a working compilation.

[EZ-Flash II USB Flasher by YoshKoz](../../Resources/Community/EZFlash_II_USB_Flasher.md) is a separate utility using vendor writer firmware. Its v0.2.1 Goomba save extraction remains physically untested in the release record; writer-board, platform and write qualification are separate from the II Writer tests above. Its use of the name EZ-Writer II does not identify the III-era physical Writer2.

A historical installation-manual notification reads **`EZ-Writer fujitsu`** after the initialization stage. This is an illustrated USB device identity, not evidence that a specific chip in the writer or cartridge was manufactured by Fujitsu. The final completion screen names EZ-Writer. Preserve both enumeration stages when troubleshooting a legacy host/VM setup. [Original English/Chinese driver manuals](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip).

<a id="20220"></a>
## [20220] Initial Setup

1. Keep the existing cartridge contents intact until saves can be exported.
2. Record cartridge capacity, label and writer type.
3. Install a complete matching EZClient/driver package in an appropriate Windows environment.
4. Connect the writer and confirm stable detection and correct capacity.
5. Export saves before any write, format or loader change.
6. Add one small GBA homebrew program as the first controlled test after backups.
7. Complete the write without disconnecting the cartridge; test the menu and program on the console.

Success is correct detection, a completed write and a working program. If detection is intermittent, stop before writing and follow troubleshooting.

<a id="20221"></a>
## [20221] Firmware Installation

Use EZClient's loader/compilation functions with the matching writer. There is no root-directory kernel file to copy. Rebuilding a compilation can erase data, so export saves first. A blank or unidentified cartridge should not be formatted merely to discover which model it is.

<a id="20222"></a>
## [20222] Firmware Recovery

Reconnect using a known-working matching writer, cable, client and driver. Export every readable save before repairing the loader. If correct capacity cannot be detected reliably, stop: a format can destroy recoverable contents and does not fix a mismatched writer. A universal recovery key combination was not located.

<a id="20223"></a>
## [20223] Directory Structure

There is no removable-card directory tree. Keep the complete original client/driver/resources together and place exported saves outside the installation. The recovered 3.25 package has `EZClient.exe`, `EZ_Mode.exe`, `USB_Drivers/`, `Sysbin/EZLoader_GBA.bin` and `Sysbin/EZNDSLoader.nds.gba`; old package names differ. The cartridge receives a generated compilation rather than copied folders. [Original-host 3.25 package](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip).

<a id="20224"></a>
## [20224] Installing Games

Add a clean GBA executable to EZClient, check its reported save type and capacity, select required loader/patch options, then write through the USB writer. Leave enough capacity for the menu. Test without optional cheats first. Before replacing the game list, export existing saves. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

A [maker FAQ captured on April 6, 2004](http://web.archive.org/web/20040406072322id_/http://www.ezflash.cn:80/showfaqc.asp?id=9) attributes that historical cartridge workflow's arbitrary-ROM deletion limitation to contiguous FLASHROM storage and writes, distinguishing it from an ordinary USB flash drive. The answer gives no exact deletion order or rebuild procedure and does not enumerate every model, capacity or client version. Keep this as 2004 I/II-era documentation, rather than a universal flash-device rule.

<a id="20225"></a>
## [20225] Launching Games

Insert the programmed cartridge with the console off. Select a title in the installed loader. A single-game compilation may start directly when the loader option is omitted. Do not assume a cartridge is empty only because it boots straight into one game. [SimonB, EZ-Flash 2 Power Star review, 2004-07-28](https://www.gbadev.org/index.php?showinfo=1285)

<a id="20226"></a>
## [20226] Save Management

Game save data is held in the cartridge's battery-backed memory. There is no automatic microSD backup. EZClient's `Backup Save` exports and `Write Save` restores the selected game's save. Save inside the game and let its save operation finish before shutdown. Export before changing the game list or replacing the battery. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20227"></a>
## [20227] Save File Formats

EZClient exports normal `.sav` data. The game's emulated save type and size matter, not just the extension. A preserved FAQ notes that some SRAM transfers include padding and that VisualBoyAdvance battery-import functions distinguish formats. Work on copies; do not truncate a save simply because another game uses a smaller size. [Preserved EZ-Flash II PowerStar FAQ](https://www.gameboy-advance.net/flash_card/manual/ez-flash-2-powerstar-7-faq.htm)

<a id="20228"></a>
## [20228] Save Backup and Restoration

1. Export the current in-game save before changing games, replacing a battery, updating software or repairing storage.
2. Keep an untouched copy and a second dated copy on another device.
3. Associate each file with the exact game and ROM revision.
4. Restore a copy through the correct client or documented save location.
5. Load the game and verify progress before replacing any other backup.

**Never delete or overwrite the only copy of a save.** Save states and normal battery saves are different formats. See [save management](../../Docs/Save.md).

<a id="20229"></a>
## [20229] Cheat Support

The original II announcement documents **EmuCheat CHT and VBA cheat codes**, with 8/16/32-bit value locking. Later client-applied Game Hunter/CHT/VBA workflows vary by client and game. [Original II cheat specification](http://web.archive.org/web/20030702163538id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=259&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0). For I, client cheat functions are documented but a complete per-revision test matrix is Unknown. These are not Omega `.cht` files guaranteed to work unchanged. [Preserved EZ-Flash II feature and manual index](https://www.gameboy-advance.net/flash_card/ez-flash-2-powerstar.htm); [Contemporary EZClient 3.08/3.09 changelogs, 2004-08-27](https://tweakers.net/downloads/7149/ezclient-309.html)

<a id="20230"></a>
## [20230] Theme Support

EZClient can compile a menu background and startup logo into EZLoader. The manufacturer's recovered 3.02 history describes BMP input at **240×160** in 16/24/32-bit BMP variants. This is an old client input requirement, not proof any arbitrary modern BMP encoding works. Loader/logo/SMS data consumes ROM space. [Original package history](http://web.archive.org/web/20051224020640/http://www.ezflash.cn:80/zip/ezc312.zip).

Preserve the working loader and saves before rebuilding. There is no verified runtime `THEMES` directory or interchangeable Omega skin format for the original loader. Modern II Writer's light/dark custom menu is a separate community implementation.

<a id="20231"></a>
## [20231] Thumbnail Support

Unsupported in the documented stock menu. Omega thumbnail folders and image specifications do not apply to this cartridge.

<a id="20232"></a>
## [20232] Save State Support

The original manufacturer comparison captured February 7, 2005 marks **Instant Save unavailable for II**, while marking it available for III. Its HTML uses `no.gif` / `no.gif` / `yes.gif` under the I/II/III headings; the actual later captured icons were inspected as prohibition/check symbols. No later stock II implementation was verified. SMS stores normal saves and does not itself establish a full machine-state feature. Emulator-provided states have their own scope. [Original comparison](http://web.archive.org/web/20050207220016id_/http://www.ezflash.cn:80/productc.asp).

<a id="20233"></a>
## [20233] Soft Reset Support

Optional EZClient-patched reset is documented by the [contemporary I/II FAQ](http://web.archive.org/web/20060623170006/http://www.sosuke.com:80/ezflash/wiki/index.php/EZFlash_II_FAQ): **R+A+B+Select+Start** returns to EZLoader; **A+B+Select+Start** resets the game. These combinations apply only when the corresponding patch is installed and working. The earlier June 2003 manufacturer announcement instead describes **A+B+Select+Start** returning to the loader. This is a real historical instruction difference; match the installed loader/client and retain version-specific documentation. [Original four-key reset description](http://web.archive.org/web/20030702163538id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=259&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0). BOMA is an alternative historical reset patch with its own compatibility limits. Try an unmodified launch while diagnosing crashes or link problems.

The [manufacturer FAQ preserved on April 6, 2004](http://web.archive.org/web/20040406191842id_/http://www.ezflash.cn:80/showfaqe.asp?id=23) independently records the five-key loader return and four-key game reset described by the later community FAQ. This strengthens their documentary provenance; the undated answer does not identify the exact client/hardware transition from the earlier four-key maker instructions.

<a id="20234"></a>
## [20234] Sleep Mode Support

Unverified as a universal stock feature for I/II. A game's own sleep mode is separate from a client-injected feature. Do not use III or EZ4 GSS instructions without evidence for this loader.

<a id="20235"></a>
## [20235] Rumble Support

Unsupported as a built-in cartridge feature. Do not confuse this cartridge with the EZ-Flash 3-in-1 expansion pack.

<a id="20236"></a>
## [20236] Link and Multiplayer Compatibility

GBA link operation depends on the game, save patch and hardware connection. Test a clean game without optional patches first. The DS and DS Lite have no GBA link-cable connector, so running a GBA game in Slot-2 does not give those consoles GBA cable multiplayer. A complete game-by-game compatibility matrix was not located.

<a id="20237"></a>
## [20237] Emulation Support

GBA emulator executables or client-built emulator compilations are required for non-GBA systems. A GB or NES file alone is not native GBA software. Emulator save containers may differ from native cartridge saves. [Preserved EZ-Flash II feature and manual index](https://www.gameboy-advance.net/flash_card/ez-flash-2-powerstar.htm)

<a id="20238"></a>
## [20238] Homebrew Compatibility

Use a GBA executable intended for real hardware. A homebrew program can require its own save patch or filesystem support; the fact that commercial games load does not establish compatibility with every application. Test a copy of existing saves and retain the developer's original readme.

<a id="20239"></a>
## [20239] Additional Features

Hardware save emulation, RTC and the external writer are the original II features. Historical EZClient/EZLoader can allocate SMS backup space within ROM storage; that is separate from the live battery SRAM and PC save exports. [Preserved I/II FAQ](http://web.archive.org/web/20060623170006/http://www.sosuke.com:80/ezflash/wiki/index.php/EZFlash_II_FAQ).

The modern community [II Writer](../../Resources/Community/EZFlash_II_Writer.md) adds snapshots, verified writes, a custom multilingual GBA menu and PC artwork. These belong to that project's software and test scope, not every original EZClient installation.

<a id="20240"></a>
## [20240] Known Issues

Community Reported: writer/client driver mismatches, intermittent cartridge detection, obsolete online update services and battery depletion. Similar symptoms can have several causes. Do not describe all units as defective. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20241"></a>
## [20241] Limitations

The entire game library must fit the fixed NOR capacity, including loader overhead. Transfers require a compatible writer and legacy driver. No hot-swappable storage, in-menu download service, hardware rumble or Omega thumbnail system. Modern OS support and exact battery replacements remain revision-specific.

<a id="20242"></a>
## [20242] Troubleshooting

| Symptom | Reversible diagnosis | Next step |
| --- | --- | --- |
| Writer absent | Inspect cable, USB port and matching package driver | Test a known-compatible Windows environment |
| Wrong capacity | Reseat with power off; verify writer revision | Do not format or write until identified |
| Intermittent detection | Check contacts and stable USB connection | Export immediately once reads are reliable |
| Game fails after rewrite | Test without optional patches | Restore previous working loader/package |
| Save lost after shutdown | Export any surviving save; examine battery | Identify charging circuit before replacement |

The client's obsolete online updater is not a dependable recovery mechanism. [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html)

<a id="20243"></a>
## [20243] Hardware Repairs

Start by cleaning accessible contacts with the console off and checking the shell and connectors. Back up saves before opening the cartridge. A board photograph, component marking and measured fault are needed before selecting a replacement part. No complete manufacturer repair schematic was located. Do not treat a blank screen alone as proof that a particular chip has failed.

<a id="20244"></a>
## [20244] Frequently Asked Questions

**Can I add a larger memory card?** No; storage is fixed onboard NOR.

**Is EZF-Advance the same cartridge?** No. Similar historical names do not make clients, cables or firmware interchangeable.

**Does a dead battery erase ROMs?** NOR retains programmed games without the save battery, but save retention can fail. Back up any surviving saves before repair.

<a id="20245"></a>
## [20245] Related Guides

[Setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [directory structures](../../Docs/Directory_Structure.md), [tools](../../Docs/Recommended_Tools.md), [troubleshooting](../../Troubleshooting/README.md), [glossary](../../Docs/Glossary.md).

[Authentic photographs and identification references](../../Resources/Images/Legacy.md#1562). Photograph coverage is specific to the pictured units.

<a id="20246"></a>
## [20246] Sources

- [Original manufacturer product/capability list, February 2005 capture](http://web.archive.org/web/20050207220016id_/http://www.ezflash.cn:80/productc.asp).
- [Original English manufacturer capacity list, February 4, 2005 capture](http://web.archive.org/web/20050204081541id_/http://www.ezflash.cn:80/producte.asp).
- [Jandaman retailer advertising, February 16, 2004 capture](http://web.archive.org/web/20040216050404id_/http://www.jandaman.com:80/Merchant2/merchant.mvc?Screen=SFNT&Store_Code=JIVGA&AFFIL=Y28i4W3r).
- [Bounded 768 Mbit source follow-up and retailer-date limits](../../Resources/Research/Legacy_Research_Log.md#16339).
- [Original Chinese 512 Mbit PowerStar shipment notice](http://web.archive.org/web/20040406074009id_/http://www.ezflash.cn:80/shownewsc.asp?id=3).
- [Original new-512 Mbit driver requirement](http://web.archive.org/web/20040406074528id_/http://www.ezflash.cn:80/shownewsc.asp?id=4).
- [Original Chinese 1 Gbit capacity/SRAM announcement](http://web.archive.org/web/20040625084303id_/http://www.ezflash.cn:80/shownewsc.asp?id=13).
- [Historical research: original EZ-Flash I, II and III](https://gbasp.ru/ezflashhistory1-en.html).
- [EZ-Flash I/II setup research and screenshots](https://gbasp.ru/ezflash1-en.html).
- [SimonB, EZ-Flash 2 Power Star review, 2004-07-28](https://www.gbadev.org/index.php?showinfo=1285).
- [Preserved EZ-Flash II PowerStar feature description](https://www.videogameobsession.com/videogame/hk/EZFlashII/index.htm).
- [Preserved EZ-Flash II PowerStar FAQ](https://www.gameboy-advance.net/flash_card/manual/ez-flash-2-powerstar-7-faq.htm).
- [Preserved EZ-Flash II feature and manual index](https://www.gameboy-advance.net/flash_card/ez-flash-2-powerstar.htm).
- [Contemporary EZClient 3.08/3.09 changelogs, 2004-08-27](https://tweakers.net/downloads/7149/ezclient-309.html).
- [Manufacturer download directory, browser listing checked 2026-12-30](https://www.ezflash.cn/download/).

- [Psxphile's capacity-identified PowerStar photograph](https://gbatemp.net/threads/ez-flash-ii-power-star-some-questions-after-8-years.348703/post-4730955) and [256Mb owner identification](https://gbatemp.net/threads/ez-flash-ii-power-star-some-questions-after-8-years.348703/post-4730589): one board face and literal cell/component marks; no density, subgroup or completed-repair qualification.

Evidence labels apply to the claim beside the citation. A manufacturer description reproduced by another site is preserved official material, not a newly tested result. Contemporary reviewer tests are attributed to the reviewer. Unsourced earlier guide claims were not carried forward as established facts.

<a id="20247"></a>
## [20247] Last Verified Date

General documentary review: **2026-12-29**. Follow-up source and photograph records retain their individual review dates. Original manufacturer pages and selected archives were recovered during the audit; unretrieved material is identified at the relevant source. This is documentation research, not hardware testing or certification of every download. Remaining unknowns are recorded above.

[Return to Index](../README.md#0200) | [Model Directory](../README.md) | [Previous Section: EZ-Flash I](2002_EZ-Flash_I.md) | [Next Section: EZ-Flash III](2005_EZ-Flash_III.md)

Targeted PCB/photo follow-up: 2026-12-30. The earlier category review date remains separate; no hardware execution was performed.

Targeted embedded-manual photograph follow-up: **2026-12-30**. Original JPEG pixels were inspected without running the legacy client.

Targeted Chinese capacity/revision and finite manual-figure review: **2026-12-30**. Advertisements, manufacturer notices, captured icon semantics and observed screenshot text remain separately qualified.

Targeted II capacity and retailer chronology follow-up: **2026-12-30**. The February retailer advertising bound remains distinct from the March manufacturer shipment report; 768 Mbit fitted SRAM is unresolved.

Targeted capacity-labelled owner-photo recheck: **2027-01-02**. One unchanged 966 × 1000 photograph was independently inspected. The opposite face, full component suffixes, density and repair outcome remain unresolved.
