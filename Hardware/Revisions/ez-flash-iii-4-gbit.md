<a id="41160"></a>
# [41160] EZ-Flash III 4 Gbit NAND capacity

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2005_EZ-Flash_III.md)

**Classification:** Capacity variant. **Period:** 1 Gbit offer reported December 2004; later 1/2/4/8 options documented. Individual launch days Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41161"></a>
## [41161] Identification

**PCB markings:** Unknown unless specifically identified below.

**PCB color:** Unknown by exact variant.

**Shell color:** Color alone does not establish the electronic revision.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Fixed NAND library,512 MiB nominal; USB writer.

**Memory components:** NAND capacity is separate from common 128 Mbit PSRAM / 256 Mbit NOR; later fitted-chip mapping remains incomplete.

**Battery type:** Identify actual cell, terminals and charging circuit.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

**Capacity label:** 4Gb / 4 Gbit

<a id="41162"></a>
## [41162] Documented differences

- 512 MiB nominal NAND library, reduced by system/save reservations.

<a id="41163"></a>
## [41163] Software and save scope

**Firmware:** Matched EZ3Manager/GBA OS/writer driver; NDS loader and manager labels are separate. Missing original 2.06 and retailer 2.21 containers remain gaps.

**Saves:** Finish pending SRAM-to-NAND backup before manager export. Preserve normal/numbered/state data, including root-level state examples. NAND size does not enlarge PSRAM.

**Storage:** 4 Gbit NAND / 512 MiB nominal; no memory card.

**Capacity:** 512 MiB nominal library, not execution RAM or maximum program size.

**Kernel:** Matched EZ3Manager/GBA OS/writer driver; NDS loader and manager labels are separate. Missing original 2.06 and retailer 2.21 containers remain gaps.

**Manufacturing status:** Historical manufacturer classification: III appears on the March 30, 2009 archived stop-production list. This is family-level evidence, not this individual revision last-manufacture day, current dealer stock or software-support end.

**Native:** A listed NAND-capacity option in the reviewed III GBA product range. The 2007 reviewer tested an 8 Gbit unit; listing this option establishes the marketed GBA role, not an independent test of this capacity/PCB.

**Consoles:** The listed III capacity option belongs to the historical GBA product range. DS functions have additional loader/host conditions; the 8 Gbit review does not validate every console/PCB combination for this capacity.

**Cartridge slot:** Listed option of the III GBA-cartridge range, transferred through a separate USB writer. The reviewed physical-size sample is 8 Gbit; numeric dimensions and every housing fit for this capacity are not established.

**Save location:** In Marco75’s reported 4 Gbit EZ395 setup, ordinary saves reach saver on EZ-Disk after the next loader boot. This is an owner example; complete pending backup and preserve the whole EZ-Disk, since it does not locate every state file.

**Save format:** The owner thread identifies .inv as Instant Save state files, separate from ordinary saves. It does not establish the ordinary save wrapper, every file extension or per-game length for all 4 Gbit/EZ395 setups.

**Issues:** Marco75’s reported 4 Gbit EZ395/retailer 2.21 setup had Instant Save failures and a crashing Backup Saver Folder command. These are dated sample reports, not a reason to format, change drivers or assume every board/version is affected.

**Update file:** Observed family-package layouts differ: the captured 2.05 bundle has sysbin/loader.bin; the package labelled 2.22 has sysbin/loader_GBA.bin and sysbin/loader_NDS.bin. These are manager-side members, not SD-root files or a verified upgrade pair for this exact capacity/PCB.

**Repair:** In a supported matching-manager workflow, the old manual’s Read command exports selected EZ-Disk files; Format EZ-DISK erases everything including Saver. Complete pending backup and preserve exports before maintenance. This documents software precautions, not a qualified cell/board repair or universal manager pairing.

**PSRAM:** The attributed 4 Gbit EZ395 owner setup describes 128 Mbit / 16 MiB Hidden PSRAM; the reply confirms that volatile-memory role. This is a reported sample specification, not a readable chip marking or a guarantee for every 4 Gbit/EZ395 board.

**NOR:** The attributed 4 Gbit EZ395 setup describes a 256 Mbit / 32 MiB Fast area; the confirming reply identifies it as NOR. Keep it separate from 4 Gbit NAND and 32 Mbit loader flash. No fitted suffix or universal board mapping is established.

**Save memory:** In the reported 4 Gbit EZ395 setup, the reply says ordinary pending saves reside in battery-backed RAM until the loader next runs. That identifies a save-retention role, not its exact fitted technology/density or the size of state files.

**Filesystem:** The identified 4 Gbit EZ395 owner describes EZ-Manager formatting of the cartridge EZ-Disk during software-version changes. This is a manager-controlled NAND library, not a removable SD workflow; the thread does not identify a FAT variant or authorize a PC-format substitution.

**Entry type:** Capacity variant

**Accessory fit:** Parent product: EZ-Flash III

**Save backup requirements:** Finish pending SRAM-to-NAND backup before manager export. Preserve normal/numbered/state data, including root-level state examples. NAND size does not enlarge PSRAM.

**Documentation:** Source-linked capacity variant entry; unresolved attributes remain explicit.

<a id="41164"></a>
## [41164] Photographic references


[Parent gallery](../Galleries/ez-flash-iii.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41165"></a>
## [41165] Limits and remaining questions

Capacity labels are not four proven electrical generations. Current images do not identify a 2-/4-Gbit physical specimen; box option artwork is not installed capacity.

<a id="41166"></a>
## [41166] Sources

- [Opium, March 13, 2005, reviewed 1 Gbit III architecture and GBA operation.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [PharaohsVizier, December 25, 2007, reviewed 8 Gbit kit; packaging lists 1/2/4/8 Gbit options.](https://dsdatabase.org/ezflashiii.html)
- [Community revision notes including EZ395 2005.12; not a factory revision register.](https://wiki.gbatemp.net/wiki/EZ-Flash_III)
- [Active Products which stop production selection explicitly names I/II, III and original IV/Lite/Compact/Deluxe; original IV is described as miniSD. Excludes later native-microSD IV and Reform. Earlier 2008 capture/footer anomaly is retained separately in Legacy log 16355.](http://web.archive.org/web/20090330120700id_/http://www.ezflash.cn:80/products2.htm)
- [PharaohsVizier, displayed December 25, 2007: 8 Gbit unit Design/Use sections and final 1G/2G/4G/8G product options. Actual 8G review is distinct from intended roles of untested listed capacities.](https://dsdatabase.org/ezflashiii.html)
- [Marco75, March 4–11, 2008, posts 1/3/5: 4 Gb label, attributed EZ395 code, GBA SP AGS-001, pending saves in saver, Instant Save and manager failures. Owner report, not a universal PCB/loader matrix.](http://web.archive.org/web/20140917172605/http://gbatemp.net/threads/ez-flash-3-my-first-24-hours.77208/)
- [Acquired package manifest, sysbin/loader.bin. Static package layout only; not exact-capacity or source-OS upgrade authorization.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [Acquired package labelled 2.22, manifest sysbin/loader_GBA.bin and sysbin/loader_NDS.bin. No equivalent usage manual member; container label/loader names do not establish a universal hardware pairing.](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar)
- [EZ-FLASH 3 Usage.mht, Software Usage 2b/2c and Console Usage 3a. FAT16/8.3 example explicitly names 1 Gbit NAND. Read exports selected EZ-Disk files; Format erases all data including Saver. Identical manual hash is observed through several 2.10-era packages, not in 2.22.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [Marco75 March 4, 2008 post 1 identifies4Gb/EZ395/GBA SP; question5 lists128Mb Hidden PSRAM and256Mb Fast, responder post 2 confirms and names NOR. Post 3/5 describes client formatting/version trouble. Attributed sample, not new PCB pixels.](http://web.archive.org/web/20140917172605/http://gbatemp.net/threads/ez-flash-3-my-first-24-hours.77208/)

