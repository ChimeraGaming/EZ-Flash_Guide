<a id="43020"></a>
# [43020] 3in1 Plus

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA_NDS/2007_EZ-Flash_3in1.md)

**Classification:** Capacity variant. **Period:** December 2008 developer announcement; exact first sale Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="43021"></a>
## [43021] Identification

**PCB marking:** EZ5C3 on one source-attributed Plus example

**Source manager label:** 3in1Pls

**Shell:** DS Lite form in source example

**Battery:** CR1220 family example documented; exact cell marking not established for every pictured code

<a id="43022"></a>
## [43022] Documented differences

- Plus family game NOR rises to 512 Mbit = 64 MB; PSRAM remains 128 Mbit = 16 MB.

<a id="43023"></a>
## [43023] Software and save scope

**Firmware:** No normal onboard firmware installation. Compatible revision-aware host manager required; numeric revision and tool labels differ across sources.

**Saves:** Back up pending SRAM through the existing working manager before changing game, manager, software or host save files. Physical per-PCB SRAM remains incompletely mapped.

**NOR:** Maker Plus-era 512 Mbit = 64 MB; C3 code alone does not establish it.

**PSRAM:** Maker Plus-era 128 Mbit = 16 MB.

**Save memory:** Maker Plus-era 4 Mbit SRAM; software banks and each physical PCB remain separate questions.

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

**Capacity:** Maker Plus specification: 512 Mbit NOR, 128 Mbit PSRAM, 4 Mbit SRAM. Maintained-manager 64 MB writing does not qualify 64 MB GBA Video playback or prove every C3 board.

**Manufacturing status:** 3in1 family listed among current maker products by March 29, 2009. The listing does not date this PCB/manager variant, production end or present stock.

**Entry type:** Capacity variant

**Accessory fit:** Parent product: EZ-FLASH 3in1 Expansion Pack

**Save backup requirements:** Back up pending SRAM through the existing working manager before changing game, manager, software or host save files. Physical per-PCB SRAM remains incompletely mapped.

**Documentation:** Source-linked capacity variant entry; unresolved attributes remain explicit.

**SRAM:** Maker Plus-era 4 Mbit SRAM; software banks and each physical PCB remain separate questions.

<a id="43024"></a>
## [43024] Photographic references

- [PCB front (DSGB-IMG-017)](http://web.archive.org/web/20200305213131/https://gbatemp.net/attachments/v3_frontside-jpg.192417/): Much of memory package covered by cell; no full density code readable.
- [PCB reverse identification image (DSGB-IMG-018)](http://web.archive.org/web/20200305213133/https://gbatemp.net/attachments/version3-png.192419/): Exact memory suffix not reliably legible; do not copy the clearer green-board part number into this image.

[Parent gallery](../Galleries/ez-flash-3in1.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="43025"></a>
## [43025] Limits and remaining questions

Blue C3 is attributed Plus by the photographic guide. A separate green C3 has a readable 512 KB SRAM package, but C3/color alone must not attach that sample to this 64 MB variant. Main-NOR marking plus same-unit manager pairing remains unresolved.

<a id="43026"></a>
## [43026] Sources

- [Photographic C10/C13/C3/C11/C5 examples and source-specific manager labels.](https://gbatemp.net/threads/how-to-tell-which-version-of-the-3in1-you-have.130659/)
- [Maker representative Plus-era 512/128/4 Mbit specification; not per-PCB physical proof.](http://web.archive.org/web/20081230075738/http://ezflash.sosuke.com:80/viewtopic.php?f=16&t=13482)
- [Maintained manager README: revision-aware access and Plus write limitations.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/README.md)
- [Original retained V0.57 documentation: Introduction/SaveDir, SRAM-layout warning, six save choices and whole-SRAM backup; not per-PCB density proof.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/GBA_ExpLoader/Readme_EN_UTF-16.txt)
- [Maintained fork restores Plus support and distinguishes 64 MB writing from unsupported GBA Video playback. The original 0.57 source alone does not supply Plus support.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/README.md)
- [Actual maker current-products page, March 29, 2009 capture: Vi, V Plus, 3in1 and V / New Year Edition named. Reached through the observed products2.htm current-products link.](http://web.archive.org/web/20090329003043id_/http://www.ezflash.cn:80/products.htm)

