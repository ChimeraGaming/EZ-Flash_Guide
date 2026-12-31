<a id="43010"></a>
# [43010] New3in1 / EZ5C13

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA_NDS/2007_EZ-Flash_3in1.md)

**Classification:** Hardware revision. **Period:** Pictured 01/2008 silkscreen; first sale Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="43011"></a>
## [43011] Identification

**PCB marking:** EZ5C13

**Source manager label:** New3in1

**Shell:** DS Lite form in source example

**Battery:** CR1220 family example documented; exact cell marking not established for every pictured code

<a id="43012"></a>
## [43012] Documented differences

- Source-documented component substitution affects manager detection/initialization.

<a id="43013"></a>
## [43013] Software and save scope

**Firmware:** No normal onboard firmware installation. Compatible revision-aware host manager required; numeric revision and tool labels differ across sources.

**Saves:** Back up pending SRAM through the existing working manager before changing game, manager, software or host save files. Physical per-PCB SRAM remains incompletely mapped.

**Native:** Identified 3in1-family GBA expansion; DS-side manager software is separate, not native DS game storage.

**Cartridge slot:** GBA/Slot-2 connector in the source-identified DS Lite-form example.

**Kernel:** Requires a compatible revision-aware host manager; the expansion itself has no ordinary standalone microSD kernel.

**Storage:** Program/save files reside on the host card; expansion NOR/PSRAM is not a removable SD volume.

**Filesystem:** Not applicable as an expansion-owned filesystem. Follow the host card and compatible manager requirements.

**Save location:** Original ExpLoader documentation defaults to /GBA_SAVE, configurable through SaveDir. V-integrated /GBASAVE is a different manager workflow.

**Save format:** Original ExpLoader: .SAV plus .SV1 through .SV5. SRAM.BIN backs up the whole SRAM; it is not one game save.

**Update file:** No ordinary onboard kernel-update file. GBA_ExpLoader.NDS and its configuration run from the compatible host card.

**Issues:** ExpLoader documents a different SRAM layout from 3in1_ExpPack_Tool. Preserve pending SRAM before changing managers and choose a build supporting this revision.

**Consoles:** Source identifies a DS Lite-form example. Use a physically fitting Slot-2 host and compatible manager; a PCB code alone does not establish standalone GBA use.

**Manufacturing status:** 3in1 family listed among current maker products by March 29, 2009. The listing does not date this PCB/manager variant, production end or present stock.

**Save memory:** A May 2020 C13 owner reports Wood’s whole-SRAM backup as 512 KB, separate from a current game save. This is a manager/file-size report, not an inspected dump, fitted-chip density or per-game maximum.

**Entry type:** Hardware revision

**Accessory fit:** Parent product: EZ-FLASH 3in1 Expansion Pack

**Save backup requirements:** Back up pending SRAM through the existing working manager before changing game, manager, software or host save files. Physical per-PCB SRAM remains incompletely mapped.

**Documentation:** Source-linked hardware revision entry; unresolved attributes remain explicit.

**SRAM:** A May 2020 C13 owner reports Wood’s whole-SRAM backup as 512 KB, separate from a current game save. This is a manager/file-size report, not an inspected dump, fitted-chip density or per-game maximum.

<a id="43014"></a>
## [43014] Photographic references

- [PCB front (DSGB-IMG-015)](http://web.archive.org/web/20200305213131/https://gbatemp.net/attachments/v2_frontside-jpg.192413/): Covered memory/cell markings do not permit full part/density assignment.
- [PCB reverse identification image (DSGB-IMG-016)](http://web.archive.org/web/20200305213126/https://gbatemp.net/attachments/version2-png.192412/): Fine logic suffix faint; covered flash/PSRAM capacity unresolved.

[Parent gallery](../Galleries/ez-flash-3in1.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="43015"></a>
## [43015] Limits and remaining questions

A photograph/silkscreen is not a first-sale date, complete capacity register or every-loader detection test. Launch 2 Mbit versus later 4 Mbit SRAM specifications remain distinct.

<a id="43016"></a>
## [43016] Sources

- [Photographic C10/C13/C3/C11/C5 examples and source-specific manager labels.](https://gbatemp.net/threads/how-to-tell-which-version-of-the-3in1-you-have.130659/)
- [Maker representative Plus-era 512/128/4 Mbit specification; not per-PCB physical proof.](http://web.archive.org/web/20081230075738/http://ezflash.sosuke.com:80/viewtopic.php?f=16&t=13482)
- [Maintained manager README: revision-aware access and Plus write limitations.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/README.md)
- [Original retained V0.57 documentation: Introduction/SaveDir, SRAM-layout warning, six save choices and whole-SRAM backup; not per-PCB density proof.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/GBA_ExpLoader/Readme_EN_UTF-16.txt)
- [Maintained fork restores Plus support and distinguishes 64 MB writing from unsupported GBA Video playback. The original 0.57 source alone does not supply Plus support.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/README.md)
- [Actual maker current-products page, March 29, 2009 capture: Vi, V Plus, 3in1 and V / New Year Edition named. Reached through the observed products2.htm current-products link.](http://web.archive.org/web/20090329003043id_/http://www.ezflash.cn:80/products.htm)
- [eddebaby, May 6, 2020 post 2: explicitly identifies EZ5C13 and describes whole 512 KB backup; Wood version not supplied.](https://gbatemp.net/threads/gba-saves-getting-lost-r4-ds-ez-flash-3-in-1.562020/)

