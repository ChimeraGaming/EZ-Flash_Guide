<a id="41150"></a>
# [41150] EZ-Flash III 2 Gbit NAND capacity

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2005_EZ-Flash_III.md)

**Classification:** Capacity variant. **Period:** Full English maker notice: EZ3 2Gb out, July 6, 2005 10:35:48; Chinese index displays 10:28:09 on that date. Timezones are unestablished. Separate July 29 owner receipt report and 2007 option listing remain attributed. Exact first sale/manufacture remains Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41151"></a>
## [41151] Identification

**PCB markings:** Unknown unless specifically identified below.

**PCB color:** Unknown by exact variant.

**Shell color:** Color alone does not establish the electronic revision.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Fixed NAND library,256 MiB nominal; USB writer.

**Memory components:** NAND capacity is separate from common 128 Mbit PSRAM / 256 Mbit NOR; later fitted-chip mapping remains incomplete.

**Battery type:** Identify actual cell, terminals and charging circuit.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

**Capacity label:** 2Gb / 2 Gbit

<a id="41152"></a>
## [41152] Documented differences

- 256 MiB nominal NAND library, reduced by system/save reservations.

<a id="41153"></a>
## [41153] Software and save scope

**Firmware:** Matched EZ3Manager/GBA OS/writer driver; NDS loader and manager labels are separate. Missing original 2.06 and retailer 2.21 containers remain gaps.

**Saves:** Finish pending SRAM-to-NAND backup before manager export. Preserve normal/numbered/state data, including root-level state examples. NAND size does not enlarge PSRAM.

**Storage:** 2 Gbit NAND / 256 MiB nominal; no memory card.

**Capacity:** 256 MiB nominal library, not execution RAM or maximum program size.

**Kernel:** Matched EZ3Manager/GBA OS/writer driver; NDS loader and manager labels are separate. Missing original 2.06 and retailer 2.21 containers remain gaps.

**Manufacturing status:** Historical manufacturer classification: III appears on the March 30, 2009 archived stop-production list. This is family-level evidence, not this individual revision last-manufacture day, current dealer stock or software-support end.

**Native:** A listed NAND-capacity option in the reviewed III GBA product range. The 2007 reviewer tested an 8 Gbit unit; listing this option establishes the marketed GBA role, not an independent test of this capacity/PCB.

**Consoles:** The listed III capacity option belongs to the historical GBA product range. DS functions have additional loader/host conditions; the 8 Gbit review does not validate every console/PCB combination for this capacity.

**Cartridge slot:** Listed option of the III GBA-cartridge range, transferred through a separate USB writer. The reviewed physical-size sample is 8 Gbit; numeric dimensions and every housing fit for this capacity are not established.

**Update file:** Observed family-package layouts differ: the captured 2.05 bundle has sysbin/loader.bin; the package labelled 2.22 has sysbin/loader_GBA.bin and sysbin/loader_NDS.bin. These are manager-side members, not SD-root files or a verified upgrade pair for this exact capacity/PCB.

**Repair:** In a supported matching-manager workflow, the old manual’s Read command exports selected EZ-Disk files; Format EZ-DISK erases everything including Saver. Complete pending backup and preserve exports before maintenance. This documents software precautions, not a qualified cell/board repair or universal manager pairing.

**Filesystem:** An identified 2 Gbit owner reports using EZ-Manager 2.22 and 2.08 to format the cartridge library, with formatting failing on that unit. This is manager-controlled storage context; it does not identify FAT16/FAT32 or authorize formatting it as a removable SD card.

**Issues:** Tac 21 identifies a 2 Gbit III in the October 2015 thread and reports detection, save/clock and EZ-Manager 2.22/2.08 formatting failures. This is one previously repaired owner unit; no universal defect, safe battery procedure or recommendation to format/change versions follows.

**NOR:** Retailer-advertised EZ3-2G configuration: a 256 Mbit (32 MiB) "standard flash" region, plus separately advertised 32 Mbit (4 MiB) loader flash. The page does not identify NOR technology, a fitted part or the exact usable layout; the physical NOR specification remains unverified.

**Save location:** For its EZ3-2G listing, the retailer describes SMS save copies held within on-cart EZ-Disk, selectable before game launch and deletable on GBA. No ordinary-save folder name, numbered-slot/state path or pending-save export order is given. This is advertised workflow context, not a verified same-unit backup.

**Save format:** Owner-reported .sav save/restore on an EZ3 2Gb from Jandaman (akbar_k, displayed August 8, 2007). Exact manager/loader, folder, byte size, encoding and numbered/instant-save formats remain Unknown.

**Entry type:** Capacity variant

**Accessory fit:** Parent product: EZ-Flash III

**Save backup requirements:** Finish pending SRAM-to-NAND backup before manager export. Preserve normal/numbered/state data, including root-level state examples. NAND size does not enlarge PSRAM.

**Documentation:** Source-linked capacity variant entry; unresolved attributes remain explicit.

<a id="41154"></a>
## [41154] Photographic references


[Parent gallery](../Galleries/ez-flash-iii.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41155"></a>
## [41155] Limits and remaining questions

Capacity labels are not four proven electrical generations. Current images do not identify a 2-/4-Gbit physical specimen; box option artwork is not installed capacity.

<a id="41156"></a>
## [41156] Sources

- [Opium, March 13, 2005, reviewed 1 Gbit III architecture and GBA operation.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [PharaohsVizier, December 25, 2007, reviewed 8 Gbit kit; packaging lists 1/2/4/8 Gbit options.](https://dsdatabase.org/ezflashiii.html)
- [Community revision notes including EZ395 2005.12; not a factory revision register.](https://wiki.gbatemp.net/wiki/EZ-Flash_III)
- [Active Products which stop production selection explicitly names I/II, III and original IV/Lite/Compact/Deluxe; original IV is described as miniSD. Excludes later native-microSD IV and Reform. Earlier 2008 capture/footer anomaly is retained separately in Legacy log 16355.](http://web.archive.org/web/20090330120700id_/http://www.ezflash.cn:80/products2.htm)
- [PharaohsVizier, displayed December 25, 2007: 8 Gbit unit Design/Use sections and final 1G/2G/4G/8G product options. Actual 8G review is distinct from intended roles of untested listed capacities.](https://dsdatabase.org/ezflashiii.html)
- [Acquired package manifest, sysbin/loader.bin. Static package layout only; not exact-capacity or source-OS upgrade authorization.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [Acquired package labelled 2.22, manifest sysbin/loader_GBA.bin and sysbin/loader_NDS.bin. No equivalent usage manual member; container label/loader names do not establish a universal hardware pairing.](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar)
- [EZ-FLASH 3 Usage.mht, Software Usage 2b/2c and Console Usage 3a. FAT16/8.3 example explicitly names 1 Gbit NAND. Read exports selected EZ-Disk files; Format erases all data including Saver. Identical manual hash is observed through several 2.10-era packages, not in 2.22.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [Tac 21 October 4/6, 2015 posts 1/7. The author explicitly identifies2Gbit, reports detection/save trouble and failure of EZ-Manager2.22/2.08 formatting. Original seven-post body actually read; no failed unit procedure or universal version rule inferred.](http://web.archive.org/web/20180831093533id_/https://gbatemp.net/threads/ez-flash-iii-yeah-i-know-its-old-but-i-need-help-reviving-it-again.398847/)
- [Message 49356/genetik, displayed July 29, 2005; attributed receipt report in a later read-only Wayback-salvaged forum mirror, not authenticated first sale.](https://gbadev.net/forum-archive/thread/13/3303.html)
- [Kick Trading, explicit EZ-Flash III (2G) Flash Set [EZ3-2G], captured October 23, 2005. Product Information advertises 256 Mbit standard flash; the loader feature separately advertises 32 Mbit flash. Feature Details / SMS describes save copies within EZ-Disk, with no folder or extension. Retailer advertisement, not fitted NOR identification or completed backup. Its displayed July 18 catalog-addition date is not a verified first sale.](http://web.archive.org/web/20051023080909id_/http://www.kicktrading.ca:80/product_info.php?cPath=24&products_id=38)
- [Original Chinese maker index, same table row links EZ3 2Gb 上市 to shownewsc.asp?id=72 and displays 2005-7-6 10:28:09. Retained gb18030 bytes independently re-read; index title/date, not full notice or first retail sale.](http://web.archive.org/web/20050901002800id_/http://www.ezflash.cn:80/newsc.asp)
- [Full English EZ3 2Gb out notice: main title/date 2005-7-6 10:35:48 and body advertising EZ-DISK 2Gbits(256Mbytes). Compression claim is not fitted capacity; inconsistent EZ2 dealer line is preserved. Actual August 10, 2005 capture, received body matches CDX.](http://web.archive.org/web/20050810081817id_/http://www.ezflash.cn:80/shownewse.asp?id=73)
- [akbar_k posts 1/729958 and 4/730690, displayed August 7–8, 2007, identify EZ3 2Gb from Jandaman and report .sav save/restore. Post 5/730723 asks the installed manager version without a retained answer. All five original bodies read in the September 17, 2014 capture. Owner report only; raw encoding/length/location, state format, PC-export destination and exact client/loader remain unestablished.](https://web.archive.org/web/20140917145934id_/http://gbatemp.net/threads/where-does-ez3-store-game-saves.57214/)

