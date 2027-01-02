<a id="0500"></a>
# [0500] Firmware and kernel directory

[Return to Index](../README.md) | [Previous Section](Setup.md) | [Next Section](Directory_Structure.md)

Applicable models: all, including older linker/client devices for which an SD kernel is Not Applicable. Research window: 2026-12-29 to 2026-12-30.

**Find your files:** choose your cartridge in the [version overview](#0502), then open its model entry for exact files, prerequisites and installation steps. For older downloads, use the [recorded package index](Firmware_Packages.md#0530). Unofficial alternatives have separate [community project profiles](../Resources/Community/README.md).

<a id="0501"></a>
## [0501] Firmware, kernel, and package evidence

A kernel is the menu/loader; firmware is lower-level cartridge programming. A single update file can include both. EZClient/EZ3 Manager are PC applications, not modern SD kernels. [Glossary](Glossary.md).

Automated manufacturer requests and ordinary browser access have different results. All seven English download tabs and the linked Chinese public firmware folders were read on December 30; the [listing audit](../Resources/Research/Claims/official_download_listings.json) records their scope. The deeper audit separately retrieved actual current and archived packages and full manuals, inspected selected files without running them, and compared some binaries with official source-repository files. Access limits remain attached to each source. Each product record distinguishes a listing, an accessed archive, static inspection and source/binary equivalence; none establishes physical update success. A listed filename, member timestamp or package date is not sufficient byte-level validation. We do not distribute mirrored firmware. See the [research logs](../RESEARCH_STATUS.md) and [external-link report](../Resources/Research/External_Links.json).

Official development moved to [ezflash-team](https://github.com/ezflash-team), as documented in the [manufacturer representative's announcement](https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/). Air, BLUE and Junior now have separately identified public official repositories; old-account searches alone were incomplete. Source publication, kernel version and low-level firmware version remain separate facts.

**Use only software for the identified cartridge and revision.** Preserve pending saves, then export fixed-cartridge data or copy the removable card as appropriate; verify power and updater prerequisites. Do not rename another model's binary. A downgrade is Unverified unless its release documentation explicitly supports that source/target/hardware combination. The Redux record is historical identification only; its operational launcher setup is outside this guide's validated procedures.

<a id="0502"></a>
## [0502] Version and compatibility overview

Use the [recorded package index](Firmware_Packages.md#0530) for exact archive filenames, original/captured links, sizes, SHA-256 values and inspection limits. Use the [community directory](../Resources/Community/README.md) for unofficial alternatives and their separate hardware qualifications.

| Model / detail | Kernel or client | Firmware |
| --- | --- | --- |
| [EZ-Flash I](#0510) | EZClient 3.25 in current manufacturer Legacy listing; 3.26 contemporary later release | Client-generated loader; no standalone version |
| [EZ-Flash II](#0511) | EZClient 3.25 in current manufacturer Legacy listing; 3.26 contemporary later release | Client-generated loader; no standalone version |
| [EZ-Flash III](#0512) | EZ3Manager 2.22 captured package extracted; GBA/NDS OS are separate components | Captured NDS member label V1.72 differs from client OS 1.04 text; installed runtime and GBA public version unverified |
| [EZ-Flash IV](#0513) | 2.05, original-host archive and payload inspected | EZ4 loader; no separate number verified |
| [EZ-Flash Reform](#0514) | 2.05, original-host archive and payload inspected | EZ4 loader; no separate number verified |
| [EZ-Flash IV Lite](#0515) | Historical board-specific EZ4 loader; 2.05 support Unverified | Not separately numbered in reviewed documentation |
| [EZ-Flash IV Lite Compact](#0516) | Historical board-specific EZ4 loader; 2.05 support Unverified | Not separately numbered in reviewed documentation |
| [EZ-Flash IV Lite Deluxe](#0517) | Historical board-specific EZ4 loader; 2.05 support Unverified | Not separately numbered in reviewed documentation |
| [EZ-FLASH OMEGA](#0518) | 1.10 | 9.0 |
| [EZ-FLASH OMEGA Definitive Edition](#0519) | 1.06 | Rev.A 5 / Rev.B 7 |
| [EZ-FLASH Air](#0520) | 1.06 | 5 |
| [EZ-FLASH OMEGA Definitive Edition B](#0521) | 1.02 | 3 |
| [EZ-FLASH Junior](#0522) | 1.07e/c public language-specific binaries; separate official 1.06e/c source | Public FW7; older public FW6 and private December 16 FW7 remain distinct |
| [EZ-FLASH Parallel](#0523) | 1.06 | Not separately numbered in reviewed public releases |
| [EZ-FLASH 3in1](#0524) | Not Applicable | Not Applicable |
| [EZ-FLASH V](#0525) | 2.0RC20, highest recovered official listing | Original internal-loader transition documented; not a Vi updater |
| [EZ-FLASH V Plus](#0526) | 2.0RC20, highest recovered official listing | Do not use original V bootstrap or Vi updater |
| [EZ-FLASH Vi](#0527) | Installed pre-v101 firmware: ez5sys.bin/2.0RC20; post-v101 generation on H705/H805: ez5isys.bin/3.0OB8 | v101 source minimum v12; v103/v104/v105/v108 baseline v101; v107 special recovery; separate 106A readme omits minimum, bundled UI asks for v101 first; enforcement/safety unassessed |
| [EZ-FLASH Redux](#0528) | Historical Launcher 1.0 listing | Product advertises upgradability; exact low-level version inventory Unknown |

<a id="0503"></a>
## [0503] Installation and recovery rules

1. Identify the product, PCB revision, and installed versions.
2. Preserve pending saves before changing software. For I/II, export through the matching writer/client; for III, export the EZ-Disk and relevant save/state data. For removable-card products, finish the model-specific pending save backup and then copy the whole card.
3. Read the exact release's supported hardware, prerequisites, known issues, and migration steps.
4. Extract only the matching package and follow the model page's installation procedure.
5. Keep stable power throughout an active update. Do not assume an unchanged progress display means it is safe to interrupt.
6. Reboot as instructed, confirm versions, and test a disposable game/save.
7. If unsuccessful, preserve the old files and diagnose before attempting recovery.

Original Omega has a [manufacturer recovery PDF](https://www.ezflash.cn/zip/recovery-en.pdf). Its button sequences are not a universal recovery mode. Air NOR-manager migration requires its documented erase after backup. Junior FW6 requires the cluster-size/update warning below. Vi updaters require exact hardware IDs.

<a id="0510"></a>
## [0510] EZ-Flash I

[Model reference](../Models/GBA/2002_EZ-Flash_I.md) | [Installation steps](../Models/GBA/2002_EZ-Flash_I.md#20121) | [Firmware history](../Models/GBA/2002_EZ-Flash_I.md#20116) | [Kernel history](../Models/GBA/2002_EZ-Flash_I.md#20117)

| Field | Reference |
| --- | --- |
| Kernel / client | EZClient 3.25 in current manufacturer Legacy listing; 3.26 contemporary later release |
| Firmware | Client-generated loader; no standalone version |
| Release date evidence | 3.25 manufacturer announcement 2006-03-17; 3.26 in use by July 2006, exact original day unknown |
| Exact files | ezc325.zip; no SD-card kernel |
| Supported hardware | Matched cartridge and external writer; early revisions differ |
| Download target | [Original source](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm) |
| Changelog / provenance | [Original source](http://web.archive.org/web/20051224020640/http://www.ezflash.cn:80/zip/ezc312.zip) |
| Installation | Export saves; install complete matching EZClient/driver; write loader through identified USB writer |
| Known issues | Legacy drivers; wrong capacity; detection; depleted retention cell; early EZ2Writer 1.x explicitly excludes I; original 1.08 removes EZF support and can reject early white hardware |
| Recovery | Export first; stable matching writer/driver; universal procedure unverified |
| Downgrade compatibility | Unknown by revision |
| Archived versions | Early original-I 1.00–1.05 history listed by retailer 2002-06-14; its 1.05 payloads unrecovered. Later manufacturer directories preserve 1.06/1.07, Classic/Transparent 1.07b/c and unified-I 1.08; separate original-I 2.xx and later unified I/II history remain linked. |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Current manufacturer Legacy tab read December 30 and lists 3.25; earlier official-origin archive statically inspected separately. This listing recheck did not download or compare current bytes; no application, driver or hardware execution; June 14, 2002 retailer listing/history previously checked |

<a id="0511"></a>
## [0511] EZ-Flash II

[Model reference](../Models/GBA/2003_EZ-Flash_II.md) | [Installation steps](../Models/GBA/2003_EZ-Flash_II.md#20221) | [Firmware history](../Models/GBA/2003_EZ-Flash_II.md#20216) | [Kernel history](../Models/GBA/2003_EZ-Flash_II.md#20217)

| Field | Reference |
| --- | --- |
| Kernel / client | EZClient 3.25 in current manufacturer Legacy listing; 3.26 contemporary later release |
| Firmware | Client-generated loader; no standalone version |
| Release date evidence | 3.25 manufacturer announcement 2006-03-17; 3.26 in use by July 2006, exact original day unknown |
| Exact files | ezc325.zip; no SD-card kernel |
| Supported hardware | Matched cartridge and external writer; early standard-II and PowerStar drivers differ; early EZ2Writer 1.x excludes I |
| Download target | [Original source](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm) |
| Changelog / provenance | [Original source](http://web.archive.org/web/20051224020640/http://www.ezflash.cn:80/zip/ezc312.zip) |
| Installation | Export saves; install complete matching EZClient/driver; write loader through identified USB writer |
| Known issues | Legacy drivers; wrong capacity; detection; depleted retention cell; unofficial II Writer offers modern hosts but only AMD-pair 256 Mbit author-tested |
| Recovery | Export first; stable matching writer/driver; universal procedure unverified |
| Downgrade compatibility | Unknown by revision |
| Archived versions | Separate 2003 EZWriter 2.xx/EZ2Writer 1.xx branches; original-host EZClient packages/history plus dated 3.15/3.16 and later client records; see [I/II release history](../Models/GBA/Kernel_Updates/2001_EZ-Flash_Advance.md) |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Current manufacturer Legacy tab read December 30 and lists 3.25; earlier official-origin archive statically inspected separately. This listing recheck did not download or compare current bytes; no application, driver or hardware execution |

<a id="0512"></a>
## [0512] EZ-Flash III

[Model reference](../Models/GBA/2005_EZ-Flash_III.md) | [Installation steps](../Models/GBA/2005_EZ-Flash_III.md#20321) | [Firmware history](../Models/GBA/2005_EZ-Flash_III.md#20316) | [Kernel history](../Models/GBA/2005_EZ-Flash_III.md#20317)

| Field | Reference |
| --- | --- |
| Kernel / client | EZ3Manager 2.22 captured package extracted; GBA/NDS OS are separate components |
| Firmware | Captured NDS member label V1.72 differs from client OS 1.04 text; installed runtime and GBA public version unverified |
| Release date evidence | 2.22 reported by 2006-10-25; exact manufacturer release day not established |
| Exact files | ez3manager222.rar: New_EZManage.exe, sysbin/loader_GBA.bin and sysbin/loader_NDS.bin; no SD installer |
| Supported hardware | Identified III capacity/PCB and matching writer |
| Download target | [Original source](http://web.archive.org/web/20161106144955/http://www.ezflash.cn:80/download/) |
| Changelog / provenance | [Release history](../Models/GBA/Kernel_Updates/2005_EZ-Flash_III.md) |
| Installation | If the existing EZPDA starts, let pending SRAM backup finish without L before exporting the whole readable EZ-Disk, including Saver, numbered normal saves and states outside Saver; if it cannot start, preserve readable data without assuming the latest SRAM save is included. Match manager/driver and capacity; install EZ3 OS through writer only if needed |
| Known issues | Board/writer mode and driver matching; evaluation 2.09 save loss; 2.09AA host-file deletion reported; mutable 2.09 ZIP revisions; 2.21 retailer-board pairing not universal; 2.22 UI/PE labels conflict with actual bundled NDS label; manual and embedded-help save shortcuts vary |
| Recovery | Export accessible data; erase utilities can destroy saves |
| Downgrade compatibility | Unknown by revision |
| Archived versions | Original 2004/2005 announcement index and 2005/2006 EN articles; original-host manifests; 2.09 evaluation/final/revised are distinct; see model history; all retrieved RAR selected members now extract successfully; captured component comparison and reused-manual limits recorded in history; separate Winsunx ez3manager20.zip captured 2005-11-08: compiled 2.0, stale PE 1.0.0.1, retailer provenance rather than untouched manufacturer release bytes |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Original archive hashes and selected-member CRCs checked; 2.22 EXE/resources/loaders extracted and statically inspected; stale labels and captured-byte limits explicit; no hardware execution; retailer 2.0 ZIP manifest and two selected member CRCs/hashes checked statically, with source/capture/member dates kept separate |

<a id="0513"></a>
## [0513] EZ-Flash IV

[Model reference](../Models/GBA/2005_EZ-Flash_IV.md) | [Installation steps](../Models/GBA/2005_EZ-Flash_IV.md#20421) | [Firmware history](../Models/GBA/2005_EZ-Flash_IV.md#20416) | [Kernel history](../Models/GBA/2005_EZ-Flash_IV.md#20417)

| Field | Reference |
| --- | --- |
| Kernel / client | 2.05, original-host archive and payload inspected |
| Firmware | EZ4 loader; no separate number verified |
| Release date evidence | Exact day unknown |
| Exact files | ezfla_up.bin in ez4_20180104.zip |
| Supported hardware | Supported standard IV and Reform; Lite variants unverified |
| Download target | [Original source](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip) |
| Changelog / provenance | [Original source](http://web.archive.org/web/20170726022809/http://www.ezflash.cn:80/ez4quicktutorial.html) |
| Installation | Back up SAVER; confirm board/card/package; root ezfla_up.bin; hold R for documented GBA updater |
| Known issues | GSS conflicts; old cache; pending saves; early update media; bundled tutorial says SAVE while payload contains /SAVER; 20060524 NDS save backups must finish in NDS mode before GBA mode; 20060525 adds GBA long filenames; historical EZ4Client workflow requires the matching generated saver/&lt;basename&gt;.sav for backup/loading |
| Recovery | Matching package/spare supported card if updater works; universal recovery unknown |
| Downgrade compatibility | Unknown across all revisions |
| Archived versions | Original manufacturer 2006 update collection now supplies individually dated April 24-May 25 loader/client entries and early long-filename save-migration warnings; original 2.00-2.04 announcement dates recovered; 2.04 adds Reform 2017-10-30; captured 2.05 bytes verified, detailed original 2.05 changes missing |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Original-host 2.05 ZIP and update binary statically inspected; SHA1 2884e3e622f100250660bc2810245ba552b90cdb; no hardware execution; targeted original 2006 history checked December 30; 2.05 payload inspection remains December 29 |

<a id="0514"></a>
## [0514] EZ-Flash Reform

[Model reference](../Models/GBA/2017_EZ-Flash_Reform.md) | [Installation steps](../Models/GBA/2017_EZ-Flash_Reform.md#20521) | [Firmware history](../Models/GBA/2017_EZ-Flash_Reform.md#20516) | [Kernel history](../Models/GBA/2017_EZ-Flash_Reform.md#20517)

| Field | Reference |
| --- | --- |
| Kernel / client | 2.05, original-host archive and payload inspected |
| Firmware | EZ4 loader; no separate number verified |
| Release date evidence | Exact day unknown |
| Exact files | ezfla_up.bin in ez4_20180104.zip |
| Supported hardware | Supported standard IV and Reform; Lite variants unverified |
| Download target | [Original source](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip) |
| Changelog / provenance | [Original source](http://web.archive.org/web/20170726022809/http://www.ezflash.cn:80/ez4quicktutorial.html) |
| Installation | Back up SAVER; confirm board/card/package; root ezfla_up.bin; hold R for documented GBA updater |
| Known issues | GSS conflicts; old cache; pending saves; bundled tutorial says SAVE while payload contains /SAVER |
| Recovery | Matching package/spare supported card if updater works; universal recovery unknown |
| Downgrade compatibility | Unknown across all revisions |
| Archived versions | Original 2.00/2.01/2.02/2.03/2.04 announcement dates recovered; 2.04 adds Reform 2017-10-30; captured 2.05 bytes verified, detailed original 2.05 changes missing |
| Last reviewed | 2026-12-29 |
| Evidence / payload status | Original-host 2.05 ZIP and update binary statically inspected; SHA1 2884e3e622f100250660bc2810245ba552b90cdb; no hardware execution |

<a id="0515"></a>
## [0515] EZ-Flash IV Lite

[Model reference](../Models/GBA/2006_EZ-Flash_IV_Lite.md) | [Installation steps](../Models/GBA/2006_EZ-Flash_IV_Lite.md#22021) | [Firmware history](../Models/GBA/2006_EZ-Flash_IV_Lite.md#22016) | [Kernel history](../Models/GBA/2006_EZ-Flash_IV_Lite.md#22017)

| Field | Reference |
| --- | --- |
| Kernel / client | Historical board-specific EZ4 loader; 2.05 support Unverified |
| Firmware | Not separately numbered in reviewed documentation |
| Release date evidence | Unknown original loader release dates |
| Exact files | ezfla_up.bin only if exact package supports board |
| Supported hardware | EZ-Flash IV Lite |
| Download target | [Original source](https://www.ezflash.cn/download/) |
| Changelog / provenance | [Original source](https://gbatemp.net/threads/ez-flash-iv-lite-review.36216/) |
| Installation | Preserve working loader; exact board support required before flashing |
| Known issues | Modern SDHC/kernel compatibility unverified on the exact Lite-family board; historical EZ4Client workflow requires the matching generated saver/&lt;basename&gt;.sav for backup/loading |
| Recovery | Export pending SRAM first; no universal recovery verified |
| Downgrade compatibility | Unknown by revision |
| Archived versions | Historical 2006 loader/client workflows documented in contemporary reviews |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Historical independent reviews; current manufacturer Legacy tab labels 2.05/1.78 for IV MicroSD, not this exact Lite variant. Lite-specific compatibility remains unverified; no update performed |

<a id="0516"></a>
## [0516] EZ-Flash IV Lite Compact

[Model reference](../Models/GBA/2006_EZ-Flash_IV_Lite_Compact.md) | [Installation steps](../Models/GBA/2006_EZ-Flash_IV_Lite_Compact.md#22121) | [Firmware history](../Models/GBA/2006_EZ-Flash_IV_Lite_Compact.md#22116) | [Kernel history](../Models/GBA/2006_EZ-Flash_IV_Lite_Compact.md#22117)

| Field | Reference |
| --- | --- |
| Kernel / client | Historical board-specific EZ4 loader; 2.05 support Unverified |
| Firmware | Not separately numbered in reviewed documentation |
| Release date evidence | Unknown original loader release dates |
| Exact files | ezfla_up.bin only if exact package supports board |
| Supported hardware | EZ-Flash IV Lite Compact |
| Download target | [Original source](https://www.ezflash.cn/download/) |
| Changelog / provenance | [Original source](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/) |
| Installation | Preserve working loader; exact board support required before flashing |
| Known issues | Modern SDHC/kernel compatibility unverified; Compact rejects stock GBA games; historical EZ4Client workflow requires the matching generated saver/&lt;basename&gt;.sav for backup/loading; historical DS automatic backup can be skipped by any key/touch; forced backup cannot |
| Recovery | Export pending SRAM first; no universal recovery verified |
| Downgrade compatibility | Unknown by revision |
| Archived versions | Historical 2006 loader/client workflows documented in contemporary reviews |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Historical independent reviews; current manufacturer Legacy tab labels 2.05/1.78 for IV MicroSD, not this exact Lite variant. Lite-specific compatibility remains unverified; no update performed |

<a id="0517"></a>
## [0517] EZ-Flash IV Lite Deluxe

[Model reference](../Models/GBA/2006_EZ-Flash_IV_Lite_Deluxe.md) | [Installation steps](../Models/GBA/2006_EZ-Flash_IV_Lite_Deluxe.md#22221) | [Firmware history](../Models/GBA/2006_EZ-Flash_IV_Lite_Deluxe.md#22216) | [Kernel history](../Models/GBA/2006_EZ-Flash_IV_Lite_Deluxe.md#22217)

| Field | Reference |
| --- | --- |
| Kernel / client | Historical board-specific EZ4 loader; 2.05 support Unverified |
| Firmware | Not separately numbered in reviewed documentation |
| Release date evidence | Unknown original loader release dates |
| Exact files | ezfla_up.bin only if exact package supports board |
| Supported hardware | EZ-Flash IV Lite Deluxe |
| Download target | [Original source](https://www.ezflash.cn/download/) |
| Changelog / provenance | [Original source](https://gbatemp.net/threads/review-ez4lite-deluxe-compact-dsl.37006/) |
| Installation | Preserve working loader; exact board support required before flashing |
| Known issues | SDHC Community Reported without exact kernel/card/revision; modern kernel compatibility remains Unverified; historical EZ4Client workflow requires the matching generated saver/&lt;basename&gt;.sav for backup/loading |
| Recovery | Export pending SRAM first; no universal recovery verified |
| Downgrade compatibility | Unknown by revision |
| Archived versions | Historical 2006 loader/client workflows documented in contemporary reviews |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Historical independent reviews; current manufacturer Legacy tab labels 2.05/1.78 for IV MicroSD, not this exact Lite variant. Lite-specific compatibility remains unverified; no update performed |

<a id="0518"></a>
## [0518] EZ-FLASH OMEGA

[Model reference](../Models/GBA/2018_EZ-Flash_Omega.md) | [Installation steps](../Models/GBA/2018_EZ-Flash_Omega.md#20621) | [Firmware history](../Models/GBA/2018_EZ-Flash_Omega.md#20616) | [Kernel history](../Models/GBA/2018_EZ-Flash_Omega.md#20617)

| Field | Reference |
| --- | --- |
| Kernel / client | 1.10 |
| Firmware | 9.0 |
| Release date evidence | Official source commit 2024-09-06; exact first package publication not established |
| Exact files | ezkernel.bin |
| Supported hardware | OMEGA board; GBA and DS Lite interchangeable shells; no A/B switch |
| Download target | [Original source](https://www.ezflash.cn/zip/omegakernel20240905.zip) |
| Changelog / provenance | [Retailer reference](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Downloads.html) |
| Installation | Finish native GBA saving, wait at least 2-3 seconds (counting to five is advised), power off and copy SD files externally. For the stock 1.10 embedded emulator, use L+R, wait and power off rather than EXIT. Put ezkernel.bin at root, hold R at power-on and finish the prompted stages. |
| Known issues | Historical freezing before FW8; Fire Emblem autosave removal; title-dependent addon compatibility |
| Recovery | Normal R update first; original OMEGA recovery image only, special prepared card |
| Downgrade compatibility | Historical May 15, 2018 manufacturer diagnostic for affected original-OMEGA FW4 units still able to boot the kernel; K1.02 would prompt FW4 again. Not dead-card recovery or a current recommendation; universal revision/source-version matrix Unknown. |
| Archived versions | Actual K1.08/FW8, K1.09/FW9 and current K1.10/FW9 publisher archives inspected; separate listed K1.08/FW9 not collapsed into inspected K1.08 bytes. Earlier 1.00-1.10 history retained; no universal source/downgrade matrix. Ten additional early replay acquisitions contain eight distinct decoded packages/kernels labelled K1.00–1.07; a separate 2018 FW3 diagnostic archive is retained. These observations are not separately authenticated releases, and kernel labels do not establish embedded firmware. |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Archived manufacturer ZIP inspected: ezkernel.bin, 1,400,972 bytes, SHA-1 ecbcddbde9e398103b47844e6c5d3c23167afc6d; no execution or hardware test. Historical 1.08 and 1.09 kernels are 1399380 bytes with SHA1s 40caf88d67c34ade3c94d4549c6f81b0fa766535 and b3e2362ccd0d77a93f338e505fc113099a93124c, each matching original maker listings. Bilingual readmes inspected, no explicit source minimum; 1.09 includes a version-specific UI offset reference. Early package manifests/readmes and member hashes/CRCs inspected statically; received 1.07 member matches the later maker checksum. Four early replay raw digests and the separate diagnostic raw digest differ from observed CDX. One received GZIP-wrapped entity decodes exactly to the retained plain 1.06 ZIP; publisher compression and first-release identity are not inferred. |

<a id="0519"></a>
## [0519] EZ-FLASH OMEGA Definitive Edition

[Model reference](../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md) | [Installation steps](../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20721) | [Firmware history](../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20716) | [Kernel history](../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20717)

| Field | Reference |
| --- | --- |
| Kernel / client | 1.06 |
| Firmware | Rev.A 5 / Rev.B 7 |
| Release date evidence | Official source/binary commit 2025-09-08; exact first package publication not established |
| Exact files | ezkernelnew.bin |
| Supported hardware | Original OMEGA DE Rev.A/LX9 or EZODE Rev.B/LX16; separate from blue EZODE-B |
| Download target | [Original source](https://www.ezflash.cn/zip/omegade-k1.06-fw7.zip) |
| Changelog / provenance | [Retailer reference](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-Downloads.html) |
| Installation | Complete pending FRAM-to-SD backup through the working kernel before copying saves and readable card files externally. Use the model-specific root updater in Mode A, hold R at power-on and finish any prompted firmware stage; verify installed versions afterward. |
| Known issues | FW2 withdrawn; S71 EEPROM and small Rev.B batch fixes; stale K105 and checksum text |
| Recovery | Normal R updater first; original-DE-specific prepared recovery image only |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | Actual K1.03 archives labelled FW4, FW5 and FW6 have three different complete updater files despite the same K1.03 label; the FW6-labelled bundle explicitly assigns FW5/Rev.A and FW6/Rev.B; FW5 maker page explicitly lists both original Rev.A/Rev.B, earlier FW4 Rev.B scope unestablished. Actual 1.04 bundle FW5/Rev.A and FW6/Rev.B, 1.05/1.06 bundles FW5/Rev.A and FW7/Rev.B inspected. Earlier history/FW2 withdrawal preserved; no inferred safe transition ladder. |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Archived manufacturer 1.06 ZIP contains the matching official ezkernelnew.bin member: 2,562,524 bytes, SHA1 939be5c5aef62c3465b99d7bdd8311db1c96ac1a. Retailer checksum text belongs to 1.05. The linked histories retain matching original 1.04/1.05 evidence and three distinct complete K1.03 updaters with revision-specific firmware labels; a shared kernel number does not imply identical bytes. S98 020-suffix support was already documented with 1.05. The unchanged bundled manuals supply no version-specific transition ladder. No updater execution or hardware test. |

<a id="0520"></a>
## [0520] EZ-FLASH Air

[Model reference](../Models/GBA/2025_EZ-Flash_Air.md) | [Installation steps](../Models/GBA/2025_EZ-Flash_Air.md#20821) | [Firmware history](../Models/GBA/2025_EZ-Flash_Air.md#20816) | [Kernel history](../Models/GBA/2025_EZ-Flash_Air.md#20817)

| Field | Reference |
| --- | --- |
| Kernel / client | 1.06 |
| Firmware | 5 |
| Release date evidence | Current ZIP member timestamp 2026-09-29; official FW5 source revision 2026-10-14; exact first publication not established |
| Exact files | ezairkernel.bin |
| Supported hardware | Air GBA board, mode switch and CR1220 holder |
| Download target | [Original source](https://www.ezflash.cn/zip/air20260929.zip) |
| Changelog / provenance | [Retailer reference](https://www.ezflashomega.com/pages/EZ-Flash-Air-Downloads.html) |
| Installation | Complete pending SRAM-to-SD backup, then copy saves, readable card files and original program copies externally. Put ezairkernel.bin at root, use Mode A, hold R at power-on and finish prompted stages. The FW5/K1.06 upgrade requires FORMAT or complete deletion of NOR ROMs before first rewrite, separately from the earlier FW4/K1.05 migration. |
| Known issues | New NOR layout requires complete erase/reinstallation; NOR and save reports remain configuration-specific |
| Recovery | Normal R updater; complete Air loader-image recovery and downgrade matrix Unknown |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | Actual original 1.01, publisher and community 1.02, original 1.04/FW3, intermediate 1.05/FW4 and current 1.06/FW5 ZIPs inspected. Entire received publisher/community 1.02 ZIP bytes match; 1.01/1.02 firmware pairings remain unestablished. Cumulative changelogs identify revoked 1.03/FW2. Intermediate CTFile/retailer ZIP bytes also match. |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Current manufacturer 1.06/FW5 archive inspected; ezairkernel.bin is 2,123,424 bytes, SHA1 facf8094914bb23bf19f4d9a45c7f81547230c61. Its resource matches official source image.bin. The linked histories retain historical archive/member fingerprints and the separate FW4/FW5 NOR-erasure requirements. The actual publisher 1.02 ZIP now matches the earlier community container in complete bytes; its kernel matches the historical manufacturer SHA1. Firmware pairings for 1.01/1.02 remain unestablished. Source-version bounds and safe recovery/downgrades remain unqualified. No updater execution or hardware test. |

<a id="0521"></a>
## [0521] EZ-FLASH OMEGA Definitive Edition B

[Model reference](../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md) | [Installation steps](../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20921) | [Firmware history](../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20916) | [Kernel history](../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20917)

| Field | Reference |
| --- | --- |
| Kernel / client | 1.02 |
| Firmware | 3 |
| Release date evidence | Current ZIP member timestamp 2026-08-10; official source-content commit dated 2026-11-10; exact first publication not established |
| Exact files | ezbluekernel.bin |
| Supported hardware | Blue EZODE-B, Rev.BLUE; separate from original EZODE Rev.B |
| Download target | [Original source](https://www.ezflash.cn/zip/omegade-B-F3K102.zip) |
| Changelog / provenance | [Retailer reference](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-B-Downloads.html) |
| Installation | Complete pending FRAM-to-SD backup through the working kernel before copying saves and readable card files externally. Use the model-specific root updater in Mode A, hold R at power-on and finish any prompted firmware stage; verify installed versions afterward. |
| Known issues | NOR compatibility changes; sleep/state reports under FW3/K1.02 remain sample-specific. Multiple BLUE Mode B RAM-detection reports remain unresolved; thread supplies no exact FW/K pair or confirmed fix. |
| Recovery | Normal R updater; blue-specific full recovery image/downgrade matrix Unknown |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | Actual manufacturer-linked F1/F2 ZIPs inspected: one-member kernels with K:1.00 and K:1.01. Initial member matches historical English displayed SHA1, but English ZIP bytes were not retrieved. Separate pictured FW1/K1.01 provenance and universal source-version/downgrade matrix remain unresolved. |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Current manufacturer 1.02/FW3 ZIP inspected: ezbluekernel.bin, 2,124,252 bytes, SHA-1 ff66ff0413dea3715023c8f04e51faaf96b87014. Resource suffix exactly matches official source image.bin. ZIP contains only updater. No execution or hardware test. Older ezode-B-F1K1.zip and omegade-B-F2K101.zip kernel SHA1s are beafff0c9b3bbf3ba30276bc5f4a73108d3dd75e and b88429c98aa28f7f0d857632c68785286aa82f76; neither supplies a readme/changelog or source-version minimum. Literal kernel labels do not establish installed firmware. |

<a id="0522"></a>
## [0522] EZ-FLASH Junior

[Model reference](../Models/GB/2019_EZ-Flash_Junior.md) | [Installation steps](../Models/GB/2019_EZ-Flash_Junior.md#21021) | [Firmware history](../Models/GB/2019_EZ-Flash_Junior.md#21016) | [Kernel history](../Models/GB/2019_EZ-Flash_Junior.md#21017)

| Field | Reference |
| --- | --- |
| Kernel / client | 1.07e/c public language-specific binaries; separate official 1.06e/c source |
| Firmware | Public FW7; older public FW6 and private December 16 FW7 remain distinct |
| Release date evidence | Public pair observed 2026-12-30; updater member 2026-12-25, kernel member 2026-12-29; exact first publication unknown |
| Exact files | ezgb.dat; Update_FW7_20261225.gb |
| Supported hardware | Junior; all board compatibility not exhaustively established |
| Download target | [Original source](https://www.ezflash.cn/zip/juniorkernel20261230.zip) |
| Changelog / provenance | [Original source](https://www.ezflash.cn/download/) |
| Installation | Commit pending save and back up. Existing affected November 27 stock FW6 needs 16 KB-or-smaller clusters before an updater load. Maker says repeat if upgrade returns to FW4 until FW7 is displayed; ZIP has no separate source-minimum/migration readme. This does not establish every safe transition. |
| Known issues | New public pair has no independent specific 32 KiB-cluster-fix, per-board or community-mod qualification. Pinned public source still identifies 1.06 and is not a reproduced 1.07 build. Older replacement FW6 large-cluster load fault remains documented. |
| Recovery | Matched kernel/card first. FW5-to 4 is described, but universal FW6/FW7 downgrade or unbrick safety is unverified. |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | K1.04e/FW4; distinct K1.05e 0731/0918 FW5 builds; withdrawn November 24 FW6; replacement November 27 K1.06e/FW6; separate private December 16 FW7. January 2, 2027 actual-container follow-up inspected the historical FW3/K1.03 package and its version-scoped readme. No accepted source range or recovery guarantee follows. January 2, 2027 follow-up inspected an earlier original-host package whose changelogs label FW2/K1.01 and whose readme names Update_FW2.gb. This does not establish binary/runtime version equality, an installed-source minimum or a safe transition/recovery. |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | English and manufacturer-linked Chinese archives independently inspected: public FW7 updater members match; Chinese 491520-byte and English 163840-byte kernels differ. Actual visible-link receipts and hashes retained; no execution or private-build equality test. Historical FW4 and both dated FW5 ZIPs also recovered and fingerprinted separately; FW4 original readme/changelog inspected. |

<a id="0523"></a>
## [0523] EZ-FLASH Parallel

[Model reference](../Models/All_DS/2023_EZ-Flash_Parallel.md) | [Installation steps](../Models/All_DS/2023_EZ-Flash_Parallel.md#21121) | [Firmware history](../Models/All_DS/2023_EZ-Flash_Parallel.md#21116) | [Kernel history](../Models/All_DS/2023_EZ-Flash_Parallel.md#21117)

| Field | Reference |
| --- | --- |
| Kernel / client | 1.06 |
| Firmware | Not separately numbered in reviewed public releases |
| Release date evidence | 1.06: April 25-named 2024 package, listed officially by May 2 |
| Exact files | EZDS.DAT + __ezds/ |
| Supported hardware | Parallel only |
| Download target | [Original source](https://www.ezflash.cn/zip/ezpkernelen20240425.zip) |
| Changelog / provenance | [Original source](http://web.archive.org/web/20240502132810/https://www.ezflash.cn/download/) |
| Installation | Back up saves/settings; extract full matched Parallel kernel to root |
| Known issues | Older &lt;=1.05 Casper flash corruption; 1.06 flash write protection; sleep/storage limitations |
| Recovery | Spare FAT32 clean kernel if cartridge boots; no universal official unbrick verified |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | 1.02 March 3-named ZIP; 1.03 March 15; 1.04 March 22; 1.05 April 17, replay failed; 1.06 April 25. |
| Last reviewed | 2026-12-29 |
| Evidence / payload status | Live official ZIP retrieved through parent browser and statically inspected; byte-identical to actual archived May 2024 copy. No execution or cartridge test. |

<a id="0524"></a>
## [0524] EZ-FLASH 3in1

[Expansion reference](../Models/GBA_NDS/2007_EZ-Flash_3in1.md) | [Host manager setup](../Models/GBA_NDS/2007_EZ-Flash_3in1.md#21220) | [Installation scope](../Models/GBA_NDS/2007_EZ-Flash_3in1.md#21221)

| Field | Reference |
| --- | --- |
| Kernel / client | Not Applicable |
| Firmware | Not Applicable |
| Release date evidence | Official PC tool 1.0 listed 2008; original 0.58b author post December 21, 2008; GBAtemp announcement December 22; actual payload build date Unknown |
| Exact files | PC 3In1Tools.exe is distinct from DS GBA_ExpLoader.nds |
| Supported hardware | Manager must detect actual expansion revision |
| Download target | [Original source](http://web.archive.org/web/20111203164427/http://www.ezflash.cn/zip/3in1tool.zip) |
| Changelog / provenance | [Original source](https://gbatemp.net/threads/gba-exploader-v0-58b-released.124412/) |
| Installation | Host manager only; no internal cartridge firmware step |
| Known issues | Manager SRAM metadata differs; Plus 64 MB writes do not imply retail banking support; per-PCB SRAM conflict. |
| Recovery | Preserve SRAM; check host software and battery first |
| Downgrade compatibility | Not Applicable for onboard firmware. Host-manager version changes require the exact expansion revision, matching documentation and preservation of pending SRAM saves. |
| Archived versions | Rudolph 0.57 source/readme; 0.58b final original; ApacheThunder maintained fork. |
| Last reviewed | 2026-12-30 |
| Evidence / payload status | Original official PC ZIP manifest, original author README/INI and maintained README inspected; no execution. Original manufacturer 512 Mbit developer-source archive and representative specification recovered; not onboard firmware. |

<a id="0525"></a>
## [0525] EZ-FLASH V

[Model reference](../Models/GBA_NDS/2006_EZ-Flash_V.md) | [Installation steps](../Models/GBA_NDS/2006_EZ-Flash_V.md#21321) | [Firmware history](../Models/GBA_NDS/2006_EZ-Flash_V.md#21316) | [Kernel history](../Models/GBA_NDS/2006_EZ-Flash_V.md#21317)

| Field | Reference |
| --- | --- |
| Kernel / client | 2.0RC20, highest recovered official listing |
| Firmware | Original internal-loader transition documented; not a Vi updater |
| Release date evidence | Manufacturer directory capture June 2, 2026 retains these historical branches; member/capture dates are not first releases |
| Exact files | 2.0RC20 ez5sys.bin + EZ5Shell; early resources vary |
| Supported hardware | Original V and New Year Edition non-SDHC boards |
| Download target | [Original source](http://web.archive.org/web/20260602225210/https://www.ezflash.cn/download/) |
| Changelog / provenance | [Original source](http://web.archive.org/web/20110605040235/http://www.ezflash.cn/zip/2.0RC20.rar) |
| Installation | Complete matched card kernel; internal updater requires exact hardware/readme |
| Known issues | No SDHC; NYE historical card/save issues; old bootloader |
| Recovery | Matched kernel/card first; identified original V bootstrap transition only. No universal hardware unbrick verified. |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | 1.86 and 1.90OB11 shared family listings; 2.0RC20 final recovered branch. Vi 3.0/internal updaters are not applicable. A [manufacturer-hosted August 20, 2010 notice](http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&amp;extra=page%3D1) lists 2.0RC17 for V/V Plus/old-firmware Vi. The captured RC17 package has since been inspected; see its separate package-history entry. Later January 1, 2027 static inspection also recovered RC16 with literal versions and original-member fingerprints; member/capture dates remain separate from first release and no transition qualification follows. Further January 1, 2027 static inspection recovered RC18 original-host container with literal versions and original-member fingerprints; dates remain member/capture metadata and no transition/recovery qualification follows. January 2, 2027 static inspection recovered RC6 and beta10 original-host containers with literal versions and original-member fingerprints; beta10 carries older Plus/kernel 1.72 help. Dates remain member/capture metadata and no transition/recovery qualification follows. January 2, 2027 actual-container follow-up inspected the historical V/V Plus 1.86 artifact and selected ordinary settings/menu text. No accepted source range or recovery guarantee follows. |
| Last reviewed | 2027-01-01 |
| Evidence / payload status | 2.0RC20 manifest/payload and later branch listing checked; Vi-only packages are kept under the Vi history. Original 2007/2008 manufacturer loader/kernel pairs statically fingerprinted. Historical 1.90OB11 ZIP manifest, member fingerprints and ordinary English help inspected December 30; no execution. Original maker-linked 1.33 one-member loader ZIP statically fingerprinted; required separate shell payload remains unacquired. Maker-linked January 2 manual documentation archive inspected separately from kernel releases; early filesystem/resource/save-path evidence remains version-scoped. Historical-branch notice separately rechecked January 1, 2027; earlier package inspections retain their own dates. Later January 1, 2027 follow-up statically inspected the original-host RC17 RAR4 capture with CDX/Memento matching, selected CRC/hash and literal version checks. Prior notice-only observations remain historical; no runtime/hardware qualification. |

<a id="0526"></a>
## [0526] EZ-FLASH V Plus

[Model reference](../Models/GBA_NDS/2008_EZ-Flash_V_Plus.md) | [Installation steps](../Models/GBA_NDS/2008_EZ-Flash_V_Plus.md#21421) | [Firmware history](../Models/GBA_NDS/2008_EZ-Flash_V_Plus.md#21416) | [Kernel history](../Models/GBA_NDS/2008_EZ-Flash_V_Plus.md#21417)

| Field | Reference |
| --- | --- |
| Kernel / client | 2.0RC20, highest recovered official listing |
| Firmware | Do not use original V bootstrap or Vi updater |
| Release date evidence | Manufacturer directory capture June 2, 2026 retains these historical branches; member/capture dates are not first releases |
| Exact files | 2.0RC20 ez5sys.bin + EZ5Shell; early resources vary |
| Supported hardware | SDHC-capable V Plus |
| Download target | [Original source](http://web.archive.org/web/20260602225210/https://www.ezflash.cn/download/) |
| Changelog / provenance | [Original source](http://web.archive.org/web/20110605040235/http://www.ezflash.cn/zip/2.0RC20.rar) |
| Installation | Complete matched card kernel only; original-V bootstrap and Vi internal updater are not V Plus procedures |
| Known issues | Wrong original-V updater or mixed kernel files |
| Recovery | Matched kernel/card first; do not use original V bootstrap or Vi recovery tools. No universal hardware unbrick verified. |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | 1.86 and 1.90OB11 shared family listings; 2.0RC20 final recovered branch. Vi 3.0/internal updaters are not applicable. A [manufacturer-hosted August 20, 2010 notice](http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&amp;extra=page%3D1) lists 2.0RC17 for V/V Plus/old-firmware Vi. The captured RC17 package has since been inspected; see its separate package-history entry. Later January 1, 2027 static inspection also recovered RC16 with literal versions and original-member fingerprints; member/capture dates remain separate from first release and no transition qualification follows. Further January 1, 2027 static inspection recovered RC18 original-host container with literal versions and original-member fingerprints; dates remain member/capture metadata and no transition/recovery qualification follows. January 2, 2027 static inspection recovered RC6 and beta10 original-host containers with literal versions and original-member fingerprints; beta10 carries older Plus/kernel 1.72 help. Dates remain member/capture metadata and no transition/recovery qualification follows. January 2, 2027 actual-container follow-up inspected the historical V/V Plus 1.86 artifact and selected ordinary settings/menu text. No accepted source range or recovery guarantee follows. |
| Last reviewed | 2027-01-01 |
| Evidence / payload status | 2.0RC20 manifest/payload and later branch listing checked; Vi-only packages are kept under the Vi history. Historical 1.90OB11 ZIP manifest, member fingerprints and ordinary English help inspected December 30; no execution. Historical-branch notice separately rechecked January 1, 2027; earlier package inspections retain their own dates. Later January 1, 2027 follow-up statically inspected the original-host RC17 RAR4 capture with CDX/Memento matching, selected CRC/hash and literal version checks. Prior notice-only observations remain historical; no runtime/hardware qualification. |

<a id="0527"></a>
## [0527] EZ-FLASH Vi

[Model reference](../Models/GBA_NDS/2009_EZ-Flash_Vi.md) | [Installation steps](../Models/GBA_NDS/2009_EZ-Flash_Vi.md#21521) | [Firmware history](../Models/GBA_NDS/2009_EZ-Flash_Vi.md#21516) | [Kernel history](../Models/GBA_NDS/2009_EZ-Flash_Vi.md#21517)

| Field | Reference |
| --- | --- |
| Kernel / client | Installed pre-v101 firmware: ez5sys.bin/2.0RC20; post-v101 generation on H705/H805: ez5isys.bin/3.0OB8 |
| Firmware | v101 source minimum v12; v103/v104/v105/v108 baseline v101; v107 special recovery; separate 106A readme omits minimum, bundled UI asks for v101 first; enforcement/safety unassessed |
| Release date evidence | Manufacturer directory capture June 2, 2026 retains these historical branches; member/capture dates are not first releases |
| Exact files | Matched kernel name; authenticated v101 filename variants;106A exact EZ5F106A.nds;108a ez5firmwreUP_V108a.nds |
| Supported hardware | Numerical H705/H805 separate from installed pre-/post-v101 firmware; historical old/new Vi directory labels do not establish a third hardware family |
| Download target | [Original source](http://web.archive.org/web/20260602225210/https://www.ezflash.cn/download/) |
| Changelog / provenance | [Original source](http://web.archive.org/web/20120708032815/http://www.ezflash.cn/zip/V108a.rar) |
| Installation | Record H/F/kernel; obey exact readme minimum; no firmware downgrade assurance or inferred intermediate-version ladder |
| Known issues | Kernel-name mismatch; 106A filename dependency/write-loop history; 108 white screens; stale 107 text in Unbricker 2.0 |
| Recovery | Vi-only DS/DSLite readme scope; 1.01 target 107 versus2.0 target 108; later directory requires 3.0OB8 for Vi host; no universal success |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | Official 1.33/1.61/1.86 are V-family history; 1.90OB11 includes Vi; 1.86H excludes Vi; 2.0RC20 pre-v101 kernel branch; 3.0OB8 post-v101 kernel generation on H705/H805. A [manufacturer-hosted August 20, 2010 notice](http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&amp;extra=page%3D1) pairs installed firmware[101] with 3.0OB2 and assigns old-firmware Vi to 2.0RC17. Both captured packages have since been inspected; their separate histories do not establish safe updater transitions. Later January 1, 2027 static inspection also recovered RC16 and the exact encoded-space OB4 container with literal versions and original-member fingerprints; member/capture dates remain separate from first release and no transition qualification follows. Further January 1, 2027 static inspection recovered RC18 and OB7 original-host containers with literal versions and original-member fingerprints; dates remain member/capture metadata and no transition/recovery qualification follows. January 2, 2027 static inspection recovered RC6 and beta10 original-host containers with literal versions and original-member fingerprints; beta10 carries older Plus/kernel 1.72 help. Dates remain member/capture metadata and no transition/recovery qualification follows. |
| Last reviewed | 2027-01-01 |
| Evidence / payload status | Original v5/v9/v15/v101/v103/v104/v105/106A and recovery payload/readmes inspected statically with 7-Zip; no execution. Historical 1.90OB11 ZIP manifest, member fingerprints and ordinary English help inspected December 30; no execution. Historical-branch notice separately rechecked January 1, 2027; earlier package inspections retain their own dates. Later January 1, 2027 follow-up statically inspected the original-host RC17/OB2 RAR4 captures with CDX/Memento matching, selected CRC/hash and literal version checks. Prior notice-only observations remain historical; no runtime/hardware qualification. |

<a id="0528"></a>
## [0528] EZ-FLASH Redux

[Historical identification](../Models/3DS/2016_EZ-Flash_Redux.md#22305) | [Recorded software scope](../Models/3DS/2016_EZ-Flash_Redux.md#22316)

| Field | Reference |
| --- | --- |
| Kernel / client | Historical Launcher 1.0 listing |
| Firmware | Product advertises upgradability; exact low-level version inventory Unknown |
| Release date evidence | Product page published November 2, 2016; December 2016 launcher/review signals are different events |
| Exact files | Historical EZR Launcher 1.0 package label; internal files not inspected in this hardware-history review |
| Supported hardware | Redux 3DS cartridge only; not Vi or Parallel; historical host-software constraints apply |
| Download target | [Original source](https://www.ezflash.cn/download/) |
| Changelog / provenance | Actual archived manufacturer download page retains Launcher 1.0 in LEGACY; no complete official changelog recovered |
| Installation | Operational console configuration and launcher installation were not evaluated; this entry documents hardware/history only |
| Known issues | Historical host-version limitations; no basis for universal present-day support |
| Recovery | No authenticated universal recovery or downgrade procedure established in this review |
| Downgrade compatibility | Unverified; no universal downgrade is recommended. Check the exact updater documentation. |
| Archived versions | Launcher 1.0 listing preserved in actual June 2, 2026 manufacturer snapshot; payload not downloaded or executed |
| Last reviewed | 2026-12-29 |
| Evidence / payload status | Listing and archived product metadata inspected; no package, hardware or console-security bypass testing |

Each model entry above links its own installation and software history, or its explicit historical/host-manager scope. Original [I/II release notes](../Models/GBA/Kernel_Updates/2001_EZ-Flash_Advance.md) also remain at their existing path. Related: [community software directory](../Resources/Community/README.md), [setup](Setup.md), [save backups](Save.md).
