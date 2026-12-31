<a id="43100"></a>
# [43100] Junior 71PL032J80 save-store variant

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GB/2019_EZ-Flash_Junior.md)

**Classification:** Observed component variant. **Period:** Reported/photographed substitution; production start/end Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="43101"></a>
## [43101] Identification

**Component marking:** 71PL032J80

**RAM:** pSRAM; 8 Mbit = 1 MB physical

**Sample scope:** Developer table reports 0822/1022-coded boards; no corresponding complete inspected photo in this catalog.

<a id="43102"></a>
## [43102] Documented differences

- Retention RAM technology differs; full suffix matters and a NOR-density prefix does not identify the RAM die.

<a id="43103"></a>
## [43103] Software and save scope

**Firmware:** No maker component-to-firmware compatibility matrix or matching public 1.07 source established; do not infer pairing from a chip suffix.

**Saves:** Battery retains pending save until kernel backup to microSD. Part standby specifications/calculations are not measured lifetime for every cartridge.

**Save memory:** pSRAM; 8 Mbit = 1 MB physical; kernel-addressable 256 KB and maximum 128 KB per game remain separate limits.

**Native:** Junior family specification: native GB/GBC software. This U4 suffix identifies save memory, not native GBA support.

**Consoles:** Maker lists GB, Pocket, Color and Advance/SP in backward-compatible GB/GBC operation. No component-specific SGB/GBP or current-firmware qualification is established.

**Cartridge slot:** GB/GBC cartridge connector; Advance/SP use GB/GBC cartridge mode. A save-component suffix does not identify another connector.

**Storage:** Family documentation uses removable microSD. U4 is the battery-backed save store, not the SD card or an independent game library.

**Capacity:** Maker family limits: 64 Mbit ROM and 1 Mbit per-game save; FAT32 media 4–32 GB. These documentary limits are separate from this U4 die capacity.

**Filesystem:** Stock 1.04 readme: FAT32/32 KB clusters. Affected November 2026 FW6 needs 16 KB-or-smaller clusters before updater loading; no FW7 fix or per-part compatibility is inferred.

**PSRAM:** U4 save-store pSRAM; 8 Mbit = 1 MB physical; separate from loaded-game storage, kernel-addressable memory and per-game limits.

**Battery:** The coin cell retains the clock and pending U4 saves. The suffix does not establish holder size, exact fitted cell, measured lifetime or replacement chemistry.

**Save location:** Developer stock documentation gives /SAVER/PKMRED.sav as an example. Installed kernel governs the path; this is not a reproduced 1.07 test for every U4 variant.

**Save format:** Developer 1.05-era documentation describes .sav with conditional 48-byte RTC metadata; preserve complete files. The U4 suffix does not select a format or qualify public 1.07.

**Kernel:** Stock card kernel filename: ezgb.dat. Current public 1.07 binaries and retained official 1.06 source remain separate; no U4-to-firmware qualification matrix is established.

**Update file:** Current listed public updater: Update_FW7_20261225.gb, separate from ezgb.dat. A filename identifies a package, not a safe source version or component-specific update.

**Issues:** Developer comparison distinguishes SRAM/pSRAM standby behavior. It is not measured lifetime for this unit or qualification of arbitrary stock/community firmware combinations.

**Manufacturing status:** Junior family product page retained by February 2, 2020; this U4 suffix has no established production period or current-stock status.

**NOR:** Specified 71PL032J80 MCP: 32 Mbit (4 MiB) nominal NOR die. This is not a qualified GB-visible NOR library capacity.

**FRAM:** Specified U4 MCP contains NOR and SRAM/pSRAM, rather than FRAM. A complete-board FRAM inventory remains unverified.

**Repair:** moon_rabbit reports replacing 71PL032J80 with 71PL032J08, functional checks in November 2022 and year-plus retention in April 2024. This is one attributed rework result, not a universal procedure or firmware fix.

**Entry type:** Observed component variant

**Accessory fit:** Parent product: EZ-FLASH Junior

**Save backup requirements:** Battery retains pending save until kernel backup to microSD. Part standby specifications/calculations are not measured lifetime for every cartridge.

**Documentation:** Source-linked observed component variant entry; unresolved attributes remain explicit.

**SRAM:** pSRAM; 8 Mbit = 1 MB physical; kernel-addressable 256 KB and maximum 128 KB per game remain separate limits.

<a id="43104"></a>
## [43104] Photographic references


[Parent gallery](../Galleries/ez-flash-junior.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="43105"></a>
## [43105] Limits and remaining questions

Component variant, not manufacturer-numbered PCB revision or dated retail model. Holder, complete BOM, date and measured drain cannot be transferred from another board.

<a id="43106"></a>
## [43106] Sources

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
- [Actual S71PL-J_00_B3 family body, March 17, 2006: 32-Mbit flash / S71PL032J80 selector and density ordering key.](https://dtsheet.com/doc/406976/spansion-s71pl254jb0bfw0z0)
- [S71PL-J_00_B3, General Description and S71PL032J80 row: flash plus pSRAM; not a complete cartridge BOM.](https://dtsheet.com/doc/406976/spansion-s71pl254jb0bfw0z0)
- [moon_rabbit posts 2/7/8/16: corrected PL032J80 identity; November 2, 2022 replacement; December 10 follow-up; April 17, 2024 year-plus report.](https://gbatemp.net/threads/rapid-battery-drain-ez-flash-junior.620759/)

