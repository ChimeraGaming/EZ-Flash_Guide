<a id="41000"></a>
# [41000] EZ-Flash I Classic / original white

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2002_EZ-Flash_I.md)

**Classification:** Hardware revision. **Period:** Original 2002 hardware; separate Classic branch present by October 17, 2002.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41001"></a>
## [41001] Identification

**PCB markings:** Unknown unless specifically identified below.

**PCB color:** Unknown by exact variant.

**Shell color:** Cream/white source-identified classic example.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Fixed NOR, external USB writer; no card slot.

**Memory components:** One photographed 128 Mbit board: two Intel 28F640J3A120 and ICSI IC62LV2568LL-70H.

**Battery type:** Panasonic VL2020 rechargeable on the photographed board only.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

<a id="41002"></a>
## [41002] Documented differences

- Explicit Classic client branch differs from Transparent.
- Concrete per-unit chip/cell evidence exists without a universal BOM.

<a id="41003"></a>
## [41003] Software and save scope

**Firmware:** Original I only: preserve matching Classic/Transparent branch; unified 1.08 has an early-white compatibility warning. II-only EZ2Writer is a different PC application.

**Saves:** Battery-backed fixed SRAM; export with matching client. Early EZF container handling is client-specific and removed in 1.08; no automatic SD backup.

**Kernel:** Original I only: preserve matching Classic/Transparent branch; unified 1.08 has an early-white compatibility warning. II-only EZ2Writer is a different PC application.

**Native:** GBA software documented by the original manual and photographed Classic cartridge; this does not qualify later DS-mode operation.

**Cartridge slot:** The original 128/256 Mbit manual specifies standard GBA cartridge size. The 61 x 62 x 21 mm measurement belongs to the separate USB writer, not this cartridge.

**NOR:** The photographed 128 Mbit Classic board carries two Intel 28F640J3A120 packages; this per-unit view is not a universal Classic capacity or chip inventory.

**Save memory:** The photographed 128 Mbit Classic board carries ICSI IC62LV2568LL-70H SRAM. The original 128/256 manual specifies 2 Mbit / 256 KiB total save store; no every-Classic PCB claim follows.

**Filesystem:** Fixed NOR managed by the matched PC client. The documented menu/save-allocation workflow does not mount a removable SD volume; this is workflow context, not an inference about unobserved physical components.

**Consoles:** GBA is explicitly documented in the original 128/256 Mbit manual. Other console/board conditions are not established by this manual alone.

**Save location:** In the documented V1.05 workflow, bulk exports use the configured PC ROM directory in Client.ini; current-game export lets the user select a PC file. This is not an SD-card Saver directory.

**Save format:** V1.05 documents combined .ezf program/save containers and standalone .sav exports. Unified 1.08 removed EZF support; preserve the installed client era and original backup.

**Issues:** The manufacturer warns that Client 1.08 can reject early white Classic cartridges. This is a historical compatibility warning; no currently available service or safe all-board modification is established.

**Update file:** The original listing names Client_Classic_107b_Eng.zip as a historical Classic PC bundle. V1.05 separately names BL.bin as its cartridge loader; neither is a universal SD-root update file.

**Manufacturing status:** Historical manufacturer classification: I/II appears on the March 30, 2009 archived stop-production list. This is family-level evidence, not this individual revision last-manufacture day, current dealer stock or software-support end.

**Repair:** Keep a known-working Classic client; later-client labels do not prove early-white compatibility. Software-maintenance caution: the captured 3.25 client explicitly warns that RAM Check destroys all cartridge saves. Preserve exports with a supported known-working client before destructive tests or format changes. This does not establish a component, cell-replacement or charge-circuit repair map.

**Capacity:** The documented Classic photograph is a 128 Mbit / 16 MiB nominal example. Classic identifies a hardware/client branch, not one capacity for every cartridge; retain the sample qualification.

**Entry type:** Hardware revision

**Accessory fit:** Parent product: EZ-Flash I

**Save backup requirements:** Battery-backed fixed SRAM; export with matching client. Early EZF container handling is client-specific and removed in 1.08; no automatic SD backup.

**Documentation:** Source-linked hardware revision entry; unresolved attributes remain explicit.

**SRAM:** The photographed 128 Mbit Classic board carries ICSI IC62LV2568LL-70H SRAM. The original 128/256 manual specifies 2 Mbit / 256 KiB total save store; no every-Classic PCB claim follows.

<a id="41004"></a>
## [41004] Photographic references

- [Package, writer and cartridge (REF-002)](https://gbasp.ru/img/ezflashhistory1/image8.webp): The label is a bit-capacity marking. The closed shell does not establish its complete chip inventory.
- [PCB, battery side (REF-003)](https://gbasp.ru/img/ezflashhistory1/image10.webp): Visible markings are per-unit evidence. Battery chemistry and attachment must be checked on the actual board; do not substitute a generic non-rechargeable coin cell.

[Parent gallery](../Galleries/ez-flash-i.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41005"></a>
## [41005] Limits and remaining questions

White/re-shelled appearance alone is insufficient; no complete PCB/host/replacement-cell map.

<a id="41006"></a>
## [41006] Sources

- [First four client download labels](http://web.archive.org/web/20021017101140id_/http://www.ezflash.com.cn:80/download.htm)
- [Hardware Feature, EZ-Cart items 1 and 2](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm)
- [Actually inspected 128 Mbit Classic PCB photograph: literal Intel and ICSI markings and VL2020 cell; per-unit evidence, no universal component inventory.](https://gbasp.ru/img/ezflashhistory1/image10.webp)
- [Historical reconstruction and I/II/III photographs; secondary chronology is distinct from original maker notices.](https://gbasp.ru/ezflashhistory1-en.html)
- [V1.05 General, Main Grid, Update and Backup; original 128/256 scope. Selected PC file/loader metadata only.](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm)
- [2002.12.5 changes 6–7; compatibility/format statement only, no authentication mechanism analysis.](http://web.archive.org/web/20021208040127id_/http://www.ezflash.com.cn:80/download.htm)
- [Exact original hrefs: download/Client_Classic_107b_Eng.zip. Actual hrefs in retained original HTML, not a newly acquired or authenticated payload. No network/installation/execution.](http://web.archive.org/web/20021017101140id_/http://www.ezflash.com.cn:80/download.htm)
- [Active Products which stop production selection explicitly names I/II, III and original IV/Lite/Compact/Deluxe; original IV is described as miniSD. Excludes later native-microSD IV and Reform. Earlier 2008 capture/footer anomaly is retained separately in Legacy log 16355.](http://web.archive.org/web/20090330120700id_/http://www.ezflash.cn:80/products2.htm)
- [Actual captured EZClient.exe SAV file-filter literals and langdata/English.lag RAM-check warning; static labels, not runtime or every-board compatibility.](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip)
- [EZ-FLASH I/II section identifies the EZClient family. Keep exact board, Classic/Transparent branch, writer driver and client conditions.](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm)
- [Historical manufacturer FAQ attributes its damaged-filesystem notice to incompatible flashing-client versions and prescribes formatting. This is destructive historical advice, not an automatic current repair instruction.](http://web.archive.org/web/20040415162007id_/http://www.ezflash.cn:80/showfaqc.asp?id=11)
- [Existing photographed Classic 128 Mbit example, the same per-unit scope as this entry NOR/SRAM facts; not a universal Classic capacity map.](https://gbasp.ru/img/ezflashhistory1/image10.webp)

