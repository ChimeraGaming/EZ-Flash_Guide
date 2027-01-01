<a id="41140"></a>
# [41140] EZ-Flash III 1 Gbit NAND capacity

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2005_EZ-Flash_III.md)

**Classification:** Capacity variant. **Period:** 1 Gbit offer reported December 2004; later 1/2/4/8 options documented. Individual launch days Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41141"></a>
## [41141] Identification

**PCB markings:** Unknown unless specifically identified below.

**PCB color:** Unknown by exact variant.

**Shell color:** Color alone does not establish the electronic revision.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Fixed NAND library,128 MiB nominal; USB writer.

**Memory components:** NAND capacity is separate from common 128 Mbit PSRAM / 256 Mbit NOR; later fitted-chip mapping remains incomplete.

**Battery type:** Identify actual cell, terminals and charging circuit.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

**Capacity label:** 1Gb / 1 Gbit

<a id="41142"></a>
## [41142] Documented differences

- 128 MiB nominal NAND library, reduced by system/save reservations.

<a id="41143"></a>
## [41143] Software and save scope

**Firmware:** Matched EZ3Manager/GBA OS/writer driver; NDS loader and manager labels are separate. Missing original 2.06 and retailer 2.21 containers remain gaps.

**Saves:** Finish pending SRAM-to-NAND backup before manager export. Preserve normal/numbered/state data, including root-level state examples. NAND size does not enlarge PSRAM.

**Storage:** 1 Gbit NAND / 128 MiB nominal; no memory card.

**Capacity:** 128 MiB nominal library, not execution RAM or maximum program size.

**Kernel:** Matched EZ3Manager/GBA OS/writer driver; NDS loader and manager labels are separate. Missing original 2.06 and retailer 2.21 containers remain gaps.

**Native:** GBA operation documented by the reviewed 1 Gbit unit; historical DS use has separate loader/boot conditions.

**PSRAM:** 128 Mbit / 16 MiB on the reviewed 1 Gbit unit; execution memory is separate from its NAND library.

**NOR:** 256 Mbit / 32 MiB on the reviewed 1 Gbit unit; distinct from 1 Gbit NAND and 32 Mbit loader storage.

**Cartridge slot:** GBA cartridge/console connection on the specifically reviewed 1 Gbit unit; its USB writer is a separate PC accessory. DS use has additional historical conditions.

**Save location:** The reviewed 1 Gbit unit keeps ordinary game saves in Saver on its NAND EZ-Disk; the reviewer describes individual PC backup through EZ-Manager. This is not proof that every state file is under Saver or that pending SRAM backup can be skipped.

**Manufacturing status:** Historical manufacturer classification: III appears on the March 30, 2009 archived stop-production list. This is family-level evidence, not this individual revision last-manufacture day, current dealer stock or software-support end.

**Consoles:** The reviewed 1 Gbit cartridge is described as fitting GBA, GBA SP and the original DS. Physical fit does not establish an unconditional native-DS software branch or qualify later console revisions.

**Issues:** The 2.0-era review reports occasional artifact entries and a stalled write-progress bar in EZ-Manager. This is a dated sample report, not a universal current failure or permission to interrupt an active write.

**Repair:** The reviewed unit stores saved files in NAND; the review says formatting or manual deletion removes them. Preserve unchanged readable exports before management operations. This is data-maintenance context, not a verified cell or board-parts repair map.

**Reset:** The reviewed 1 Gbit unit with 2.0-era EZ-Manager has game-dependent soft reset. The reviewer says soft reset and Instant Save cannot both be selected for the same ROM.

**States:** The reviewed 1 Gbit unit supports game-dependent Instant Save in the described 2.0-era software. It is mutually exclusive with soft reset for the same ROM; this is not every-game or later-version validation.

**Cheats:** The reviewer lists cheat support among 2.0-era EZ-Manager GBA options for the reviewed 1 Gbit unit. This does not establish every code, game, later manager or DS cheat compatibility.

**Filesystem:** The old usage manual explicitly describes the 1 Gbit EZ-Disk example as FAT16 with 8.3 filenames. This is the documented manager/loader era; a later capacity, OS or reformatted library is not qualified by that sentence.

**Save format:** The old 1 Gbit EZPDA example uses .sav for the automatic ordinary save and optional .s01–.s99 ordinary slots. These are distinct from Instant Save states; exact per-game lengths and later-loader wrapper compatibility remain unestablished.

**Update file:** Observed family-package layouts differ: the captured 2.05 bundle has sysbin/loader.bin; the package labelled 2.22 has sysbin/loader_GBA.bin and sysbin/loader_NDS.bin. These are manager-side members, not SD-root files or a verified upgrade pair for this exact capacity/PCB.

**SRAM:** The manufacturer’s November 2005 FAQ names EZ3 among cartridges with 2 Mbit / 256 KiB SRAM. This is historical III specification context for the documented 1 Gbit era, not a measured chip or a blanket statement about every later capacity/PCB.

**Save memory:** Historical manufacturer documentation specifies 2 Mbit / 256 KiB active save SRAM for EZ3. The 1 Gbit library’s reserved NAND save space is a separate quantity; it does not enlarge active SRAM or establish the length of each game export.

**Battery:** Two owner-photographed 1Gb-labelled samples show tabbed cells; one close-up visibly reads Panasonic / 3V / JAPAN / +. Full cell code, chemistry, terminals and charge circuit remain unqualified; owner charging and boot-failure anecdotes are not a measured circuit test or completed repair.

**Entry type:** Capacity variant

**Accessory fit:** Parent product: EZ-Flash III

**Save backup requirements:** Finish pending SRAM-to-NAND backup before manager export. Preserve normal/numbered/state data, including root-level state examples. NAND size does not enlarge PSRAM.

**Documentation:** Source-linked capacity variant entry; unresolved attributes remain explicit.

<a id="41144"></a>
## [41144] Photographic references

- [Cartridge and packaging (REF-007)](https://gbasp.ru/img/ezflashhistory1/image18.webp): The label is 1 Gbit, not 1 GB. No board chips are exposed in this view.
- [Two opened 1Gb-labelled III examples, battery sides (LEG-IMG-III-OWNER-20260320-A)](https://gbatemp.net/attachments/1774035318156-png.563398/): The second image is not an opposite PCB side. Owner-reported 2005 origin and rechargeable-cell behavior are not verified manufacture/purchase dates or measured circuit tests. Full cell type/chemistry, memory identifiers/density and a successful repair are unestablished; suggested repairs are not completed outcomes.
- [Close-up of one 1Gb-context battery-side PCB (LEG-IMG-III-OWNER-20260320-B)](https://gbatemp.net/attachments/1774035332497-png.563399/): The second image is not an opposite PCB side. Owner-reported 2005 origin and rechargeable-cell behavior are not verified manufacture/purchase dates or measured circuit tests. Full cell type/chemistry, memory identifiers/density and a successful repair are unestablished; suggested repairs are not completed outcomes.

[Parent gallery](../Galleries/ez-flash-iii.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41145"></a>
## [41145] Limits and remaining questions

Capacity labels are not four proven electrical generations. Current images do not identify a 2-/4-Gbit physical specimen; box option artwork is not installed capacity.

<a id="41146"></a>
## [41146] Sources

- [Opium, March 13, 2005, reviewed 1 Gbit III architecture and GBA operation.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [PharaohsVizier, December 25, 2007, reviewed 8 Gbit kit; packaging lists 1/2/4/8 Gbit options.](https://dsdatabase.org/ezflashiii.html)
- [Community revision notes including EZ395 2005.12; not a factory revision register.](https://wiki.gbatemp.net/wiki/EZ-Flash_III)
- [Reviewed 1 Gbit unit, Opium, March 13, 2005; EZ-Loader paragraph beginning All your save files names Saver on NAND EZ-Disk and individual PC backup. Not every state file, a raw-save wrapper or a guarantee that pending backup can be skipped.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [Active Products which stop production selection explicitly names I/II, III and original IV/Lite/Compact/Deluxe; original IV is described as miniSD. Excludes later native-microSD IV and Reform. Earlier 2008 capture/footer anomaly is retained separately in Legacy log 16355.](http://web.archive.org/web/20090330120700id_/http://www.ezflash.cn:80/products2.htm)
- [Opium March 13, 2005 review, The Cartridge paragraph explicitly names GBA/SP/DS fit. No DS Lite/DSi/3DS extrapolation.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [Software discussion after mutually exclusive soft-reset/Instant Save options: artifact entries and occasional stuck progress bar.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [EZ-Loader/Saver paragraph: saves persist on EZ-Disk until format/manual deletion. Do not adopt its infinite-save rhetoric or skip pending SRAM backup.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [Original capacity-identified review, software/GBA feature paragraphs; source/game/client limits retained. DS/GB independent reread in current batch; no generic-manual inheritance.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [EZ-FLASH 3 Usage.mht, Software Usage 2b/2c and Console Usage 3a. FAT16/8.3 example explicitly names 1 Gbit NAND. Read exports selected EZ-Disk files; Format erases all data including Saver. Identical manual hash is observed through several 2.10-era packages, not in 2.22.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [Acquired package manifest, sysbin/loader.bin. Static package layout only; not exact-capacity or source-OS upgrade authorization.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [Acquired package labelled 2.22, manifest sysbin/loader_GBA.bin and sysbin/loader_NDS.bin. No equivalent usage manual member; container label/loader names do not establish a universal hardware pairing.](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar)
- [Only the benign memory clause naming EZ1 128/256, EZ2 128/256 and EZ3 among 2 Mb SRAM carts. Manufacturer historical specification; unrelated console-start instructions are not used.](http://web.archive.org/web/20060222131426id_/http://www.ezflash.cn:80/en/article.asp?id=15)
- [perkydwarff, March 20, 2026, posts 1/2 and actual PNG attachments 563398/563399; two 1Gb labels, battery-side views. No opposite side or completed repair.](https://gbatemp.net/threads/ez-flash-iii-3-help.680511/)

