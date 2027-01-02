<a id="21000"></a>
# [21000] EZ-FLASH Junior

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|             _   _   _   _   _   ___    ___    ____           |
|            | | | | | | | \ | | |_ _|  / _ \  |  _ \          |
|         _  | | | | | | |  \| |  | |  | | | | | |_) |         |
|        | |_| | | |_| | | |\  |  | |  | |_| | |  _ <          |
|         \___/   \___/  |_| \_| |___|  \___/  |_| \_\         |
|                                                              |
|                       EZ-FLASH JUNIOR                        |
|                   MODEL REFERENCE [21000]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable models: EZ-FLASH Junior; revisions are distinguished below.

**Current public package:** K1.07e/FW7 was observed on the manufacturer page on December 30, 2026. The earlier stock FW6 loading fault still matters when updating from that installed firmware; read the [card-format issue](#21012) and [update limits](#21021). The new package has not been independently qualified as a repair for every affected configuration. [Current package][J39], [FW6 investigation][J6].

[Return to Index](../../README.md) | [Model Directory](../README.md) | [Previous Section](../GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md) | [Next Section](../All_DS/2023_EZ-Flash_Parallel.md)

Evidence terms are used literally: **Officially Documented** identifies manufacturer material; **Independently Verified** identifies documented independent testing with its scope stated; **Community Reported** is a report with limited confirmation; **Unverified** needs stronger evidence; **Unknown** means the reviewed sources did not settle the point; **Not Applicable** explains a category that does not apply. No hardware testing was performed for this guide.

Page contents:

- [21001] [Overview](#21001)
- [21002] [Product History](#21002)
- [21003] [Release Date](#21003)
- [21004] [Hardware Revisions](#21004)
- [21005] [Cartridge Identification](#21005)
- [21006] [PCB Identification](#21006)
- [21007] [Supported Consoles](#21007)
- [21008] [Supported Game Systems](#21008)
- [21009] [Technical Specifications](#21009)
- [21010] [Hardware Components](#21010)
- [21011] [Memory Specifications](#21011)
- [21012] [Storage Compatibility](#21012)
- [21013] [Battery Information](#21013)
- [21014] [Power Consumption](#21014)
- [21015] [Real-Time Clock](#21015)
- [21016] [Firmware History](#21016)
- [21017] [Kernel History](#21017)
- [21018] [Official Downloads](#21018)
- [21019] [Required Software](#21019)
- [21020] [Initial Setup](#21020)
- [21021] [Firmware Installation](#21021)
- [21022] [Firmware Recovery](#21022)
- [21023] [Directory Structure](#21023)
- [21024] [Installing Games](#21024)
- [21025] [Launching Games](#21025)
- [21026] [Save Management](#21026)
- [21027] [Save File Formats](#21027)
- [21028] [Save Backup and Restoration](#21028)
- [21029] [Cheat Support](#21029)
- [21030] [Theme Support](#21030)
- [21031] [Thumbnail Support](#21031)
- [21032] [Save State Support](#21032)
- [21033] [Soft Reset Support](#21033)
- [21034] [Sleep Mode Support](#21034)
- [21035] [Rumble Support](#21035)
- [21036] [Link and Multiplayer Compatibility](#21036)
- [21037] [Emulation Support](#21037)
- [21038] [Homebrew Compatibility](#21038)
- [21039] [Additional Features](#21039)
- [21040] [Known Issues](#21040)
- [21041] [Limitations](#21041)
- [21042] [Troubleshooting](#21042)
- [21043] [Hardware Repairs](#21043)
- [21044] [Frequently Asked Questions](#21044)
- [21045] [Related Guides](#21045)
- [21046] [Sources](#21046)
- [21047] [Last Verified Date](#21047)

<a id="21001"></a>
## [21001] Overview

Junior is a Game Boy and Game Boy Color flash cartridge. It runs GB/GBC software natively on compatible consoles; inserting it in a GBA does not turn it into a GBA-game cartridge. The menu is loaded from `ezgb.dat` on microSD. [Architecture][J2], [operation][J4].

<a id="21002"></a>
## [21002] Product History

Junior extended the EZ-FLASH line into the original Game Boy cartridge format. The independent GBASP history places its release in December 2019. Later updates addressed mapper compatibility, card access, RTC handling and, in 2026, newer handheld compatibility. [History][J4], [published changelog reproduction][J5].

<a id="21003"></a>
## [21003] Release Date

**Officially Documented:** announced **December 12, 2019**. The original manufacturer announcement carries that visible date and matching publication metadata, and promises availability before Christmas. **Unknown:** exact first-sale day. The product page's separate December 12 publication timestamp is a website milestone, not evidence of a completed sale. The retained `2019_` path agrees with the announcement year. [Original announcement][J32], [archived product page][J20].

<a id="21004"></a>
## [21004] Hardware Revisions

Component substitutions affect retention and battery drain. The current original-developer investigation records these save-store markings; its table combines boards inspected by different researchers, not a manufacturer revision register.

| Reported marking | RAM type and physical capacity | Scope |
| --- | --- | --- |
| `71GL064A08` | True SRAM, 8 Mbit = 1 MB | Earlier Daid board |
| `71GL032A08` | True SRAM, 8 Mbit = 1 MB | moon_rabbit investigation |
| `71PL032J80` | pSRAM, 8 Mbit = 1 MB | Boards reported with 0822/1022 date codes |
| `71GL032A40BFW0B` | pSRAM, 4 Mbit = 512 KB | Luke Esau's inspected board |

The physical RAM die is larger than the byte capacity the GB kernel can address. A suffix identifying a pSRAM device does not establish measured battery life for every unit. [Part comparisons and attribution][J14], [address map][J15].

<a id="21005"></a>
## [21005] Cartridge Identification

The GB/GBC-shaped cartridge has a side microSD slot and a physical reset switch actuated through the shell. Press the intended switch area gently; do not push the cartridge out of the console. A front label alone cannot identify the RAM type or installed firmware. [Operation photographs][J4].

<a id="21006"></a>
## [21006] PCB Identification

The older photographed board uses a Spartan-3A `XC3S200A` FPGA, `FT25H16S` configuration flash and PCF8563 RTC. A newer inspected board is marked `EZGB` on the front and `EZFLASH`/`JTAG` on the back; it has a `25Q40H` configuration flash identified as EON EN25F40. The former flash is 2 MB; the latter is 512 KB. Those examples disprove a universal configuration-flash capacity. Record complete chip markings and both PCB sides. [Earlier photos][J3], [current board inventory][J13].


Earlier source photographs show Daid's U4 prefix `71GL064A08`, while a separate review board clearly reads `71GL032A08BFW0B`. Spansion's ordering information distinguishes `08` SRAM from `40`/`80` pSRAM; the older inventory's generic pSRAM description should not override the exact suffix. [Separate original review photo][J30], [manufacturer ordering table body][J31], [visual inspection catalog](../../Resources/Research/Claims/ds_gb_images.json).

A separately inspected **JoepVK contributor PNG** visibly reads `71GL032A40BFW0B` on the Spansion-marked package beside `EZGB`. The same contributor's later post corrects their initial `08` interpretation. The empty coin-cell holder supplies no cell-model reading; the original composition cuts off the right edge and shows no opposite-face pair. This is a photographed `40`-suffix example, not a complete component inventory, measured drain result or production-wide revision. [Original post and attachment][J46], [image record](../../Resources/Research/Claims/ds_gb_images.json).

<a id="21007"></a>
## [21007] Supported Consoles

GB, GB Pocket, GB Color and GBA/GBA SP are the established original-hardware targets. Game Boy micro and DS/DS Lite cannot accept GB cartridges. Super Game Boy, Game Boy Player, Analogue Pocket, ModRetro and other implementations need a firmware-specific compatibility check; FW6 expanded some support, but a retailer compatibility statement is not a guarantee for every revision. [Original targets][J1], [FW6 listing][J5], [reported remaining system-specific issue][J6].

**Community Reported, Game Boy Player/GBI:** one original issue commenter reports stock **FW6/K1.06e** working on December 3, 2026, then **FW6 mod1.0/K1.06 mod1.0** working on December 11. These are version-specific user reports, not evidence that every board/host combination works or that the separate FW6 loading fault is absent. The published HELP/loading screenshots were visually inspected: versions and GBP/GBI overlays are visible, but they do not establish a physical PCB, precise GBI version, continuous gameplay or save persistence. [Original reports][J34].

<a id="21008"></a>
## [21008] Supported Game Systems

Native `.gb` and `.gbc` games, subject to mapper and peripheral support. The archived manufacturer product list explicitly names **MBC1, MBC2, MBC3, MBC5, MBC1M and MBC30**, with maximum ROM 64 Mbit (8 MB) and save 1 Mbit (128 KB). These maxima do not promise every mapper permits the same capacity. Cameras, infrared, motion sensors and cartridge rumble are distinct hardware and need their own compatibility evidence. GBA and NDS games are unsupported. [Archived manufacturer specification][J20].

<a id="21009"></a>
## [21009] Technical Specifications

| Item | Documented status |
| --- | --- |
| Maximum advertised ROM | 64 Mbit = 8 MB |
| Maximum advertised game save | 1 Mbit = 128 KB |
| Removable storage | FAT32 microSD, advertised 4-32 GB |
| Clock | Battery-backed RTC |
| Menu | `ezgb.dat` |

These are product-level advertised limits. Physical chips can contain areas used for loader/configuration and do not make the whole chip available to a game. [Product specification][J1], [architecture][J2].

<a id="21010"></a>
## [21010] Hardware Components

On the inspected current board, U1 is a Xilinx `XC3S200A` in VQG100; U4 is `71GL032A40BFW0B`; U9 is marked `3350LLZDQ0`, identified as Numonyx `RD38F3350LLZDQ0`. U6/U7 are LVT162245 level shifters. A PCF8563 clock uses a 32.768 kHz crystal; FPGA timing uses a separate 24.545 MHz crystal. These are board-specific identifications. [Board research][J13].

The cited BGA comparison maps A0 to E1, flash CE1# to F1, SRAM CE1# to G1, OE# to F2, WE# to A5, CE2s to B5, UB# to B3 and LB# to A3 for the compared 56-ball GL/PL devices. This is an advanced diagnostic reference, not permission to treat every S71 part as pin-compatible. Match the full part datasheet, package orientation, rails and board before any replacement. [Part-specific pin comparison][J14].

<a id="21011"></a>
## [21011] Memory Specifications

Junior is not FRAM-based. Its ROM buffer, save/settings RAM and configuration flash have different jobs.

| Device on inspected board | Physical contents | Actual role |
| --- | --- | --- |
| U9 `RD38F3350LLZDQ0` | 32 MB NOR + 8 MB pSRAM | 8 MB volatile game buffer; NOR not a user game library |
| U4 `71GL032A40BFW0B` | 4 MB NOR + 512 KB pSRAM | Battery-backed saves/settings; only 256 KB byte-addressable through the kernel map |
| Configuration SPI flash | 512 KB current example; 2 MB earlier example | Internal boot/configuration, not game storage |

The kernel sees **32 pages of 8 KB = 256 KB**, despite the larger x16 RAM die. The first 16 pages provide up to 128 KB game save; later pages retain launch metadata and browser records. A larger substituted RAM chip does not automatically increase this mapping. Neither parallel NOR die supplies an ordinary Junior NOR library workflow. [Inspected architecture][J13], [page map and hardware alias test][J15], [volatile game-store observations][J16].

<a id="21012"></a>
## [21012] Storage Compatibility

The manufacturer baseline is 4-32 GB microSDHC, FAT32. Back up the entire card before formatting. Larger FAT32 cards fall outside that advertised baseline; exFAT support was not documented in the reviewed sources. [Archived specification][J20].

**Stock FW6 exception:** the 2026-11-27 loading regression affects **32 KB or larger** allocation units under documented conditions; 16 KB or smaller avoids that specific trigger. It is not a general promise that every smaller-cluster card works. The developer reproduced the fault on hardware on December 15 and distinguishes the affected replacement from the earlier November 24 build. A kernel workaround does not cover every early boot/fast-launch path. [Version-specific investigation][J18].

The new public K1.07e/FW7 listing says slower microSD compatibility was improved. That manufacturer note does not independently establish repair of the specific 32 KB-or-larger FW6 fault. Preserve the affected-FW6 loading precautions before starting its updater; new-pair behavior across card/board combinations remains unqualified. [Current manufacturer notes](https://www.ezflash.cn/download/).

<a id="21013"></a>
## [21013] Battery Information

The BeyondConsoles review identifies its cartridge cell as **CR1220** and explains that it retains **both RTC and pending save RAM**; the complete fitted-cell marking is obscured in the photograph. This is a sample-specific article report, not proof of every holder revision. A healthy battery allows a later boot to commit a pending save. Before cell work, save in-game, reset to the kernel while console power remains on and allow the SD backup to finish. Copy `SAVER` to another device. Match the actual holder, polarity and cell marking; do not substitute a rechargeable LIR cell. [CR1220 and retention report][J30], [battery/save explanation][J10].

True SRAM and pSRAM substitutions have materially different specified standby/retention requirements. The cited comparison gives pSRAM retention down to 2.7 V versus true SRAM down to 1.5 V for the compared parts, which can change how much of a coin cell's discharge range is usable. Its lifetime tables are calculations, not measurements of every Junior. That document also calls the holder CR2016/CR2032, conflicting with the photographed/reviewed CR1220 hardware; this guide does not generalize that holder claim. [Component analysis and unresolved holder conflict][J14].


**Photograph limit:** Daid's inspected holder is empty. The separate review has a cell installed, but the holder obscures its complete type inscription; that article text identifies CR1220. Neither image independently resolves all holder revisions or the conflicting larger-cell description. [Original review][J30], [inspection notes](../../Resources/Research/Claims/ds_gb_images.json).

<a id="21014"></a>
## [21014] Power Consumption

No revision-controlled, standardized cartridge-power comparison was established. An original developer published coin-cell-rail measurements on November 7/18, 2026: the November 18 setup used a 966-ohm shunt and reported 13.9 microamps after a boot and power-off without assigning a voltage to that reading; its separate supply sweep gives **12.1 microamps at 2.70 V**. A 3.3 V series reported roughly 10 microamps off, 128 microamps average while picking a ROM and 41 microamps average during one game. The author notes that the shunt pulled the cartridge-side rail toward 3.0 V during active phases and calls those active figures a lower bound. The tested cartridge revision and console were not recorded. These are **coin-cell currents**, not total cartridge current or a guaranteed battery-runtime figure. Coin-cell current while the console is on remains an investigated power-path issue. [Measurement setup and caveats][J17].

A separate community report estimated about 0.1 W above an original cartridge in one console/game setup. Neither result proves the cause of all boot failures or all short battery life. [Separate test context][J9].

**Community Reported, whole-system current:** Makho's public sheet records **225–270 mA at 3 V** for `EZ JR` (Sheet1, row 30), and states a 5–8 mA margin of error. The linked written method describes fixed maximum volume, a bypassed power switch and soldered supply leads. The written material does not identify the physical console/display, Junior PCB/firmware/kernel, workload, instrument or measurement date. The `GBC` section label does not establish the physical host. This range includes the console; it is neither cartridge-only draw nor coin-cell current. The sheet's `00:39:45` is a media locator, not runtime, and its 247.5 `Average` equals the min/max midpoint rather than an established time-sampled mean. No media playback was reviewed. [Original sheet][J35], [written method description][J36].

<a id="21015"></a>
## [21015] Real-Time Clock

PCF8563 hardware retains the clock on the coin cell. Set date/time in SET and verify a clock-using game. Firmware/kernel changes matter: K1.05/FW5 introduced fuller per-game elapsed-clock handling and writes an emulator-style **48-byte RTC trailer** to relevant `.sav` files. A raw RAM payload plus that trailer can exceed the advertised per-game RAM capacity without being corrupt. K1.04/FW4 wall-clock support is not identical to the later per-game handling. Preserve the entire original file before conversion. [Version comparison][J19], [RTC setup][J4].

<a id="21016"></a>
## [21016] Firmware History

| Firmware | Evidence and distinction |
| --- | --- |
| 2 | Official archived changelog adds MBC30 64 KB saves and AUTO SAVE with K1.01 |
| 3 | MBC1M changes paired with K1.03 |
| 4 | Actual `juniorkernel20200310.zip` contains `Update_FW4.gb`, `ezgb.dat`, readme and changelog; stable historical baseline |
| 5 | Actual `FW5K105RC.zip` contains `Update_FW5_7-31.gb`; separate `ezjunior-fw5-0918.zip` contains `Update_FW5_2021-9-18.gb`; both updater and kernel bytes differ |
| 6, November 24, 2026 | Public `Update_FW6_20261124.gb`; developer records withdrawal November 26 |
| 6, November 27, 2026 | Replacement `Update_FW6_20261127.gb`; documented ROM-loading regression |
| 7, private December 16, 2026 build | `Update_FW7_20261216.gb` supplied privately by EZ-FLASH to the cited developer |
| 7, publicly observed December 30, 2026 | New `juniorkernel20261230.zip` contains `Update_FW7_20261225.gb`; its filename/member date is not first-publication proof |

The archived manufacturer warned that FW5 was a release candidate and slow cards could stop at LOADING/OSINIT; it advised most users to remain on K1.04e/FW4. The **private December 16** FW7 build fixes the investigated FW6 loading logic according to the cited design/simulation assessment. The author had not run that **stock private build** on hardware; his modified FW7 was hardware-tested. Those observations do not establish byte equivalence or hardware validation of the newly public December 25-named updater. The later public listing is separate evidence, not a revision of the private build's test history. [Official historical warning][J21], [dated versions][J19], [FW6 investigation][J18], [FW7 provenance and test limits][J22].

The three earlier archives were recovered from actual manufacturer-host captures and inspected as data. Their filenames, ZIP member timestamps and capture dates do not independently establish exact first-publication days. The September 2021-named archive's presence on the manufacturer host also does not prove it was linked from the public download page. [FW4 archive][J42], [original FW5RC product listing][J43], [July-named FW5 archive][J44], [September-named FW5 archive][J45].

<a id="21017"></a>
## [21017] Kernel History

| Kernel | Documented history |
| --- | --- |
| 1.01 / FW2 | AUTO SAVE, last-played function, MBC30 save compatibility |
| 1.02 | Last-played logic correction |
| 1.03 / FW3 | MBC1M support |
| 1.04e / FW4 | Removed sorting; filesystem/startup fixes; battery-dry notice |
| 1.05e / FW5 | Dated 0731 and 0918 packages, different bytes despite similar HELP text; per-game RTC changes |
| 1.06e / FW6 | Separate November 24 and November 27, 2026 public kernels |
| 1.07e/c / FW7 | English pair and separate Chinese kernel/firmware archives publicly observed December 30, 2026; maker reports ROM/menu/filtering/slower-card changes |

**Historical build identity:** the recovered `FW5K105RC.zip` kernel is 163840 bytes with SHA1 `ce1d53168e586dad36568a317947941f0f3a134f`; the recovered `ezjunior-fw5-0918.zip` kernel has the same length but SHA1 `d575f6379d2b9a7acbae12d9cfe7bed7adb4b2ff`. The July-named archive's kernel ZIP timestamp is July 30, 2020, while the developer's identity table separately labels that kernel July 29. Neither date basis establishes first publication. Both builds reportedly display `K1.05e`, so HELP alone does not identify the dated payload. The earlier product page calls the July pair a release candidate and publishes matching payload SHA1s. [Original listing][J43], [archives][J44], [developer identity table][J19], [complete fingerprints](../../Resources/Research/Claims/ds_gb_packages.json).

The card kernel is `ezgb.dat`; its version does not prove the internal firmware version. The manufacturer's historical FW4/K1.04e changelog advertised up to 7000 folder entries, but original-developer analysis of K1.04/1.05 reports dangerous RAM overlap in much smaller large directories. The community mod caps its list at 416. This analysis is version-scoped. The separately published official 1.06 source now explicitly caps its directory list at **448 entries** (14 banks of 32), distinguishing that code from the historical 7000-entry advertisement and the community mod's 416-entry reservation. No hardware run or source-to-release reproducibility test was performed. [Pinned official 1.06 source, lines 205-212][J27]. [Official historical changelog][J21], [version analysis][J19], [RAM map][J15].

Luke Esau reports receiving manufacturer 1.06 source on November 18, 2026; that private archive predates and does not byte-match either later public kernel. A separate **public official repository**, `ezflash-team/ezgbkernel`, was created December 15, 2026 and contains K1.06e/c source, English/Chinese `ezgb.dat` builds and an Apache-2.0 LICENSE. The official account migration was announced by EZ-Flash2. Public-source availability is established. The repository's English release binary was retrieved and compared with the live manufacturer ZIP: SHA1 `8814c57e33438b8306a8bc9a1ce31ce2df4e4a63`, which differs from the now directly retrieved November 27 public-kernel SHA1 `6f791ae4d34fc29a773e9b2cd308761b9a0d04ce`. A source-to-binary reproducibility build was not attempted. [Retrieved-byte record](../../Resources/Research/Claims/ds_gb_packages.json). His current mod is source-based and ready-made; older FW4/FW5 IPS mods remain frozen at 7.2. [Private-source history][J23], [official public source][J25], [official account provenance][J26], [current mod][J12].

A December 30 repository recheck still returned head `5dc2758e5cdfce28ed0cbb1a3b2ac204ca585ec7`; its `ui_text.h` labels the builds `K1.06e`/`K1.06c`. Matching K1.07 source publication was not established by this bounded default-history/header check. Do not assign the 1.06 source directory bound or community-mod compatibility to the new public pair. [Version header][J40].

The inspected early **juniorkernel20200112.zip** is a six-file ZIP with `ezgb.dat` (557,056 bytes), `Update_FW3.gb` (182,284 bytes) and four text documents. Its changelogs label **FW3/K1.03** and report MBC1M support; the version attribution is documentary. The historical English readme specifies at most 32 root items including the kernel/saver, at most 100 files per folder, FAT32/32 KB clusters, prompt-directed power-off rather than reset, and SELECT/HELP FW0 retry wording until FW3. These are package-specific instructions without an installed-source minimum or independently validated interrupted-write recovery, and do not override the affected FW6 loading precautions. Kernel January 10, 2020 and other-member January 11 dates, plus the January 19 capture, are not first-release proof. [Inspected original FW3 package][J47].

The inspected early **juniorkernel20200104.zip** contains **12 files: six normal kernel/updater/text members and six `__MACOSX/._` sidecar entries**. Its changelogs label **FW2/K1.01**. The notes describe AUTO SAVE as SRAM-to-SD backup at kernel boot; the Chinese changelog calls MBC30 support experimental. This package's historical readme names `Update_FW2.gb`, limits the root to 32 items including kernel/saver and each folder to 100 files, gives FAT32/32 KB instructions, and describes prompt-directed power-off plus SELECT/HELP FW0 retry wording until FW2. It gives no installed-source minimum or independently validated interrupted-write recovery and does not override affected FW6 loading precautions. Kernel/updater version attribution remains documentary, and member/capture dates do not establish first publication. [Inspected early FW2 package][J48].

<a id="21018"></a>
## [21018] Official Downloads

The [manufacturer download page](https://www.ezflash.cn/download/) was read in the parent agent's ordinary browser after automatic verification. On **December 30, 2026** it publicly listed **Kernel 1.07e/Firmware 7** and the visible [juniorkernel20261230.zip link][J39]. The downloaded ZIP was independently inspected without execution. This establishes public availability by the observation, not its exact first-publication time.

| Current public member | Bytes | SHA1, matching the displayed manufacturer value |
| --- | --- | --- |
| `ezgb.dat` | 163840 | `0fdb4bf57c2386993162c51729ca03d05d52109d` |
| `Update_FW7_20261225.gb` | 182284 | `64e9e0775805221a7662358f1b99801df3a7b54b` |

The current ZIP is 125975 bytes, SHA256 `36baaf0c029b6fd0b8fd85f40846eff2b706fd16a19fe6077d8db10083ce1d33`. It contains exactly those two files, with **no bundled README or changelog**. The updater's member timestamp is December 25 at 13:33:08 and the kernel's is December 29 at 11:46:36, with no timezone. Those are archive metadata, not release dates. Both members differ from the older public pair despite having the same respective lengths. Public/private FW7 equivalence was not established. See [fingerprints and access method](../../Resources/Research/Claims/ds_gb_packages.json) and [maker-note limits](#21021).

The same live tab retains **K1.06e/FW6**, whose [November 27 package][J29] remains separately identified:

| Older public member | Bytes | SHA1 |
| --- | --- | --- |
| `ezgb.dat` | 163840 | `6f791ae4d34fc29a773e9b2cd308761b9a0d04ce` |
| `Update_FW6_20261127.gb` | 182284 | `c2493aee4ec1fcd48d81fce256c7bcfcd9e6cae7` |

Its ZIP SHA256 is `6dc6e7e5a680a40b029947561644bfa690094480bbf85b83af769457296abf0a`; it also has no separate readme. Checksums identify bytes, not hardware compatibility. The [public official 1.06 source repository][J25] and its different English binary remain separate from both manufacturer ZIPs.

The earlier December 30 Chinese-folder observation had only two rows per folder. A later ordinary-browser recheck of those same manufacturer-linked folders exposed three rows each: `Update_FW7_20261225.zip` alongside retained FW6/FW4 archives, and `ezgb107c-12-30.zip` alongside retained 1.06c/1.04c archives. The new rows display December 30, 2026; folder dates do not establish initial publication. [Actual firmware folder][J33], [actual kernel folder][J41], [listing/access receipt](../../Resources/Research/Claims/official_download_listings.json).

Both new Chinese archives were downloaded through the observed browser controls and independently inspected:

| Chinese archive | Actual contents and comparison |
| --- | --- |
| `ezgb107c-12-30.zip` | 253415-byte ZIP with only `ezgb.dat`, 491520 bytes; SHA1 `992b637c4906a76498633996c18736bc3ac9625d`. It differs from the English kernel. |
| `Update_FW7_20261225.zip` | 84039-byte ZIP with only `Update_FW7_20261225.gb`, 182284 bytes; its complete member is byte-identical to the English public updater. |

Neither Chinese archive contains a README/changelog. Bounded binary-string inspection reads `FWx  K1.07e` in the English kernel and `FWx  K1.07c` in the Chinese kernel, both at offset 131264; these are literal strings, not runtime HELP-screen tests. Choose the intended language's `ezgb.dat` and preserve the old file; the two differently sized kernels are not interchangeable byte copies. Public English/Chinese updater equality does not establish equality with private December 16 FW7. [Actual package fingerprints](../../Resources/Research/Claims/ds_gb_packages.json).

Historical archives were retrieved separately through CDX-returned manufacturer-host captures:

| Archive | Actual contents | ZIP SHA256 |
| --- | --- | --- |
| [juniorkernel20200310.zip][J42] | 130726 bytes; `ezgb.dat`, `Update_FW4.gb`, `Changelog.txt`, `readme.txt`, plus four AppleDouble sidecars | `4c8b241eba48ecc033a678c27788e1ef164a31a9c8fb855fe669cc3b59bdd7a0` |
| [FW5K105RC.zip][J44] | 211407 bytes; `ezgb.dat`, `Update_FW5_7-31.gb`, plus two AppleDouble sidecars; no readme/changelog | `07f0f4945fab8f5054fb80099f1b4bae406b0e2027c43648cf7ab307dd062bd9` |
| [ezjunior-fw5-0918.zip][J45] | 212119 bytes; `ezgb.dat`, `Update_FW5_2021-9-18.gb`; no readme/changelog | `f1e62c1bc44d3893499b72dcff3c3a3cbbc31b21971148002dc1561d2f7e636c` |

The FW4 payload SHA1s match the manufacturer's historical listing; both July FW5 payload SHA1s match its archived product page. Full member hashes, timestamps and exact access methods are retained in the [package ledger](../../Resources/Research/Claims/ds_gb_packages.json). These historical recoveries identify bytes and documentation, not a recommendation to replace the current public pair or a hardware-tested downgrade route.

<a id="21019"></a>
## [21019] Required Software

A card reader, FAT32 formatting utility when needed, a matching `ezgb.dat`, and GB/GBC files are sufficient for normal use. Firmware updaters are separate `.gb` programs. No EZ Client conversion step is required. Optional alphabetical browsing modifications come from [Luke Esau's original project][J7]; stock K1.04e removed filename sorting. Keep the stock kernel to make a reversible return possible. [Basic operation][J4], [changelog][J5].

For the current source-based community release, the developer names the kernel `ezgb-k1.06-mod-N.M.dat`; copy the matching release to the root as `ezgb.dat` after preserving the old file. Its optional `Update-fw6-mod-N.M.gb` firmware updater performs an internal flash and is a separate choice, with different risks. Read the release prerequisites; do not confuse this community firmware with an official release. Its 1.06 baseline is separate from the newly public official 1.07e/FW7 pair; arbitrary mixing or mod compatibility with that pair has not been qualified. [Current installation instructions][J12].

<a id="21020"></a>
## [21020] Initial Setup

1. Identify the cartridge. If it has been used, finish any pending save backup through its existing working kernel first; then copy the existing card before formatting, replacing software or altering files.
2. Use a known-good 4-32 GB FAT32 card. For stock FW6 use 16 KB or smaller clusters; do not apply an older blanket 32 KB recommendation.
3. Extract the matching package. Put `ezgb.dat` directly in the root, not inside an extra archive-named folder.
4. Add a small `GB` or `GBC` folder with a known-good game or homebrew.
5. Eject the card through the operating system, insert it with console power off, then boot.
6. Complete the save-backup prompt, set time and AUTO SAVE, and note the HELP version information.
7. Test saving and reloading before adding a large library.

Success means the browser opens and the test save survives a complete backup/reload cycle. A missing-kernel error is a file/layout problem to check before flashing. [Basic setup][J4], [FW6 card-format caveat][J6].

<a id="21021"></a>
## [21021] Firmware Installation

1. Identify the current firmware/kernel and the **dated** target package; keep a full card backup and commit any pending save first.
2. Use a known-good supported console, card and fresh healthy cell. A kernel-file replacement is a separate, reversible operation.
3. Read the exact updater's prerequisites. Copy its matched kernel and `.gb` updater, launch it and keep power stable through its explicit completion screen.
4. Reboot as instructed and check HELP; remove the updater from the ordinary games list afterward.

**Affected FW6:** do not launch an updater from stock November 27 FW6 using 32 KB or larger clusters. The updater payload can itself be loaded incorrectly. Resolve the documented loading condition before attempting an internal write. The mod kernel's workaround does not repair early boot loading in all paths. Private FW7 and community-modified firmware are not interchangeable with a publicly listed official package. [Updater analysis][J24], [FW6 limits][J18], [FW7 provenance][J22].

**New public K1.07e/FW7:** the manufacturer says to repeat the upgrade if the card returns to FW4, until FW7 is displayed. The ZIP supplies no separate source-version minimum or migration readme. This is an attributed maker instruction, not inspected enforcement, a complete accepted-source-version range, a universal downgrade/recovery path or a hardware safety test. The maker's ROM/menu/filtering/slower-card notes do not specifically qualify the reproduced large-cluster FW6 fault as repaired. No updater was executed. [Live maker notes](https://www.ezflash.cn/download/), [new package][J39].

**Historical FW4 documentation:** the recovered package's readme calls for FAT32 with 32 KB clusters, describes flicker and a 10-plus-second update, and instructs powering off at the completion prompt instead of pressing reset. It then says to inspect HELP and repeat if it displays FW0, until FW4 appears, using fully charged batteries. These are that package's instructions, without an explicit source-version minimum or inspected enforcement. Its old 32 KB requirement must not be transferred to the affected November 27 FW6 loader, and its timing/retry text is not a guarantee for later updaters or interrupted writes. Neither recovered FW5 archive supplies a separate migration readme. [Actual FW4 readme][J42], [package identities](../../Resources/Research/Claims/ds_gb_packages.json).

<a id="21022"></a>
## [21022] Firmware Recovery

Try a complete matching `ezgb.dat` on a verified FAT32 card before internal flashing. If the kernel file is missing or corrupt, that may restore the menu without altering cartridge firmware. Preserve pending RAM before changing files when possible. The manufacturer advertises recovery but no revision-independent, hardware-tested unbrick sequence was established here. [Product scope][J20].

Original-developer documentation describes FW5-to-FW4 downgrade use for some slow-card problems. This does **not** establish safe downgrades across every FW6/FW7 build, RAM variant or partially interrupted update. Do not run a random updater because its number is lower. JTAG pad numbering also differs by the orientation used in different researchers' diagrams, and two supply pads remain uncertain in the current map. Advanced repair requires a board-specific validated backup and measured rails, not a universal pin list. [Version/recovery limits][J19], [board/JTAG uncertainties][J13].

<a id="21023"></a>
## [21023] Directory Structure

```text
/
  ezgb.dat
  GB/
    Example.gb
  GBC/
    ExampleColor.gbc
  SAVER/
    Example.sav
    ExampleColor.sav
```

`SAVER` is created/used by the kernel; preserve it. `EZFLASHJR.BIN` and `/SAVE/` were incorrect names in the previous guide. A firmware updater is a temporary `.gb` file, not a replacement name for `ezgb.dat`. [Observed operation][J4], [save guide][J10].

<a id="21024"></a>
## [21024] Installing Games

Copy uncompressed GB/GBC files into ordinary folders while the card is in a reader. Keep unique base names so two games do not compete for the same save filename. Do not put zipped archives on the card and assume automatic extraction. Begin with a small set so a failing file can be isolated. Custom mappers/peripherals need separate compatibility checks. [Supported cartridge types][J1], [operation][J4].

<a id="21025"></a>
## [21025] Launching Games

Select a game in the browser and press A. SELECT changes menu tabs; START opens the last/recent-game function according to kernel version. Loading must finish before buttons are pressed or power is removed. A game's own `A+B+START+SELECT` reset is not a documented universal return-to-Junior-menu combination. [Controls][J4], [recent list change][J5].

<a id="21026"></a>
## [21026] Save Management

Gameplay writes the save into cartridge RAM; the kernel later copies pending data to `SAVER` on reset/boot. AUTO SAVE controls that **backup stage**, not continuous in-game SD writing. A healthy cell preserves the pending RAM across ordinary power-off. For a deliberate safe finish, save in-game, wait for completion, press the cartridge reset switch and let backup finish before switching off. [Observed workflow][J4], [backup sequence][J11].

Original-developer analysis shows the pending flag is armed on each launch, not only when a game changes its save. The flag is cleared when entering the backup branch **before** the confirmation prompt. Choosing B/NO can therefore discard the reminder until another game is launched. Do not rely on the prompt appearing indefinitely, or cancel it casually while the only good save is still in RAM. The current official source also clears the flag before calling the prompt, corroborating that order in this later code. Test unfamiliar builds using expendable saves. [Older pending flag map][J15], [current source, lines 446-476][J27].

<a id="21027"></a>
## [21027] Save File Formats

Game backups use `.sav`; mapper/title determines the RAM payload, up to the advertised 128 KB per game. K1.05-era RTC games can append **48 bytes of clock metadata**; the current official 1.06 source also writes a 48-byte record when its RTC-save condition is set. [Current save writer, lines 1829-1865][J28]. That trailer is intentional, distinct from ordinary RAM and not a reason to truncate a file automatically. Preserve headers/trailers until the source and destination formats are understood. MBC30 64 KB support is explicitly in the archived official changelog. [Official limits][J20], [historical changes][J21], [RTC format analysis][J19].

<a id="21028"></a>
## [21028] Save Backup and Restoration

1. Finish an in-game save and reset to the kernel so pending RAM is copied to `SAVER`.
2. Power off, eject the card, and copy the complete `SAVER` directory into a dated backup.
3. To restore, keep both the old card file and the incoming file outside the card first.
4. Ensure no older pending cartridge save will overwrite the restored file at the next backup prompt. Complete that backup before replacing the card file, then restore the correctly named `.sav` with power off.
5. Launch the corresponding game and check a recognizable save point. Keep both originals until verified.

Do not delete the only copy or remove the battery as a first recovery step. [Backup mechanism][J11], [observed prompt behavior][J4].

<a id="21029"></a>
## [21029] Cheat Support

**Not documented in the reviewed stock interface:** a general cheat engine. A patched ROM or a separately documented homebrew tool is different from native cartridge cheat support. The former guide's claim of limited built-in cheats had no supporting evidence. [Stock feature review][J4].

<a id="21030"></a>
## [21030] Theme Support

**Not documented as a stock theme-file interface.** Replacing `ezgb.dat` with a community-modified kernel can change display behavior, but that is not `.skn` theme loading. Consult the original project for supported versions and preserve the stock file. [Kernel modification project][J7].

The current community mod includes selectable themes, fonts and user colors in its own interface. These are community-kernel capabilities, not a stock `.skn` loader. [Current feature list][J12].

<a id="21031"></a>
## [21031] Thumbnail Support

**A general stock game-box-art/thumbnail browser was not established.** Do not copy Omega thumbnail folders to Junior. No manufacturer thumbnail format or directory was found in the reviewed material. [Stock interface][J4].

<a id="21032"></a>
## [21032] Save State Support

**No stock save-state feature was established in the reviewed sources.** Save files are the game's battery-save data, not snapshots of the complete running console. A save-state file from a PC emulator is not a `.sav` replacement. [Feature review][J4].

<a id="21033"></a>
## [21033] Soft Reset Support

The physical cartridge reset switch returns to the loader. This is distinct from a universally intercepted in-game button combination, which is not documented in the reviewed stock kernel. The original software research also distinguishes cartridge-triggered reset from the game's own reset behavior. [Operation][J4], [boot sequence][J11].

<a id="21034"></a>
## [21034] Sleep Mode Support

**No cartridge-provided universal sleep mode was established.** A particular game may include its own pause/sleep behavior. No stock Junior menu option establishing a general sleep feature was found. Do not confuse a screen that is off with a completed microSD save backup. [Stock interface][J4].

<a id="21035"></a>
## [21035] Rumble Support

**Unsupported as native cartridge rumble hardware.** MBC5 ROM mapping does not supply the missing rumble motor. Games with unusual physical peripherals need an explicit compatibility check. [Advertised mapper/features][J1], [component inventory][J3].

<a id="21036"></a>
## [21036] Link and Multiplayer Compatibility

Game Boy link-cable play depends on the game, console and cable. Junior does not add cartridge-specific infrared hardware, such as that associated with HuC1. This is distinct from the Game Boy Color console's built-in infrared port. Particular-game infrared compatibility remains **Unverified**. Using `.sav` does not itself establish N64 Transfer Pak compatibility, and a comprehensive title-by-title link/Transfer Pak matrix remains **Unknown**. Test with copied saves before attempting a trade or transfer involving an important collection. [Junior platform/features][J1], [console infrared port][J37], [HuC1 cartridge infrared][J38].

<a id="21037"></a>
## [21037] Emulation Support

**Not Applicable to ordinary GB/GBC use:** those games run on the console CPU, with cartridge mapper behavior implemented by Junior. GBA, DS and NES emulation are not advertised native functions. Separate GB homebrew interpreters/emulators must meet mapper and memory limits. [Architecture][J2].

<a id="21038"></a>
## [21038] Homebrew Compatibility

Standard GB/GBC homebrew can work when its mapper and save requirements match the implemented cartridge types. Custom hardware and unusual mappers are not guaranteed. The documented clearing of WRAM at startup can matter to programs expecting power-on RAM contents. Record the exact build and kernel when reporting a failure. [Startup behavior][J2], [mapper research][J11].

<a id="21039"></a>
## [21039] Additional Features

AUTO SAVE controls whether the pending-save backup prompt is automatic; it does not make games continuously write to microSD. START behavior changed from a last-played shortcut to a recent-games list in the listed 1.06e release. Community kernels add browsing and accessibility options separately from manufacturer firmware. [Changelog][J5], [original project][J7].

<a id="21040"></a>
## [21040] Known Issues

| Symptom | Evidence and scope |
| --- | --- |
| Selected games corrupt/freeze on stock FW6 with 32 KB or larger clusters | Independently reproduced by the cited developer; 16 KB or smaller clusters or a documented kernel workaround avoid the identified load fault |
| Short coin-cell life | Community reports and RAM substitutions; not proof every Junior is defective |
| Early CGB initialization failures | Version-dependent reports and compatibility changes in firmware history |
| Unsorted stock browser | Intentional K1.04e change, not evidence of bad microSD |
| New public 1.07e/FW7 | Maker reports compatibility/menu/card changes; no independent qualification of the specific FW6 cluster fault or all board/host/mod combinations |

[FW6 investigation][J6], [battery research][J8], [version listing][J5].

<a id="21041"></a>
## [21041] Limitations

No native GBA games, save states, general stock cheats, box-art thumbnails or universal sleep function. Battery-backed pending saves require a working cell if the console is powered off before backup. Firmware, mapper and replacement-console compatibility are not universal. Physical memory substitutions make exact standby behavior revision-dependent. [Stock operation][J4], [hardware research][J3].

<a id="21042"></a>
## [21042] Troubleshooting

| Problem | Start here |
| --- | --- |
| `ezgb.dat` not found | Check exact root filename, extraction and FAT32 before flashing |
| Save missing | Stop playing; copy `SAVER`; complete a pending backup only after preserving existing SD files |
| Battery dry/time lost | Back up with physical reset while powered, then inspect the actual CR1220/holder |
| A few games fail on FW6 | Check cluster size and the documented loading regression |
| Widespread random reboot | Test stock power, another card and another console; distinguish game loading from supply trouble |

Keep the failed card unchanged while testing a spare. Do not format the only save copy. [Setup diagnosis][J4], [FW6 fault][J6], [hardware/battery discussion][J8].

<a id="21043"></a>
## [21043] Hardware Repairs

Battery replacement is the least invasive hardware task after backups, but holder damage is possible. Inspect contacts and shell alignment before soldering. RAM-package replacement described by community investigators is a specialist BGA repair, not a beginner battery fix. The original hardware repository includes photos and electrical research; it does not establish a universal repair procedure for every board. [Hardware documentation][J3], [variant investigation][J8].

<a id="21044"></a>
## [21044] Frequently Asked Questions

**Must I reset before every power-off?** A healthy battery can preserve the pending save until next boot. Resetting and completing backup before shutdown is the safer deliberate workflow.

**Does the battery only power RTC?** No. Pending save/settings retention also depends on it.

**Should I use 32 KB clusters?** Not blindly: stock FW6 has a documented issue at 32 KB or larger. The new public FW7 listing does not independently establish that specific fault is repaired.

**Can I sort alphabetically?** The stock version matters; use a backed-up card and a documented sorting utility or reversible community kernel. [Workflow][J4], [RAM][J9], [FW6 issue][J6], [kernel project][J7].

<a id="21045"></a>
## [21045] Related Guides

[Visual reference photographs](../../Resources/Images/GB_DS.md#1591).

[Save management](../../Docs/Save.md), [setup](../../Docs/Setup.md), [directory structures](../../Docs/Directory_Structure.md), [tools](../../Docs/Recommended_Tools.md), [RTC troubleshooting](../../Troubleshooting/Real_Time_Clock.md), [battery reference](../Batteries.md).

<a id="21046"></a>
## [21046] Sources

- [Original December 12, 2019 announcement][J32], [archived official Junior product specification][J20] and [historical manufacturer download/changelog][J21]
- [Daid's original hardware/architecture research][J2], [photographs/parts][J3] and [backup sequence][J11]
- [GBASP illustrated operation review][J4] and [retailer release listing][J5]
- [Luke Esau's source-based kernel project][J12], [board research][J13], [RAM comparison][J14], [RAM map][J15], [game-buffer investigation][J16], [power measurements][J17], [FW6][J18], [version history][J19], [FW7][J22], [source provenance][J23] and [updater research][J24]
- [Community battery/component reports][J8], [save architecture discussion][J9] and [battery/save guide][J10]
- [Makho's original whole-system current sheet][J35] and [written measurement method][J36]; no media playback reviewed
- [Pan Docs console infrared reference][J37] and [HuC1 cartridge infrared reference][J38]; these distinguish interfaces, not tested Junior title compatibility
- [JoepVK's October 30, 2024 component-face PNG][J46]: independently readable package marking; cropped source composition and empty holder retained as limits.
- [Recovered FW4 package/readme][J42], [original FW5RC product listing and checksums][J43], [July-named FW5 archive][J44] and [separate September-named FW5 archive][J45]

Historical manufacturer pages were recovered through actual CDX-returned HTTP archive snapshots after early automated access failed. A later ordinary parent-browser visit resolved current download access; the live November 27 ZIP and the newly listed December 30 K1.07e/FW7 ZIP were inspected separately, with displayed member checksums as recorded above. The official product list is advertising, not an exhaustive compatibility test. Community research distinguishes hardware measurements, simulation and static analysis. No cartridge was tested for this guide. The [claim ledger](../../Resources/Research/Claims/ds_gb.json) and [research log](../../Resources/Research/DS_GB_Research_Log.md) record source-specific limitations. Credits include EZ-FLASH, Daid, Luke Esau, moon_rabbit, Makho, GBASP and the named forum investigators.

- [Inspected early FW3/K1.03 package][J47]: original member fingerprints, decoded ZIP/raw HTTP identity and historical readme scope

- [Inspected early FW2/K1.01 package][J48]: documentary version/readme scope, raw gzip/decoded ZIP fingerprints and explicit filename-encoding metadata

<a id="21047"></a>
## [21047] Last Verified Date

2026-12-30 for the JoepVK component-face PNG, recovered FW4/FW5 archive identities and original readme, newly observed public K1.07e/FW7 package and notes, bounded official-source recheck, original announcement, website chronology, public-folder receipt and targeted power/infrared reviews; earlier source and package checks retain their December 29 dates in the ledger. No cartridge testing. Remaining gaps: exact first-sale day; a complete manufacturer revision map; the CR1220 versus later research holder-description conflict; a revision-controlled console-power series with a complete written setup; physical validation and byte equivalence of private/public FW7; exact historical/current first-publication times; matching 1.07 source; new-pair cluster/mod compatibility; accepted historical source-version bounds; and exhaustive peripheral/link compatibility. The guide distinguishes physical RAM from its smaller active address map and public releases from privately supplied updates.

January 2, 2027 static inspection checked the early FW3/K1.03 documentation package, raw gzip versus decoded ZIP identity and original-member fingerprints; no runtime, source-minimum or recovery qualification.

January 2, 2027 static inspection checked the earlier changelog-labelled FW2/K1.01 package, raw gzip/decoded ZIP identities, original member fingerprints and filename bytes; no runtime, source-minimum or recovery qualification.

[J1]: https://www.ezflash.cn/product/ezflash-junior/ "Manufacturer Junior product page"
[J2]: https://github.com/daid/ezflashjr/blob/master/doc/General.md "Daid Junior general architecture"
[J3]: https://github.com/daid/ezflashjr/blob/master/hardware/README.md "Daid and contributors Junior hardware identification"
[J4]: https://gbasp.ru/ezflashjunior-en.html "GBASP Junior setup and operation"
[J5]: https://www.ezflashomega.com/pages/EZ-Flash-Junior-Downloads.html "Retailer Junior download listing and changelog"
[J6]: https://github.com/lukesau/ezgb/issues/18 "Luke Esau reproducible FW6 loading issue and fixes"
[J7]: https://github.com/lukesau/ezgb "Luke Esau Junior kernel modification project"
[J8]: https://gbatemp.net/threads/rapid-battery-drain-ez-flash-junior.620759/page-2 "Junior save RAM variants and battery-drain investigation"
[J9]: https://gbatemp.net/threads/how-does-ez-flash-junior-work.673805/ "Junior internal operation discussion with component observations"
[J10]: https://www.gbforever.pl/viewpage.php?page_id=1299 "GBForever Junior guide and battery description"
[J11]: https://github.com/daid/ezflashjr/blob/master/doc/Sequence.md "Original developer Junior boot and backup sequence"
[J12]: https://github.com/lukesau/ezgb/blob/main/README.md "Current source-based community kernel and installation documentation"

[J13]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/hardware-board.md "Junior current board research"
[J14]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/battery-sram-swap.md "Part-specific SRAM and battery comparison"
[J15]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/psram-map.md "Junior accessible RAM map"
[J16]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/game-store.md "Volatile game-buffer observations"
[J17]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/power-design.md "Coin-cell current measurements"
[J18]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/stage0/docs/fw6.md "Dated FW6 regression and tests"
[J19]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/kernel-versions.md "Dated kernels and RTC formats"
[J20]: http://web.archive.org/web/20200202090726/http://www.ezflash.cn:80/product/ezflash-junior/ "Archived official Junior specification"
[J21]: http://web.archive.org/web/20240304081419/https://www.ezflash.cn/download/ "Official historical Junior warning and changelog"
[J22]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/stage0/docs/fw7.md "Privately supplied FW7 and validation limits"
[J23]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/kernel/stock-1.06/README.md "Manufacturer-supplied source provenance"
[J24]: https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/stage0/docs/updater.md "Junior updater prerequisites and risks"

[J25]: https://github.com/ezflash-team/ezgbkernel/tree/5dc2758e5cdfce28ed0cbb1a3b2ac204ca585ec7 "Official public Junior K1.06 source and Apache-2.0 license"
[J26]: https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/ "Manufacturer confirms new GitHub organization"

[J27]: https://github.com/ezflash-team/ezgbkernel/blob/5dc2758e5cdfce28ed0cbb1a3b2ac204ca585ec7/source/main.c "Official directory bound and pending-save order"
[J28]: https://github.com/ezflash-team/ezgbkernel/blob/5dc2758e5cdfce28ed0cbb1a3b2ac204ca585ec7/source/Bank_fun.c "Official current save path and RTC writer"

[J29]: https://www.ezflash.cn/zip/juniorkernel20261127.zip "Live official Junior November 27 package"

[J30]: https://www.beyondconsoles.tk/2025/04/ez-flash-junior-review-ezflashcn.html "Original photographed Junior board and cell"
[J31]: https://dtsheet.com/doc/314821/spansion-s71gl064a08bfw0f2 "Spansion document body S71GL032A_00_A0, ordering pages 10-11; mirror title differs"

[J32]: http://web.archive.org/web/20200227163841/http://www.ezflash.cn:80/ez-flash-junior-announced/ "Original manufacturer announcement dated December 12, 2019"

[J33]: https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=42098142&fk=924a55 "Manufacturer-linked Chinese public Junior firmware folder, observed December 30"

[J34]: https://github.com/lukesau/ezgb/issues/16 "Original version-specific Game Boy Player and GBI user reports"

[J35]: https://docs.google.com/spreadsheets/d/1baIDOZlUjERhOsmc5Uexz-6v63oGIfMhQQ3zYBDSzL8/edit?usp=sharing "Makho original public whole-system current sheet, Sheet1 row 30"
[J36]: https://www.youtube.com/watch?v=HrGTzSrdCyA "Written test-method description; no media playback reviewed"

[J37]: https://github.com/gbdev/pandocs/blob/master/src/CGB_Registers.md#ff56--rp-cgb-mode-only-infrared-communications-port "Pan Docs FF56: Game Boy Color console infrared port"
[J38]: https://github.com/gbdev/pandocs/blob/master/src/HuC1.md "Pan Docs HuC1 cartridge-specific infrared interface"

[J39]: https://www.ezflash.cn/zip/juniorkernel20261230.zip "Official public Junior K1.07e/FW7 ZIP observed December 30, 2026"
[J40]: https://github.com/ezflash-team/ezgbkernel/blob/5dc2758e5cdfce28ed0cbb1a3b2ac204ca585ec7/source/ui_text.h "Official repository header still labels K1.06e/c at the December 30 recheck"

[J41]: https://url42.ctfile.com/d/12804142-42098127-b9cf20?folder_id=42098160&fk=30fe76 "Actual manufacturer-linked Chinese Junior kernel folder, rechecked December 30, 2026"

[J42]: http://web.archive.org/web/20200607002830id_/http://www.ezflash.cn/zip/juniorkernel20200310.zip "Actual recovered official K1.04e/FW4 ZIP with original readme and changelog"
[J43]: http://web.archive.org/web/20200928031744id_/https://www.ezflash.cn/product/ezflash-junior/ "Original product page links FW5K105RC.zip and publishes both payload SHA1s"
[J44]: http://web.archive.org/web/20210628014603id_/https://www.ezflash.cn/zip/FW5K105RC.zip "Actual recovered original July-named FW5RC ZIP"
[J45]: http://web.archive.org/web/20220108101209id_/https://www.ezflash.cn/zip/ezjunior-fw5-0918.zip "Actual recovered manufacturer-host September-named FW5 ZIP"

[J46]: https://gbatemp.net/threads/rapid-battery-drain-ez-flash-junior.620759/post-10529411 "Original JoepVK Junior component-face attachment 468185; post 26 on the same page corrects the initial marking interpretation"

[J47]: http://web.archive.org/web/20200119035210id_/http://www.ezflash.cn/zip/juniorkernel20200112.zip "Actual early Junior response/decoded ZIP; FW3 K1.03 documentary label and version-specific readme scope"

[J48]: http://web.archive.org/web/20200106021255id_/http://www.ezflash.cn/zip/juniorkernel20200104.zip "Actual early Junior raw/decoded archive; FW2 K1.01 documentary label and historical readme/filename scope"
