<a id="43080"></a>
# [43080] Junior 71GL064A08 save-store variant

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GB/2019_EZ-Flash_Junior.md)

**Classification:** Observed component variant. **Period:** Reported/photographed substitution; production start/end Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="43081"></a>
## [43081] Identification

**Component marking:** 71GL064A08

**RAM:** True SRAM; 8 Mbit = 1 MB physical

**Sample scope:** Daid survey board; prefix readable in paired original photographs.

<a id="43082"></a>
## [43082] Documented differences

- Retention RAM technology differs; full suffix matters and a NOR-density prefix does not identify the RAM die.

<a id="43083"></a>
## [43083] Software and save scope

**Firmware:** No maker component-to-firmware compatibility matrix or matching public 1.07 source established; do not infer pairing from a chip suffix.

**Saves:** Battery retains pending save until kernel backup to microSD. Part standby specifications/calculations are not measured lifetime for every cartridge.

**Save memory:** True SRAM; 8 Mbit = 1 MB physical; kernel-addressable 256 KB and maximum 128 KB per game remain separate limits.

**Native:** Junior family specification: native GB/GBC software. This U4 suffix identifies save memory, not native GBA support.

**Consoles:** Maker lists GB, Pocket, Color and Advance/SP in backward-compatible GB/GBC operation. No component-specific SGB/GBP or current-firmware qualification is established.

**Cartridge slot:** GB/GBC cartridge connector; Advance/SP use GB/GBC cartridge mode. A save-component suffix does not identify another connector.

**Storage:** Family documentation uses removable microSD. U4 is the battery-backed save store, not the SD card or an independent game library.

**Capacity:** Maker family limits: 64 Mbit ROM and 1 Mbit per-game save; FAT32 media 4–32 GB. These documentary limits are separate from this U4 die capacity.

**Filesystem:** Stock 1.04 readme: FAT32/32 KB clusters. Affected November 2026 FW6 needs 16 KB-or-smaller clusters before updater loading; no FW7 fix or per-part compatibility is inferred.

**PSRAM:** This U4 save-store variant is true SRAM, not pSRAM. It does not identify a separate game-working-memory package.

**Battery:** The coin cell retains the clock and pending U4 saves. The suffix does not establish holder size, exact fitted cell, measured lifetime or replacement chemistry.

**Save location:** Developer stock documentation gives /SAVER/PKMRED.sav as an example. Installed kernel governs the path; this is not a reproduced 1.07 test for every U4 variant.

**Save format:** Developer 1.05-era documentation describes .sav with conditional 48-byte RTC metadata; preserve complete files. The U4 suffix does not select a format or qualify public 1.07.

**Kernel:** Stock card kernel filename: ezgb.dat. Current public 1.07 binaries and retained official 1.06 source remain separate; no U4-to-firmware qualification matrix is established.

**Update file:** Current listed public updater: Update_FW7_20261225.gb, separate from ezgb.dat. A filename identifies a package, not a safe source version or component-specific update.

**Issues:** Developer comparison distinguishes SRAM/pSRAM standby behavior. It is not measured lifetime for this unit or qualification of arbitrary stock/community firmware combinations.

**Manufacturing status:** Junior family product page retained by February 2, 2020; this U4 suffix has no established production period or current-stock status. Spansion had stopped offering the A08 MCP by its September 2007 datasheet; that is component status, not cartridge discontinuation.

**NOR:** Specified 71GL064A08 MCP: 64 Mbit (8 MiB) nominal NOR die. This is not a qualified GB-visible NOR library capacity.

**FRAM:** Specified U4 MCP contains NOR and SRAM/pSRAM, rather than FRAM. A complete-board FRAM inventory remains unverified.

**Repair:** Mancore reports a reworked Junior fitted with 71GL064A08 and a fresh battery in November 2026, with retention still reported December 16. This is a replacement-target example, not a factory-A08 defect or universal repair qualification.

**Entry type:** Observed component variant

**Accessory fit:** Parent product: EZ-FLASH Junior

**Save backup requirements:** Battery retains pending save until kernel backup to microSD. Part standby specifications/calculations are not measured lifetime for every cartridge.

**Documentation:** Source-linked observed component variant entry; unresolved attributes remain explicit.

**SRAM:** True SRAM; 8 Mbit = 1 MB physical; kernel-addressable 256 KB and maximum 128 KB per game remain separate limits.

<a id="43084"></a>
## [43084] Photographic references

- [PCB front (DSGB-IMG-001)](https://raw.githubusercontent.com/daid/ezflashjr/master/hardware/photos/front.jpg): Holder is empty; no cell label can establish battery type.
- [PCB back (DSGB-IMG-002)](https://raw.githubusercontent.com/daid/ezflashjr/master/hardware/photos/back.jpg): No battery or memory density marking on reverse.

[Parent gallery](../Galleries/ez-flash-junior.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="43085"></a>
## [43085] Limits and remaining questions

Component variant, not manufacturer-numbered PCB revision or dated retail model. Holder, complete BOM, date and measured drain cannot be transferred from another board.

<a id="43086"></a>
## [43086] Sources

- [Original developer comparison of complete SRAM/pSRAM suffixes and physical capacities.](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/battery-sram-swap.md)
- [Kernel-addressable RAM map distinct from physical die capacity.](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/psram-map.md)
- [Original developer board inventory; sample-specific parts, not a manufacturer revision register.](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/hardware-board.md)
- [Maker family features: GB/GBC, named host families, 64-Mbit ROM/1-Mbit save and FAT32 media 4–32 GB; not a component-specific test matrix.](http://web.archive.org/web/20200202090726/http://www.ezflash.cn:80/product/ezflash-junior/)
- [Actual readme.txt FAT32/32-KB recommendation; version-scoped and not a waiver of affected FW6 loading precautions.](http://web.archive.org/web/20200607002830id_/http://www.ezflash.cn/zip/juniorkernel20200310.zip)
- [Developer complete-suffix RAM table; physical save-store types/capacities and retention role, without measured lifetime inference.](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/battery-sram-swap.md)
- [Plain stock-save path example /SAVER/PKMRED.sav and card-backup description; no implementation analysis in this pass.](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/psram-map.md)
- [Documented 1.05-era normal-save output includes conditional 48-byte RTC metadata; no public 1.07 equivalence.](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/kernel-versions.md)
- [Actual current public filename listing is separate from source reproducibility and component compatibility.](https://www.ezflash.cn/download/)
- [Previously inspected user-facing large-cluster loading warning only; no implementation/protection analysis in this pass.](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/stage0/docs/fw6.md)
- [Actual 2020 maker family product listing. The page does not identify a U4 suffix, production period or current stock.](http://web.archive.org/web/20200202090726/http://www.ezflash.cn:80/product/ezflash-junior/)
- [Spansion S71GL064A_00_A4, September 6, 2007, PDF pages 3 and 8: density table and A08 BFW 0B/0F valid combinations; page 3 component end-of-offer footnote.](https://datasheet.datasheetarchive.com/originals/library/Datasheet-024/DSA00425641.pdf)
- [S71GL064A_00_A4, PDF page 3 composition table and page 8 A08 SRAM valid combinations; other packages not surveyed.](https://datasheet.datasheetarchive.com/originals/library/Datasheet-024/DSA00425641.pdf)
- [S71GL064A_00_A4 page 3 footnote: A08 MCP no longer offered; component lifecycle is not Junior cartridge status.](https://datasheet.datasheetarchive.com/originals/library/Datasheet-024/DSA00425641.pdf)
- [Mancore posts 33/35/37: November 9, 2026 target part/fresh battery; 1.05e-0918 plus mod description; December 16 follow-up.](https://gbatemp.net/threads/rapid-battery-drain-ez-flash-junior.620759/page-2)

