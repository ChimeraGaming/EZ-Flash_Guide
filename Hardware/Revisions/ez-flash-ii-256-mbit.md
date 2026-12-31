<a id="41110"></a>
# [41110] EZ-Flash II 256 Mbit capacity

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2003_EZ-Flash_II.md)

**Classification:** Capacity variant. **Period:** Maker catalog by February 2005; capacity-specific first sale Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41111"></a>
## [41111] Identification

**PCB markings:** Unknown unless specifically identified below.

**PCB color:** Unknown by exact variant.

**Shell color:** Color alone does not establish the electronic revision.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Fixed 32 MiB nominal NOR; USB writer.

**Memory components:** 2 Mbit / 256 KiB historical total saver specification; full fitted inventory Unknown.

**Battery type:** Identify actual cell, terminals and charging circuit.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

**Capacity label:** 256 Mbit

<a id="41112"></a>
## [41112] Documented differences

- 32 MiB nominal ROM before loader/SMS.
- 2 Mbit / 256 KiB total saver specification.

<a id="41113"></a>
## [41113] Software and save scope

**Firmware:** Matching II/EZClient and board/writer driver; physical writer compatibility does not establish modern host support. No SD kernel.

**Saves:** Battery-backed saver and hardware RTC. Cartridge total SRAM is not each game export size; optional SMS uses separate NOR allocation.

**Capacity:** 256 Mbit / 32 MiB nominal NOR.

**Save memory:** 2 Mbit total save SRAM / 256 KiB; per-game export size varies.

**Kernel:** Matching II/EZClient and board/writer driver; physical writer compatibility does not establish modern host support. No SD kernel.

**NOR:** 256 Mbit / 32 MiB nominal NOR. This is the capacity entry's documented fixed NOR, not a universal fitted-chip inventory.

**Native:** GBA software on the capacity-listed cartridge; no later DS-mode or unrelated-board qualification is inferred.

**Cartridge slot:** Standard GBA cartridge form/connector in the cited capacity documentation; PC programming uses a matching external USB writer.

**RTC:** The manufacturer product entry lists this capacity under EZ-FLASH 2 and explicitly describes a real-time clock. This is documented family/capacity support, not an accuracy test or complete PCB/cell qualification.

**Filesystem:** Fixed NOR managed by the matched PC client. The documented menu/save-allocation workflow does not mount a removable SD volume; this is workflow context, not an inference about unobserved physical components.

**Manufacturing status:** Historical manufacturer classification: I/II appears on the March 30, 2009 archived stop-production list. This is family-level evidence, not this individual revision last-manufacture day, current dealer stock or software-support end.

**Save format:** For a supported matching stock EZClient workflow, the captured 3.25 interface labels ordinary save files as .sav, and the maker FAQ describes choosing a game-matched SAV. These sources do not define every raw byte layout, allocation length, editor wrapper or Instant Save state.

**Save location:** In the documented matched-client workflow, the selected game uses its allocated cartridge save store and a selected PC SAV file for restoration. The retrieved later-client sources do not name one universal default PC export directory; this is not an SD Saver directory.

**Update file:** The inspected stock EZClient 3.25 PC package includes Sysbin/EZLoader2.bin and Sysbin/EZLoader_GBA.bin. These are package-specific cartridge-loader files, not a universal SD-root updater. Exact board, driver and loader selection still require the matched source workflow.

**Repair:** Software-maintenance caution: the captured 3.25 client explicitly warns that RAM Check destroys all cartridge saves. Preserve exports with a supported known-working client before destructive tests or format changes. This does not establish a component, cell-replacement or charge-circuit repair map.

**Issues:** The historical maker FAQ attributes its damaged-filesystem message to incompatible flashing-client versions. It is not a universal diagnosis of failed hardware. Preserve working exports before any source-specific format or client-layout change.

**Consoles:** The reproduced historical specifications explicitly list this capacity as a standard GBA cartridge and describe GBA operation. Historical DS support is conditional/early; this is not a complete physical-PCB or later-host test matrix.

**Entry type:** Capacity variant

**Accessory fit:** Parent product: EZ-Flash II

**Save backup requirements:** Battery-backed saver and hardware RTC. Cartridge total SRAM is not each game export size; optional SMS uses separate NOR allocation.

**Documentation:** Source-linked capacity variant entry; unresolved attributes remain explicit.

**SRAM:** 2 Mbit total save SRAM / 256 KiB; per-game export size varies.

<a id="41114"></a>
## [41114] Photographic references

- [Package and cartridge (REF-005)](https://gbasp.ru/img/ezflashhistory1/image16.webp): Box capacity options describe offered variants, not the capacity of every cartridge in the family.
- [Front-label comparison (REF-006)](https://gbasp.ru/img/ezflashhistory1/image17.webp): This is a useful external naming comparison. It does not measure power draw or prove a particular internal flash-chip pairing.

[Parent gallery](../Galleries/ez-flash-ii.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41115"></a>
## [41115] Limits and remaining questions

Capacity is not a complete PCB revision. 128/256/512 saver values are in reproduced manual/FAQ; 1 Gbit 8 Mbit is explicit maker text. No 768 Mbit specimen or 6 Mbit SRAM is inferred.

<a id="41116"></a>
## [41116] Sources

- [EZ-FLASH 2 capacity cell and family comparison header](http://web.archive.org/web/20050207220016id_/http://www.ezflash.cn:80/productc.asp)
- [Cart Section; official technical specifications](http://web.archive.org/web/20060623170006/http://www.sosuke.com:80/ezflash/wiki/index.php/EZFlash_II_FAQ)
- [Only the memory-capacity sentence explicitly identifies EZ1 128/256 and EZ2 128/256 as having 2 Mb SRAM. Total cartridge save store, not each game file. No console boot/protection instructions are used here.](http://web.archive.org/web/20060222131426id_/http://www.ezflash.cn:80/en/article.asp?id=15)
- [Cart Section, official-manual specification quotation explicitly identifies 128/256/512/1024 Mbit EZ-Carts as standard GBA cartridge size; capacity/saver figures and individual save-mode support are separate.](http://web.archive.org/web/20060623170006/http://www.sosuke.com:80/ezflash/wiki/index.php/EZFlash_II_FAQ)
- [The same EZ-FLASH 2 product entry lists 1Gbits / 512Mbits / 256Mbits / 128Mbits and states that this second-generation product adds a real-time clock and hardware save emulation. Capacity membership and feature statement are explicit; no separate board test is inferred.](http://web.archive.org/web/20050207220016id_/http://www.ezflash.cn:80/productc.asp)
- [Active Products which stop production selection explicitly names I/II, III and original IV/Lite/Compact/Deluxe; original IV is described as miniSD. Excludes later native-microSD IV and Reform. Earlier 2008 capture/footer anomaly is retained separately in Legacy log 16355.](http://web.archive.org/web/20090330120700id_/http://www.ezflash.cn:80/products2.htm)
- [Original maker FAQ: select the game and matching SAV, then commit in that historical client workflow. No exact FAQ publication day, universal wrapper/length or board matrix supplied.](http://web.archive.org/web/20040406190616id_/http://www.ezflash.cn:80/showfaqe.asp?id=21)
- [Actual captured EZClient.exe SAV file-filter literals and langdata/English.lag RAM-check warning; static labels, not runtime or every-board compatibility.](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip)
- [EZ-FLASH I/II section identifies the EZClient family. Keep exact board, Classic/Transparent branch, writer driver and client conditions.](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm)
- [Contemporary PowerStar software-manual page describes selected-game Read RAM export to PC and Write RAM import; expressly provisional UI, not an exact numbered release or capacity pairing.](http://web.archive.org/web/20031125153451id_/http://www.gameboy-advance.net:80/flash_card/manual/ez-flash-2-powerstar-4-writer.htm)
- [Historical manufacturer FAQ attributes its damaged-filesystem notice to incompatible flashing-client versions and prescribes formatting. This is destructive historical advice, not an automatic current repair instruction.](http://web.archive.org/web/20040415162007id_/http://www.ezflash.cn:80/showfaqc.asp?id=11)
- [Actual April 15, 2004 capture: client-version layout incompatibility and historical formatting remedy. No publication date or exact PCB list is printed.](http://web.archive.org/web/20040415162007id_/http://www.ezflash.cn:80/showfaqc.asp?id=11)
- [Cart Section reproduced manual: explicitly names 128/256/512/1024 Mbit standard GBA cartridges; GBA and early DS support context. Community preservation, not a new per-unit test.](http://web.archive.org/web/20060623170006/http://www.sosuke.com:80/ezflash/wiki/index.php/EZFlash_II_FAQ)

