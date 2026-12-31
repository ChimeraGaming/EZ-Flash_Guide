<a id="43030"></a>
# [43030] 3in1 later non-Plus / EZ5C11

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA_NDS/2007_EZ-Flash_3in1.md)

**Classification:** PCB revision. **Period:** Source calls it later production; pictured 7/2007 does not establish revision order or first sale.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="43031"></a>
## [43031] Identification

**PCB marking:** EZ5C11

**Source manager label:** Often 3in1

**Shell:** DS Lite form in source example

**Battery:** CR1220 family example documented; exact cell marking not established for every pictured code

<a id="43032"></a>
## [43032] Documented differences

- Non-Plus design in the source taxonomy; older managers can mishandle expansion mode.

<a id="43033"></a>
## [43033] Software and save scope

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

**Repair:** Apache Thunder reports a case-specific C11 resistor-layout change resolving power-cycle save corruption in June 2024. A second owner with different symptoms reported failure in February 2025. Match the actual fault and board; this is not a universal repair recipe.

**Save memory:** A September 2017 reply describes SRAM.BIN as a full 512 KB save/configuration dump in an identified C11 case. Replacing that file did not establish a hardware fix. Logical backup size is not a measured fitted-chip density or per-game allowance.

**PSRAM:** An owner-attributed C11 Rim diagnostic screenshot reports 16,384 KiB in Slot-2. This is an accessible RAM-window report, not an independently established fitted memory type, die density or manager test matrix.

**Capacity:** Owner-attributed C11 diagnostic context: 16,384 KiB (16 MiB) accessible Slot-2 RAM. This establishes neither the game-NOR library capacity nor the complete fitted memory density; no raw diagnostic file was retained.

**Entry type:** PCB revision

**Accessory fit:** Parent product: EZ-FLASH 3in1 Expansion Pack

**Save backup requirements:** Back up pending SRAM through the existing working manager before changing game, manager, software or host save files. Physical per-PCB SRAM remains incompletely mapped.

**Documentation:** Source-linked pcb revision entry; unresolved attributes remain explicit.

**SRAM:** A September 2017 reply describes SRAM.BIN as a full 512 KB save/configuration dump in an identified C11 case. Replacing that file did not establish a hardware fix. Logical backup size is not a measured fitted-chip density or per-game allowance.

<a id="43034"></a>
## [43034] Photographic references

- [PCB front (DSGB-IMG-019)](http://web.archive.org/web/20200305213128/https://gbatemp.net/attachments/ez5c11_front_x800-jpg.192420/): Battery and memory codes partly hidden; no complete density assignment.
- [PCB back (DSGB-IMG-020)](http://web.archive.org/web/20200305213130/https://gbatemp.net/attachments/ez5c11_back_x800-jpg.192421/): U3 memory marking remains too faint; printed date does not establish production chronology.
- [Annotated C11 board comparison (DSGB-IMG-088)](https://gbatemp.net/attachments/3in1c11changes-png.443575/): Gold 18 overprint and faint lines prevent a reliable full left-hand memory-part transcription. Cell text is partly covered. The borrowed panels are not independent new specimens, and this is not a universal repair instruction.
- [Reported C11 socket-side owner photograph (DSGB-IMG-089)](https://gbatemp.net/attachments/21533857_1653974881288577_659813124_o-jpg.98058/): The black tape hides the cell label. This side does not expose readable memory parts or independently establish a complete C11 silkscreen identifier.
- [Reported C11 RAM diagnostic (DSGB-IMG-090)](https://gbatemp.net/attachments/21441396_1653974891288576_1483305056_o-jpg.98060/): This is a software-reported RAM access window, not fitted die density, NOR capacity, a complete BOM or an independent hardware test. Raw image bytes were not retained, so no file hash is established.

[Parent gallery](../Galleries/ez-flash-3in1.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="43035"></a>
## [43035] Limits and remaining questions

A photograph/silkscreen is not a first-sale date, complete capacity register or every-loader detection test. Launch 2 Mbit versus later 4 Mbit SRAM specifications remain distinct.

<a id="43036"></a>
## [43036] Sources

- [Photographic C10/C13/C3/C11/C5 examples and source-specific manager labels.](https://gbatemp.net/threads/how-to-tell-which-version-of-the-3in1-you-have.130659/)
- [Maker representative Plus-era 512/128/4 Mbit specification; not per-PCB physical proof.](http://web.archive.org/web/20081230075738/http://ezflash.sosuke.com:80/viewtopic.php?f=16&t=13482)
- [Maintained manager README: revision-aware access and Plus write limitations.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/README.md)
- [Original retained V0.57 documentation: Introduction/SaveDir, SRAM-layout warning, six save choices and whole-SRAM backup; not per-PCB density proof.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/GBA_ExpLoader/Readme_EN_UTF-16.txt)
- [Maintained fork restores Plus support and distinguishes 64 MB writing from unsupported GBA Video playback. The original 0.57 source alone does not supply Plus support.](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/README.md)
- [Actual maker current-products page, March 29, 2009 capture: Vi, V Plus, 3in1 and V / New Year Edition named. Reached through the observed products2.htm current-products link.](http://web.archive.org/web/20090329003043id_/http://www.ezflash.cn:80/products.htm)
- [Apache Thunder posts 1/3/4, June–July 2024; ShadowOS posts 5/7 and author response 8, February 25, 2025.](https://gbatemp.net/threads/possible-fix-for-defective-ezflash-3in1-sram.657475/)
- [MetalMarZ identifies C11; Gyron_Oldvic September 7, 2017 post 6 explains whole 512 KB /4 Mbit SRAM.BIN; edited OP reports donated data did not fix the fault.](https://gbatemp.net/threads/back-up-sram-bin-of-ez-3in1-please.483299/)
- [MetalMarZ first post, attachment 98060: a separate guide researcher actually viewed the original Rim diagnostic with Found EZ-Flash of 16384 KiB in SLOT-2; C11 identity comes from owner text.](https://gbatemp.net/threads/back-up-sram-bin-of-ez-3in1-please.483299/)
- [MetalMarZ attachment 98060, actually displayed/read by a separate guide researcher in the ordinary source gallery; no retained bytes or independent second pixel inspection.](https://gbatemp.net/attachments/21441396_1653974891288576_1483305056_o-jpg.98060/)
- [MetalMarZ first-post Rim diagnostic attachment 98060, read by a separate guide researcher in the ordinary browser; source text names C11.](https://gbatemp.net/threads/back-up-sram-bin-of-ez-3in1-please.483299/)

