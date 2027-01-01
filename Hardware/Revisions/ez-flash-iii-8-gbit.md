<a id="41170"></a>
# [41170] EZ-Flash III 8 Gbit NAND capacity

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2005_EZ-Flash_III.md)

**Classification:** Capacity variant. **Period:** 1 Gbit offer reported December 2004; later 1/2/4/8 options documented. Individual launch days Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41171"></a>
## [41171] Identification

**PCB markings:** Unknown unless specifically identified below.

**PCB color:** Unknown by exact variant.

**Shell color:** Color alone does not establish the electronic revision.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Fixed NAND library,1024 MiB nominal; USB writer.

**Memory components:** NAND capacity is separate from common 128 Mbit PSRAM / 256 Mbit NOR; later fitted-chip mapping remains incomplete.

**Battery type:** Identify actual cell, terminals and charging circuit.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

**Capacity label:** 8Gb / 8 Gbit

<a id="41172"></a>
## [41172] Documented differences

- 1024 MiB nominal NAND library, reduced by system/save reservations.

<a id="41173"></a>
## [41173] Software and save scope

**Firmware:** Matched EZ3Manager/GBA OS/writer driver; NDS loader and manager labels are separate. Missing original 2.06 and retailer 2.21 containers remain gaps.

**Saves:** Finish pending SRAM-to-NAND backup before manager export. Preserve normal/numbered/state data, including root-level state examples. NAND size does not enlarge PSRAM.

**Storage:** 8 Gbit NAND / 1024 MiB nominal; no memory card.

**Capacity:** 1024 MiB nominal library, not execution RAM or maximum program size.

**Kernel:** Matched EZ3Manager/GBA OS/writer driver; NDS loader and manager labels are separate. Missing original 2.06 and retailer 2.21 containers remain gaps.

**Native:** GBA operation documented by the reviewed 8 Gbit unit; additional DS functions are conditional, not a complete compatibility matrix.

**NOR:** The reviewed 8 Gbit unit is repeatedly described as having 256 Mbit / 32 MiB NOR. A later 256Mbytes caption is inconsistent; do not treat it as 256 MiB or qualify every 8 Gbit PCB.

**Cartridge slot:** GBA cartridge/console connection on the specifically reviewed 8 Gbit unit; its USB writer is a separate PC accessory. DS use has additional historical conditions.

**Manufacturing status:** Historical manufacturer classification: III appears on the March 30, 2009 archived stop-production list. This is family-level evidence, not this individual revision last-manufacture day, current dealer stock or software-support end.

**Issues:** The reviewed 8 Gbit owner reports EZ-Manager freezes and warns that bonus GBA features may hinder compatibility, particularly with newer games. This is a dated 2007 report, not a recommendation to delete files or a universal recovery procedure.

**Reset:** The 2007 reviewed 8 Gbit source describes GBA soft reset separately from the more limited bonus GBA features. Treat this as historical review context, not an all-game, exact-hotkey or later-loader guarantee.

**States:** The reviewed 8 Gbit source describes Instant Save as a bonus feature that may hinder GBA compatibility and says bonus features generally favor older games. No universal state format, save path or every-game support is established.

**Cheats:** The reviewed 8 Gbit source describes GBA manager-patched cheats among its bonus functions, with older-game limitations. It separately says not to expect NDS cheat features; no all-code or later-version guarantee follows.

**Consoles:** The original review describes GBA operation and a separate conditional NDS mode on its 8 Gbit unit. This does not establish DSi/3DS compatibility or an all-console/revision matrix.

**Update file:** Observed family-package layouts differ: the captured 2.05 bundle has sysbin/loader.bin; the package labelled 2.22 has sysbin/loader_GBA.bin and sysbin/loader_NDS.bin. These are manager-side members, not SD-root files or a verified upgrade pair for this exact capacity/PCB.

**Repair:** In a supported matching-manager workflow, the old manual’s Read command exports selected EZ-Disk files; Format EZ-DISK erases everything including Saver. Complete pending backup and preserve exports before maintenance. This documents software precautions, not a qualified cell/board repair or universal manager pairing.

**Filesystem:** The capacity-identified 8 Gbit review reports an eight-letter filename restriction in its EZ-Manager workflow. This is a documented file-naming constraint, not proof of FAT16/FAT32 or a reason to reformat the cartridge with a PC SD-card tool.

**Save location:** In the reviewed 8 Gbit context, EZManager 2.22 (driver 1.54) shows a capital-S Saver folder at NAND root and separate .inv files alongside ROM entries. This is an observed client listing, not proof of every loader, Saver contents or physical memory capacity.

**Save format:** The same 1024MB EZ-DISK listing displays .inv filenames with literal 512 KBytes sizes. These are visible filename/size examples, not independently parsed ordinary-save or state encoding; Saver contents, wrappers and slot formats remain unresolved.

**Entry type:** Capacity variant

**Accessory fit:** Parent product: EZ-Flash III

**Save backup requirements:** Finish pending SRAM-to-NAND backup before manager export. Preserve normal/numbered/state data, including root-level state examples. NAND size does not enlarge PSRAM.

**Documentation:** Source-linked capacity variant entry; unresolved attributes remain explicit.

<a id="41174"></a>
## [41174] Photographic references

- [Writer with the reviewed III cartridge (LEG-IMG-DSDB-1242)](http://web.archive.org/web/20160613093045id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/IMG_1242FIXED.jpg): The review calls its writer EZ Writer II, but the photograph does not expose a readable underside hardware identifier. Do not identify Writer2 versus Writer3 from the amber shell alone.
- [EZManager NAND listing and open System Setting menu (LEG-IMG-III-8G-MENU-01)](https://web.archive.org/web/20160613094022id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/untitled12.jpg): Static review context does not establish every loader or board, raw-save encoding, physical fitted density, a qualified firmware transition or completed transfer. Desktop captures also include unrelated local filenames; only the relevant client labels/listing are used as evidence.
- [EZManager NAND listing during a transfer (LEG-IMG-III-8G-MENU-02)](https://web.archive.org/web/20160613093558id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/untitled1-1.jpg): Static review context does not establish every loader or board, raw-save encoding, physical fitted density, a qualified firmware transition or completed transfer. Desktop captures also include unrelated local filenames; only the relevant client labels/listing are used as evidence.
- [Photographed NDSLoader V1.72 screen (LEG-IMG-III-8G-MENU-03)](https://web.archive.org/web/20160613093017id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/IMG_1264FIXED.jpg): Static review context does not establish every loader or board, raw-save encoding, physical fitted density, a qualified firmware transition or completed transfer. Desktop captures also include unrelated local filenames; only the relevant client labels/listing are used as evidence.
- [Photographed GBA-mode file list (LEG-IMG-III-8G-MENU-04)](https://web.archive.org/web/20160613031830id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/IMG_1252FIXED.jpg): Static review context does not establish every loader or board, raw-save encoding, physical fitted density, a qualified firmware transition or completed transfer. Desktop captures also include unrelated local filenames; only the relevant client labels/listing are used as evidence.

[Parent gallery](../Galleries/ez-flash-iii.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41175"></a>
## [41175] Limits and remaining questions

Capacity labels are not four proven electrical generations. Current images do not identify a 2-/4-Gbit physical specimen; box option artwork is not installed capacity.

<a id="41176"></a>
## [41176] Sources

- [Opium, March 13, 2005, reviewed 1 Gbit III architecture and GBA operation.](https://gbatemp.net/threads/ez-flash-iii-1gbit-review.24569/)
- [PharaohsVizier, December 25, 2007, reviewed 8 Gbit kit; packaging lists 1/2/4/8 Gbit options.](https://dsdatabase.org/ezflashiii.html)
- [Community revision notes including EZ395 2005.12; not a factory revision register.](https://wiki.gbatemp.net/wiki/EZ-Flash_III)
- [Reviewed 8G unit; My GBA/256Mbit NOR description and Functionality paragraph. Repeated 256Mbit wording, distinct from the later inconsistent 256Mbytes caption. No explicit PSRAM figure was found in this review.](https://dsdatabase.org/ezflashiii.html)
- [Active Products which stop production selection explicitly names I/II, III and original IV/Lite/Compact/Deluxe; original IV is described as miniSD. Excludes later native-microSD IV and Reform. Earlier 2008 capture/footer anomaly is retained separately in Legacy log 16355.](http://web.archive.org/web/20090330120700id_/http://www.ezflash.cn:80/products2.htm)
- [Original capacity-identified review, software/GBA feature paragraphs; source/game/client limits retained. DS/GB independent reread in current batch; no generic-manual inheritance.](https://dsdatabase.org/ezflashiii.html)
- [PharaohsVizier, displayed December 25, 2007: 8 Gbit unit Design/Use sections and final 1G/2G/4G/8G product options. Actual 8G review is distinct from intended roles of untested listed capacities.](https://dsdatabase.org/ezflashiii.html)
- [Acquired package manifest, sysbin/loader.bin. Static package layout only; not exact-capacity or source-OS upgrade authorization.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [Acquired package labelled 2.22, manifest sysbin/loader_GBA.bin and sysbin/loader_NDS.bin. No equivalent usage manual member; container label/loader names do not establish a universal hardware pairing.](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar)
- [EZ-FLASH 3 Usage.mht, Software Usage 2b/2c and Console Usage 3a. FAT16/8.3 example explicitly names 1 Gbit NAND. Read exports selected EZ-Disk files; Format erases all data including Saver. Identical manual hash is observed through several 2.10-era packages, not in 2.22.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [PharaohsVizier December 25, 2007 capacity-identified8G review, Software paragraph: eight-letter filename restriction. No FAT16/FAT32 label or complete save-file layout is supplied.](https://dsdatabase.org/ezflashiii.html)
- [Actual original 1024MB EZ-DISK screenshot: EZManager 2.22/driver 1.54, Saver folder and root .inv/512 KBytes examples. Static listing only.](https://web.archive.org/web/20160613094022id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/untitled12.jpg)
- [Actual original 1024MB EZ-DISK screenshot: EZManager 2.22/driver 1.54, Saver folder and root .inv/512 KBytes examples. Static listing only.](https://web.archive.org/web/20160613093558id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/untitled1-1.jpg)

