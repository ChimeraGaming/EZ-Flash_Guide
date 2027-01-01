<a id="41200"></a>
# [41200] EZ-Flash IV later full-size microSD hardware

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2005_EZ-Flash_IV.md)

**Classification:** Hardware revision. **Period:** A maker-sent native-MicroSD sample is reported in the original February 10, 2015 staff review; a manufacturer advertisement captured February 13, 2015 says kernel 1.75 already applied. Exact first-sale and manufacture dates remain Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="41201"></a>
## [41201] Identification

**PCB markings:** One identified 2015 review sample clearly shows EZ402TF 2014.08.14; this is literal board text, not a verified manufacture date for all native-MicroSD IV units.

**PCB color:** Blue-appearing PCB on the identified review sample; no calibrated color or every-board claim.

**Shell color:** Black pictured MICROSDHC-labelled full-size presentation.

**Shell dimensions:** Verified numeric cartridge dimensions Unknown.

**Storage interface:** Native microSD opening, not miniSD adapter and not short IV Lite.

**Memory components:** Original reviewer transcribes M6MGT321S4TP and Spansion 71WS512ND0BFWEP on the identified TF sample. The published JPEG suffixes are too faint for independent full confirmation; the battery obscures the other-side logic chip. Complete BOM remains Unknown.

**Battery type:** The reviewer reports CR2025 on this sample; the unchanged image shows a Maxell JAPAN lithium cell with part of its curved code covered by the metal tab. Independent readings are qualified by coverage. No charge-circuit or replacement compatibility is established.

**Battery function:** Parent-model save retention; no new RTC capability inferred.

<a id="41202"></a>
## [41202] Documented differences

- Physically different storage interface from original full-size IV.
- Later full-size GBA/SDHC context does not qualify every short Lite board.

<a id="41203"></a>
## [41203] Software and save scope

**Firmware:** Matching later IV microSD kernel family. Shared ezfla_up.bin name does not prove compatibility; Reform support starts separately at 2.04.

**Saves:** Pending battery-backed save copied on subsequent loader boot, not direct SD writes during play.

**Kernel:** Matching later IV microSD kernel family. Shared ezfla_up.bin name does not prove compatibility; Reform support starts separately at 2.04.

**Update file:** ezfla_up.bin is the documented IV-family update name in this entry's own software scope. A shared filename does not establish exact-board/source-version compatibility; Reform is separately scoped from 2.04.

**Native:** The manufacturer MicroSD-version photograph labels the cartridge for GBA/GBA SP/NDS. This establishes the intended GBA product role, not a per-game test or unconditional DS software mode.

**Consoles:** The maker’s pictured MicroSD-version label names GBA, GBA SP and NDS. Treat those as intended hosts; no every-model fit, DS-mode loader, DSi/3DS or game-compatibility matrix is supplied.

**Cartridge slot:** Full-size GBA-cartridge interface on the maker’s specifically labelled MicroSD-version exterior. The slot accepts the cartridge; its separate native microSD opening is the storage interface, not a miniSD adapter or short Lite shell.

**Capacity:** The captured maker MicroSD product page advertises card sizes from 2GB to 32GB and already-applied kernel 1.75. That is a published media range, not a fitted-memory measurement or proof for every card/kernel combination.

**Filesystem:** A January 2016 owner guide for the 2015 MicroSD re-release uses FAT32 with claimed kernel 1.77 and Windows 10. This is a historical owner workflow, not a manufacturer card/cluster matrix or proof for all later kernels.

**Save location:** Directory wording is era-specific: the historical EZ4Client manual uses saver, while the later IV quick tutorial says SAVE for boot-time backup. Preserve the existing whole card and pending save; neither source establishes one directory for every MicroSD PCB/kernel or authorizes renaming it.

**Save format:** The historical EZ4Client workflow creates a matching ordinary .sav file in saver. Later quick-tutorial backup wording does not specify a wrapper or length; do not treat an old generated stub, Instant Save state or arbitrary same-extension file as a universal later-kernel save.

**Issues:** The 2016 owner guide reports EZ4Client instability with bulk selections under its historical Windows 10/claimed 1.77 setup. This is a dated client report, not a verified 2.x-kernel defect or every-MicroSD-board behavior.

**Repair:** The later IV tutorial documents pending SRAM backup on the next kernel boot and an L-key skip. Preserve that pending save and the whole existing card before maintenance; this software precaution does not identify the cell, charging circuit or a universal hardware recovery procedure.

**PSRAM:** FAST6191’s identified 2015 native-MicroSD sample reports 16 MiB / 128 Mbit usable PSRAM and transcribes Spansion 71WS512ND0BFWEP. Independent notes for the now-photographed EZ402TF 2014.08.14 code also assign 128 Mbit PSRAM; full chip suffixes are not independently legible in the source photo.

**NOR:** The identified 2015 sample reports 32 MiB / 256 Mbit usable game NOR. Its attributed Spansion part is independently documented as 512 Mbit / 64 MiB physical NOR; the M6M part contains a separate 32 Mbit / 4 MiB flash die. These package figures are not added into usable game capacity or applied to every IV.

**SRAM:** The reviewer transcribes M6MGT321S4TP on the native-MicroSD EZ402TF sample. The acquired Renesas M6MGB/T321S4TP datasheet specifies 4 Mbit / 512 KiB SRAM plus 32 Mbit flash. The photo confirms board identity but is too faint for independent full-suffix confirmation; no all-board claim follows.

**Save memory:** For the reviewer-transcribed M6MGT321S4TP on this identified native-MicroSD sample, Renesas documents 4 Mbit / 512 KiB SRAM. This is component-documented total SRAM linked through the author’s part reading, not measured usable slots, each game file or a universal IV fitted-memory value.

**Manufacturing status:** The manufacturer Products index and IV product heading read EZ-FLASH IV (discontinued), observed January 1, 2027. The product page pictures the later black MICROSDHC cartridge and explicitly lists MicroSDHC up to 32 GB, so this is not solely the old miniSD notice. Exact production-end day, each PCB batch and dealer stock remain unestablished.

**Entry type:** Hardware revision

**Accessory fit:** Parent product: EZ-Flash IV

**Save backup requirements:** Pending battery-backed save copied on subsequent loader boot, not direct SD writes during play.

**Documentation:** Source-linked hardware revision entry; unresolved attributes remain explicit.

<a id="41204"></a>
## [41204] Photographic references

- [Exterior comparison (REF-008)](https://gbasp.ru/img/ezflashivomegadejunior/image4.webp): The image distinguishes the presentations; a printed label alone does not establish installed kernel, filesystem support or exact board revision.
- [MicroSD IV cartridge and retail tray (LEG-IMG-IV-MICROSD-2015-01)](http://web.archive.org/web/20150426185233id_/http://www.ezflash.cn/wp-content/uploads/2015/02/EZ4-1-1.jpg): Closed cartridge and tray; PCB, fitted battery and chip markings are not visible.
- [Three MicroSD IV cartridges (LEG-IMG-IV-MICROSD-2015-02)](http://web.archive.org/web/20150426185143id_/http://www.ezflash.cn/wp-content/uploads/2015/02/EZ4-2-2.jpg): Three closed shells; no same-unit PCB pair or runtime compatibility test.
- [MicroSD IV cartridge on its box (LEG-IMG-IV-MICROSD-2015-03)](http://web.archive.org/web/20150426185241id_/http://www.ezflash.cn/wp-content/uploads/2015/02/EZ4-3-3.jpg): Closed cartridge and box; photograph creation and exact first-sale dates are not established.
- [Native-microSD IV component side (LEG-IMG-IV-FAST2015-01)](http://web.archive.org/web/20150505151831id_/http://s2.filetrip.net/p/46/256202-EZ4%20new%20PCB%20Back%201.JPG.big.jpg): Full part suffixes are not independently readable; the silkscreen date is not a proven manufacture or first-sale date.
- [Native-microSD IV socket and cell (LEG-IMG-IV-FAST2015-02)](http://web.archive.org/web/20150505140536id_/http://s2.filetrip.net/p/46/256205-EZ4%20new%20PCB%20pins%202.JPG.big.jpg): Charging-circuit topology, replacement compatibility and complete hidden parts are not established by the photograph.
- [Native-microSD and miniSD IV component comparison (LEG-IMG-IV-FAST2015-03)](http://web.archive.org/web/20150505132217id_/http://s2.filetrip.net/p/46/256200-EZ4%20old%20and%20new%20comp%201.JPG.big.jpg): Faint chip suffixes, every production batch and a common complete BOM are not established.
- [Native-microSD and miniSD IV socket comparison (LEG-IMG-IV-FAST2015-04)](http://web.archive.org/web/20150505150822id_/http://s2.filetrip.net/p/46/256201-EZ4%20old%20and%20new%20comp%202.JPG.big.jpg): The differing fitted cells do not establish a safe substitute, common charging circuit or universal cell specification.

[Parent gallery](../Galleries/ez-flash-iv.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="41205"></a>
## [41205] Limits and remaining questions

The identified 2015 sample establishes EZ402TF 2014.08.14, not every PCB in this product branch, manufacture or first-sale dates, a complete BOM or all historical DS-mode support.

<a id="41206"></a>
## [41206] Sources

- [Image 4 shows white original IV and black full-size MICROSDHC-labelled IV; exact later PCB/launch date unresolved.](https://gbasp.ru/ezflashivomegadejunior-en.html)
- [December 30, 2026 Legacy IV MicroSD software listing; not a physical hardware launch/manufacture record.](https://www.ezflash.cn/download/)
- [Main product body: EZFlash IV MicroSD; MicroSD support, card range 2GB–32GB and already-applied 1.75. February 13, 2015 is a capture/advertisement bound, not publication, first-sale or manufacture date.](http://web.archive.org/web/20150213041028id_/http://www.ezflash.cn:80/ez-flash-iv-microsd/)
- [Unchanged manufacturer product JPEG linked by the MicroSD page; front labels say EZ-FLASH IV, MICROSDHC and FOR GBA/GBASP/NDS. Closed-shell intended-host context only; no PCB or fitted parts.](http://web.archive.org/web/20150426185233id_/http://www.ezflash.cn/wp-content/uploads/2015/02/EZ4-1-1.jpg)
- [Osga21, January 27, 2016, post 1: owned 2015 re-release, Windows 10, claimed kernel 1.77, FAT32 setup and bulk-client instability. Historical owner workflow, not maker filesystem/card matrix or 2.x compatibility.](https://gbatemp.net/threads/a-noobs-guide-to-ez-flash-iv-2015-release.412339/)
- [Actual EZ4-series manual explicitly names Deluxe. Sections 1.1/2.2/3.3 describe PC-reader removable volume, generated saver/<basename>.sav and pending SRAM backup. Historical client era only, not current 2.x or every later microSD PCB.](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip)
- [Inspected ez4quicktutorial.html, SAVE BACKUP: pending SRAM, next-kernel-boot backup, L skip and SAVE directory wording. This differs from the older manual saver spelling; no universal per-version directory migration inferred.](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip)
- [Actual named MicroSD product body; capture is an advertising bound, not a first-sale or production date.](http://web.archive.org/web/20150213041028id_/http://www.ezflash.cn:80/ez-flash-iv-microsd/)
- [FAST6191 February 10, 2015 posts 1/6 (post 5333429): maker-sent native-MicroSD sample;16 MB PSRAM/32 MB usable NOR and attributed M6MGT321S4TP / Spansion71WS512ND0BFWEP markings. Original author observations are separate from independently readable image markings.](http://web.archive.org/web/20150212101011id_/http://gbatemp.net:80/threads/new-ez4-sdhc-in-house-at-gbatemp.381182/)
- [Actual FileTrip gallery-linked source JPEG, blue EZ402TF 2014.08.14 silkscreen clearly inspected. Companion socket view256205 establishes native microSD; full IC suffixes too faint for independent complete transcription.](http://web.archive.org/web/20150505151831id_/http://s2.filetrip.net/p/46/256202-EZ4%20new%20PCB%20Back%201.JPG.big.jpg)
- [Retained actual publisher HTML, EZ402TF 2014.08.14 component subsection: S71WS512ND0 =512 Mbit NOR +128 Mbit PSRAM; M6MGT321S4TP =32 Mbit NOR +4 Mbit SRAM. Independent technical note, not a new measured density or every-IV assignment.](https://wiki.asie.pl/doku.php?id=flashcart:ezflash)
- [Actually acquired 95,025-byte mirrored Renesas M6MGB/T321S4TP datasheet, page 1 title/Description: 32 Mbit DINOR flash plus4Mbit SRAM. Author-transcribed fitted part linkage is distinct from chip-density documentation. No programming/security procedure is analyzed.](https://www.radioradar.net/en/files.html?fid=547937)
- [Current Products index labels EZ-FLASH IV (discontinued) beside the later black cartridge image, observed January 1, 2027.](https://www.ezflash.cn/products/)
- [H1 EZ-FLASH IV (discontinued); actual visible MicroSDHC support up to 32 GB and black MICROSDHC cartridge image. Old miniSD upgrade notice is separately labelled below.](https://www.ezflash.cn/product/ez-flash-iv/)

