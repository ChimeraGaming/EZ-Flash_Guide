<a id="41020"></a>
# [41020] EZ-Flash I 128 Mbit capacity

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2002_EZ-Flash_I.md)

**Classification:** Capacity variant. **Period:** Original 2002 V1.05 manual; capacity-specific first-sale day Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41021"></a>
## [41021] Identification

**PCB markings:** Unknown unless specifically identified below.

**PCB color:** Unknown by exact variant.

**Shell color:** Color alone does not establish the electronic revision.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Fixed 128 Mbit NOR (16 MiB nominal); USB writer.

**Memory components:** Manual specifies 2 Mbit saver; fitted parts remain board-specific.

**Battery type:** Identify actual cell, terminals and charging circuit.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

**Capacity label:** 128Mb / 128 Mbit

<a id="41022"></a>
## [41022] Documented differences

- 16 MiB nominal ROM before loader/SMS overhead.
- Original manual specifies 2 Mbit / 256 KiB total save memory.

<a id="41023"></a>
## [41023] Software and save scope

**Firmware:** Original I only: preserve matching Classic/Transparent branch; unified 1.08 has an early-white compatibility warning. II-only EZ2Writer is a different PC application.

**Saves:** Battery-backed fixed SRAM; export with matching client. Early EZF container handling is client-specific and removed in 1.08; no automatic SD backup.

**Capacity:** 128 Mbit / 16 MiB nominal NOR.

**Save memory:** 2 Mbit total save SRAM / 256 KiB original manual specification; not each game save size.

**Kernel:** Original I only: preserve matching Classic/Transparent branch; unified 1.08 has an early-white compatibility warning. II-only EZ2Writer is a different PC application.

**NOR:** 128 Mbit / 16 MiB nominal NOR. This is the capacity entry's documented fixed NOR, not a universal fitted-chip inventory.

**Native:** GBA software on the capacity-listed cartridge; no later DS-mode or unrelated-board qualification is inferred.

**Cartridge slot:** Standard GBA cartridge form/connector in the cited capacity documentation; PC programming uses a matching external USB writer.

**Filesystem:** Fixed NOR managed by the matched PC client. The documented menu/save-allocation workflow does not mount a removable SD volume; this is workflow context, not an inference about unobserved physical components.

**Consoles:** GBA is explicitly documented in the original 128/256 Mbit manual. Other console/board conditions are not established by this manual alone.

**Save location:** In the documented V1.05 workflow, bulk exports use the configured PC ROM directory in Client.ini; current-game export lets the user select a PC file. This is not an SD-card Saver directory.

**Save format:** V1.05 documents combined .ezf program/save containers and standalone .sav exports. Unified 1.08 removed EZF support; preserve the installed client era and original backup.

**Update file:** Within the V1.05 workflow, BL.bin in the PC client directory is the cartridge loader. It is not an SD-root updater; later client/Classic-Transparent branches must be matched separately.

**Manufacturing status:** Historical manufacturer classification: I/II appears on the March 30, 2009 archived stop-production list. This is family-level evidence, not this individual revision last-manufacture day, current dealer stock or software-support end.

**Repair:** Software-maintenance caution: the captured 3.25 client explicitly warns that RAM Check destroys all cartridge saves. Preserve exports with a supported known-working client before destructive tests or format changes. This does not establish a component, cell-replacement or charge-circuit repair map.

**Issues:** Capacity alone does not distinguish Classic from Transparent. The maker warns that unified Client 1.08 can reject early white Classic units; apply that warning only if the actual unit is that branch, not to every cartridge of this capacity.

**Entry type:** Capacity variant

**Accessory fit:** Parent product: EZ-Flash I

**Save backup requirements:** Battery-backed fixed SRAM; export with matching client. Early EZF container handling is client-specific and removed in 1.08; no automatic SD backup.

**Documentation:** Source-linked capacity variant entry; unresolved attributes remain explicit.

**SRAM:** 2 Mbit total save SRAM / 256 KiB original manual specification; not each game save size.

<a id="41024"></a>
## [41024] Photographic references

- [Package, writer and cartridge (REF-002)](https://gbasp.ru/img/ezflashhistory1/image8.webp): The label is a bit-capacity marking. The closed shell does not establish its complete chip inventory.
- [PCB, battery side (REF-003)](https://gbasp.ru/img/ezflashhistory1/image10.webp): Visible markings are per-unit evidence. Battery chemistry and attachment must be checked on the actual board; do not substitute a generic non-rechargeable coin cell.

[Parent gallery](../Galleries/ez-flash-i.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41025"></a>
## [41025] Limits and remaining questions

Capacity and Classic/Transparent overlap; they are not four independent electronic generations. The 256 Mbit image is one Transparent example, not every 256 Mbit board.

<a id="41026"></a>
## [41026] Sources

- [Hardware Feature, EZ-Cart items 1 and 2](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm)
- [Historical reconstruction and I/II/III photographs; secondary chronology is distinct from original maker notices.](https://gbasp.ru/ezflashhistory1-en.html)
- [Only the memory-capacity sentence explicitly identifies EZ1 128/256 and EZ2 128/256 as having 2 Mb SRAM. Total cartridge save store, not each game file. No console boot/protection instructions are used here.](http://web.archive.org/web/20060222131426id_/http://www.ezflash.cn:80/en/article.asp?id=15)
- [V1.05 General, Main Grid, Update and Backup; original 128/256 scope. Selected PC file/loader metadata only.](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm)
- [2002.12.5 changes 6–7; compatibility/format statement only, no authentication mechanism analysis.](http://web.archive.org/web/20021208040127id_/http://www.ezflash.com.cn:80/download.htm)
- [Active Products which stop production selection explicitly names I/II, III and original IV/Lite/Compact/Deluxe; original IV is described as miniSD. Excludes later native-microSD IV and Reform. Earlier 2008 capture/footer anomaly is retained separately in Legacy log 16355.](http://web.archive.org/web/20090330120700id_/http://www.ezflash.cn:80/products2.htm)
- [Actual captured EZClient.exe SAV file-filter literals and langdata/English.lag RAM-check warning; static labels, not runtime or every-board compatibility.](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip)
- [EZ-FLASH I/II section identifies the EZClient family. Keep exact board, Classic/Transparent branch, writer driver and client conditions.](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm)
- [Historical manufacturer FAQ attributes its damaged-filesystem notice to incompatible flashing-client versions and prescribes formatting. This is destructive historical advice, not an automatic current repair instruction.](http://web.archive.org/web/20040415162007id_/http://www.ezflash.cn:80/showfaqc.asp?id=11)
- [Unified 1.08 changes 6–7: early-white compatibility and EZF removal. Conditional branch warning, not a fault assigned to every 128/256 Mbit cartridge.](http://web.archive.org/web/20021208040127id_/http://www.ezflash.com.cn:80/download.htm)
- [Separate Classic and Transparent client listings; establishes the named original-I branch, not every PCB or a later DS-mode test.](http://web.archive.org/web/20021017101140id_/http://www.ezflash.com.cn:80/download.htm)

