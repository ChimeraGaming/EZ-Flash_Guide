<a id="41050"></a>
# [41050] EZ-Flash II original / pre-PowerStar

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2003_EZ-Flash_II.md)

**Classification:** Hardware revision. **Period:** Chinese announcement June 12, 2003; English June 30.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41051"></a>
## [41051] Identification

**PCB markings:** Unknown unless specifically identified below.

**PCB color:** Unknown by exact variant.

**Shell color:** Local paired comparison includes II label without Power Star.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Fixed NOR and external USB writer.

**Memory components:** Later PowerStar announcement contrasts earlier 3.3 V flash with new 1.8 V flash.

**Battery type:** Identify actual cell, terminals and charging circuit.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

<a id="41052"></a>
## [41052] Documented differences

- II adds hardware save emulation and RTC over I.
- Pre-PowerStar electronics are explicitly contrasted by maker.

<a id="41053"></a>
## [41053] Software and save scope

**Firmware:** Matching II/EZClient and board/writer driver; physical writer compatibility does not establish modern host support. No SD kernel.

**Saves:** Battery-backed saver and hardware RTC. Cartridge total SRAM is not each game export size; optional SMS uses separate NOR allocation.

**Kernel:** Matching II/EZClient and board/writer driver; physical writer compatibility does not establish modern host support. No SD kernel.

**Native:** The original June 2003 II announcement explicitly describes GBA operation; later DS compatibility is a separate software/hardware question.

**RTC:** Manufacturer documents a hardware real-time clock in the original II announcement; no unmeasured accuracy or all-board replacement-cell specification is implied.

**Reset:** Manufacturer documents A+B+Select+Start returning to the cartridge loader on the original II; this is its historical advertised implementation, not an IV/Omega hotkey.

**Cheats:** The original II announcement advertises EmuCheat CHT and VBA cheat-code support with 8/16/32-bit locking. Exact client/code compatibility remains source-era specific.

**Save memory:** The original II announcement describes hardware save translation into cartridge SRAM. Its exact total density remains capacity/PCB-specific.

**Filesystem:** Fixed NOR managed by the matched PC client. The documented menu/save-allocation workflow does not mount a removable SD volume; this is workflow context, not an inference about unobserved physical components.

**Update file:** The July 4, 2003 original-II notice links ez2v1beta1.zip and ezdriver.zip plus manuals. This historical II-only PC branch is not physical Writer2 or a universal SD-root updater.

**Manufacturing status:** Historical manufacturer classification: I/II appears on the March 30, 2009 archived stop-production list. This is family-level evidence, not this individual revision last-manufacture day, current dealer stock or software-support end.

**Save format:** For a supported matching stock EZClient workflow, the captured 3.25 interface labels ordinary save files as .sav, and the maker FAQ describes choosing a game-matched SAV. These sources do not define every raw byte layout, allocation length, editor wrapper or Instant Save state.

**Save location:** In the documented matched-client workflow, the selected game uses its allocated cartridge save store and a selected PC SAV file for restoration. The retrieved later-client sources do not name one universal default PC export directory; this is not an SD Saver directory.

**Repair:** Software-maintenance caution: the captured 3.25 client explicitly warns that RAM Check destroys all cartridge saves. Preserve exports with a supported known-working client before destructive tests or format changes. This does not establish a component, cell-replacement or charge-circuit repair map.

**Issues:** The historical maker FAQ attributes its damaged-filesystem message to incompatible flashing-client versions. It is not a universal diagnosis of failed hardware. Preserve working exports before any source-specific format or client-layout change.

**Consoles:** The original II announcement documents GBA use. This source alone does not establish a complete per-board, later-console or present-day PC-host matrix.

**Cartridge slot:** GBA cartridge/console interface in the maker-described II product range. The PowerStar chip-count distinction concerns hardware/driver identification; it does not provide numeric shell dimensions or a test of every later console.

**Capacity:** The photographed plain II example is labelled 256Mb, nominally 256 Mbit / 32 MiB. This is one labelled unit in a comparison, not the capacity of every cartridge or a mapping to either PowerStar chip-count type.

**NOR:** Manufacturer program-flash context: the PowerStar announcement describes 3.3 V Flash ROM for this named product generation. It does not establish a fitted NOR part number, density or a first/second PowerStar type-to-capacity map.

**Entry type:** Hardware revision

**Accessory fit:** Parent product: EZ-Flash II

**Save backup requirements:** Battery-backed saver and hardware RTC. Cartridge total SRAM is not each game export size; optional SMS uses separate NOR allocation.

**Documentation:** Source-linked hardware revision entry; unresolved attributes remain explicit.

**SRAM:** The original II announcement describes hardware save translation into cartridge SRAM. Its exact total density remains capacity/PCB-specific.

<a id="41054"></a>
## [41054] Photographic references

- [Front-label comparison (REF-006)](https://gbasp.ru/img/ezflashhistory1/image17.webp): This is a useful external naming comparison. It does not measure power draw or prove a particular internal flash-chip pairing.

[Parent gallery](../Galleries/ez-flash-ii.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41055"></a>
## [41055] Limits and remaining questions

The photograph contains both labels. No all-board chip inventory or exact serial range is established.

<a id="41056"></a>
## [41056] Sources

- [Main article title and printed timestamp](http://web.archive.org/web/20030702163538id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=259&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0)
- [EZ-Flash 2 PowerStar released; Published 2003-9-4](http://web.archive.org/web/20031001153328/http://www.ezflash.cn:80/english/)
- [Original II announcement, four numbered feature sections: hardware SRAM save support, four-button return, real-time clock and EmuCheat/VBA cheat support. Claims stay scoped to this original model, not copied to later capacity/PCB entries.](http://web.archive.org/web/20030702163538id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=259&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0)
- [Exact original hrefs: http://www.ezflash.cn/zip/ez2v1beta1.zip, http://www.ezflash.cn/zip/ezdriver.zip. Actual hrefs in retained original HTML, not a newly acquired or authenticated payload. No network/installation/execution.](http://web.archive.org/web/20031008190542id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=266&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0)
- [Active Products which stop production selection explicitly names I/II, III and original IV/Lite/Compact/Deluxe; original IV is described as miniSD. Excludes later native-microSD IV and Reform. Earlier 2008 capture/footer anomaly is retained separately in Legacy log 16355.](http://web.archive.org/web/20090330120700id_/http://www.ezflash.cn:80/products2.htm)
- [Original maker FAQ: select the game and matching SAV, then commit in that historical client workflow. No exact FAQ publication day, universal wrapper/length or board matrix supplied.](http://web.archive.org/web/20040406190616id_/http://www.ezflash.cn:80/showfaqe.asp?id=21)
- [Actual captured EZClient.exe SAV file-filter literals and langdata/English.lag RAM-check warning; static labels, not runtime or every-board compatibility.](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip)
- [EZ-FLASH I/II section identifies the EZClient family. Keep exact board, Classic/Transparent branch, writer driver and client conditions.](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm)
- [Contemporary PowerStar software-manual page describes selected-game Read RAM export to PC and Write RAM import; expressly provisional UI, not an exact numbered release or capacity pairing.](http://web.archive.org/web/20031125153451id_/http://www.gameboy-advance.net:80/flash_card/manual/ez-flash-2-powerstar-4-writer.htm)
- [Historical manufacturer FAQ attributes its damaged-filesystem notice to incompatible flashing-client versions and prescribes formatting. This is destructive historical advice, not an automatic current repair instruction.](http://web.archive.org/web/20040415162007id_/http://www.ezflash.cn:80/showfaqc.asp?id=11)
- [Actual April 15, 2004 capture: client-version layout incompatibility and historical formatting remedy. No publication date or exact PCB list is printed.](http://web.archive.org/web/20040415162007id_/http://www.ezflash.cn:80/showfaqc.asp?id=11)
- [Original June 2003 II announcement and GBA context; native platform is separate from modern PC driver support.](http://web.archive.org/web/20030702163538id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=259&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0)
- [Original II announcement identifies the GBA cartridge product and hardware-save/RTC role. GBA interface classification is distinct from numeric dimensions or all-console testing.](http://web.archive.org/web/20030702163538id_/http://www.ezflash.cn:80/ReadNews.asp?NewsID=259&BigClassName=EZ%b6%af%cc%ac&SmallClassName=%bf%aa%b7%a2%bd%f8%d5%b9&SpecialID=0)
- [Unchanged original comparison photograph: both cartridges say EZ-Flash II and 256Mb, foreground adds Power Star. Per-unit nominal labels only; not a first/second chip-count mapping or measured capacity.](https://gbasp.ru/img/ezflashhistory1/image17.webp)
- [English maker PowerStar release body explicitly says 1.8 V Flash ROM instead of 3.3 V. The separate Chinese announcement names only 1.8 V. Used as declared program-flash context, not an inferred density, fitted suffix or every later type/batch mapping.](http://web.archive.org/web/20031001153328/http://www.ezflash.cn:80/english/)

