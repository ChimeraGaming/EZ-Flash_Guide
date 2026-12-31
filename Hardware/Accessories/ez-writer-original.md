<a id="41800"></a>
# [41800] EZ-Writer (original I/II USB writer)

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md)

Physical USB writer accessory for original I/II. Distinct from the EZWriter PC application and Flash Advance parallel-port linker.

**Period:** Original 2002 I era; maker 2005 FAQ assigns it to I/II.

<a id="41801"></a>
## [41801] Identification and compatibility

**Interface:** USB; standard A-B cable in original manual.

**Dimensions:** Original V1.05 manual: 61 × 62 × 21 mm, assigned to writer, not cartridge.

**Power:** USB-powered; original manual does not guarantee hubs.

**Appearance:** Cream and translucent-purple original-source examples; color is not a complete type/BOM identifier.

**Markings:** Check actual underside type; not readable in the current cream local view.

**Status light:** Manual describes green idle/ready and red initialization/read/write; documentary behavior, no hardware test here.

**Host and software:** PC USB host. V1.05 explicitly lists Windows 98/2000/XP for EZ-Client plus its Windows driver; current OS/bitness support remains unqualified. Console support follows the inserted I/II cartridge. EZ-Client plus the matching Windows USB driver. Match the cartridge/client branch; EZWriter/EZ2Writer application names are not later physical Writer2/Writer3 identities.

**Component scope:** Connected-cartridge game/save memory does not identify memory fitted inside this USB writer; no complete per-writer PCB inventory is established.

- [Related model: EZ-Flash I](../../Models/GBA/2002_EZ-Flash_I.md)
- [Related model: EZ-Flash II](../../Models/GBA/2003_EZ-Flash_II.md)

### Technical reference

These findings describe this accessory. Inserted cartridges and PC applications retain their own specifications and version histories.

| Field | Accessory-specific finding |
| --- | --- |
| Native software | PC USB accessory using EZ-Client; game execution belongs to the inserted cartridge and console. |
| Compatible hosts and conditions | PC USB host. V1.05 explicitly lists Windows 98/2000/XP for EZ-Client plus its Windows driver; current OS/bitness support remains unqualified. Console support follows the inserted I/II cartridge. |
| Cartridge slot | Writer bay for the documented GBA-size EZ-Cart and supported original cartridges; standard USB A-B connection to the PC. |
| Storage interface | EZ-Client reads/writes the inserted cartridge. Game programs and saves reside there or in PC exports; no independent writer game-library capacity is specified. |
| Storage capacity | Cartridge/client dependent. V1.05 covers 128/256 Mbit EZ-Carts; those are cartridge capacities, not an internal writer storage rating. |
| Filesystems | The early client manages cartridge memory through a game grid. Its configured PC ROM directory is separate; this is not a removable SD-card workflow. |
| PSRAM | Unknown for the fitted USB writer; the connected cartridge's PSRAM specification is not a writer component specification. |
| NOR | Unknown for the fitted USB writer; the connected cartridge's NOR specification is not a writer component specification. |
| SRAM / save-store pSRAM | Unknown for the fitted USB writer; the connected cartridge's SRAM specification is not a writer component specification. |
| FRAM | Unknown for the fitted USB writer; the connected cartridge's FRAM specification is not a writer component specification. |
| Battery and its function | V1.05 specifies USB operation without an external supply and places the rechargeable save battery in EZ-Cart. A separate fitted writer-cell specification remains unidentified. |
| Save behavior | Use the matched I/II client. V1.05 bulk/current-save operations can update an existing EZF container; this early-client behavior is not a universal later-client rule. |
| Save directory | V1.05 bulk operations use the default ROM directory configured through Client.ini; current-game dialogs can choose a path. This is PC/client behavior, not an on-writer directory. |
| Save format | V1.05 documents combined .ezf program/save containers and standalone .sav exports. Preserve the installed client era and original allocation; renaming a file is not format conversion. |
| Kernel or client | EZ-Client plus the matching Windows USB driver. Match the cartridge/client branch; EZWriter/EZ2Writer application names are not later physical Writer2/Writer3 identities. |
| Firmware | PC client and USB driver are separate from the cartridge loader. V1.05 describes client-managed cartridge-loader updates; no standalone numbered writer-firmware release is established. |
| Update filename | V1.05 selects ezwriter.inf for the PC driver. Its BL.bin belongs to the cartridge loader written by the client, not a universal SD-root writer updater. |
| Known issues | V1.05 does not guarantee USB-hub operation and requires working host USB detection plus the matching driver. Red means initializing/reading/writing; removing the cart then can damage cartridge data or PC files. |
| Maintenance and repair | The manual supplies USB/driver/LED checks, not a complete PCB repair specification. Do not remove the cart during red read/write activity; fitted-component and replacement-part maps remain unresolved. |


<a id="41802"></a>
## [41802] Photographs

<!-- hardware-gallery:start -->

<!-- hardware-photo:REF-020:start -->

### Writer and interface comparison · REF-020

![Cream EZ USB writer and cable at left; Flash Advance parallel-port linker, cable and separate power supply at right.](../../Assets/Hardware/ez-flash-i/thumbnails/ref-020-640.webp)

[Open full-resolution original](../../Assets/Reference/i-writer-comparison.webp) · [Original source page](https://gbasp.ru/ezflashhistory1-en.html) · [Original image](https://gbasp.ru/img/ezflashhistory1/image11.webp)

Cream EZ USB writer and cable at left; Flash Advance parallel-port linker, cable and separate power supply at right.

**View/revision:** Cream EZ USB writer; underside type not visible.

**Credit:** Game Boy Advance Encyclopedia (GBASP); individual photographer not named on source page. **Inspection:** Original pixels inspected on 2026-12-30

**Limits:** This compares different products and interfaces. It does not identify physical EZ-Writer2 versus EZ-Writer3; no underside label or internal board is visible.

**Reuse:** Publisher permits noncommercial photo use with active link to the original page; separate from this guide's custom text license · [License](https://gbasp.ru/rules-en.html)

<!-- hardware-photo:REF-020:end -->

<!-- hardware-photo:REF-002:start -->

### Package, writer and cartridge · REF-002

![White EZ-Flash I package with 128m box check mark, writer, USB cable and EZ-Cart 128Mb cartridge.](../../Assets/Hardware/ez-flash-i/thumbnails/ref-002-640.webp)

[Open full-resolution original](../../Assets/Reference/i-white.webp) · [Original source page](https://gbasp.ru/ezflashhistory1-en.html) · [Original image](https://gbasp.ru/img/ezflashhistory1/image8.webp)

White EZ-Flash I package with 128m box check mark, writer, USB cable and EZ-Cart 128Mb cartridge.

**View/revision:** White 128 Mbit example.

**Credit:** Game Boy Advance Encyclopedia (GBASP); individual photographer not named on source page. **Inspection:** Original pixels inspected on 2026-12-29

**Limits:** The label is a bit-capacity marking. The closed shell does not establish its complete chip inventory.

**Reuse:** Publisher permits noncommercial photo use with active link to the original page; separate from this guide's custom text license · [License](https://gbasp.ru/rules-en.html)

<!-- hardware-photo:REF-002:end -->

<!-- hardware-photo:REF-004:start -->

### Cartridge, writer and box · REF-004

![Transparent EZ-Cart 256Mb package and matching writer beside the USB cable.](../../Assets/Hardware/ez-flash-i/thumbnails/ref-004-640.webp)

[Open full-resolution original](../../Assets/Reference/i-transparent.webp) · [Original source page](https://gbasp.ru/ezflashhistory1-en.html) · [Original image](https://gbasp.ru/img/ezflashhistory1/image14.webp)

Transparent EZ-Cart 256Mb package and matching writer beside the USB cable.

**View/revision:** Transparent 256 Mbit example.

**Credit:** Game Boy Advance Encyclopedia (GBASP); individual photographer not named on source page. **Inspection:** Original pixels inspected on 2026-12-29

**Limits:** The source identifies this as a later I presentation. Similar EZ-Cart branding also appears on II; inspect the full label and board.

**Reuse:** Publisher permits noncommercial photo use with active link to the original page; separate from this guide's custom text license · [License](https://gbasp.ru/rules-en.html)

<!-- hardware-photo:REF-004:end -->

<!-- hardware-photo:LEG-IMG-BORDEN-DESK:start -->

### Writer exterior with GBA loader screen · LEG-IMG-BORDEN-DESK

**Source-linked image; no local reuse permission established.** [Original source page](http://web.archive.org/web/20020927031630id_/http://www.ezflash.com.cn:80/) · [Original image](http://www.ezflash.com.cn/photos/desk.jpg) · [Recorded archive](http://web.archive.org/web/20021231082501/http://ezflash.com.cn:80/photos/desk.jpg)

Cream external writer with an attached USB cable beside a purple Game Boy Advance displaying EZ Loader Advance; visible Photo by Borden credit.

**View/revision:** Unknown.

**Credit:** Unknown. **Inspection:** Original archived pixels visually inspected on 2026-12-29; no sharpening, generated enhancement or pixel changes.

**Limits:** A pictured running menu does not establish which writer revision or fitted memory is present, how a transfer was performed, or present-day software compatibility. Archive image captures and earlier referring-page dates are not first-sale or photograph-taken dates.

**Reuse:** Unknown image-specific reuse permission; source links only

<!-- hardware-photo:LEG-IMG-BORDEN-DESK:end -->

<!-- hardware-photo:LEG-IMG-BORDEN-DESK2:start -->

### Writer cartridge bay and enclosure exterior · LEG-IMG-BORDEN-DESK2

**Source-linked image; no local reuse permission established.** [Original source page](http://web.archive.org/web/20020927031630id_/http://www.ezflash.com.cn:80/) · [Original image](http://www.ezflash.com.cn/photos/desk2.jpg) · [Recorded archive](http://web.archive.org/web/20021003062823/http://ezflash.com.cn:80/photos/desk2.jpg)

Cream writer enclosure with a gray cartridge seated at its front edge, beside a purple GBA; visible Photo by Borden credit.

**View/revision:** Unknown.

**Credit:** Unknown. **Inspection:** Original archived pixels visually inspected on 2026-12-29; no sharpening, generated enhancement or pixel changes.

**Limits:** No PCB view, board identifier or component inventory. Exterior resemblance alone cannot establish a complete revision mapping or capacity. Archive image captures and earlier referring-page dates are not first-sale or photograph-taken dates.

**Reuse:** Unknown image-specific reuse permission; source links only

<!-- hardware-photo:LEG-IMG-BORDEN-DESK2:end -->

<!-- hardware-photo:LEG-IMG-BORDEN-DESK3:start -->

### Translucent writer and labeled cartridge exterior · LEG-IMG-BORDEN-DESK3

**Source-linked image; no local reuse permission established.** [Original source page](http://web.archive.org/web/20021017102553id_/http://www.ezflash.com.cn:80/index.htm) · [Original image](http://www.ezflash.com.cn/photos/desk3.jpg) · [Recorded archive](http://web.archive.org/web/20021231083557/http://ezflash.com.cn:80/photos/desk3.jpg)

Translucent purple writer enclosure with a square USB socket beside a translucent cartridge labeled EZ-Cart 128Mb and part of a translucent GBA.

**View/revision:** Unknown.

**Credit:** Unknown. **Inspection:** Original archived pixels visually inspected on 2026-12-29; no sharpening, generated enhancement or pixel changes.

**Limits:** 128Mb is a printed cartridge-label rating, not an independently measured capacity. No component inventory or complete hardware revision can be derived from the translucent silhouette. Archive image captures and earlier referring-page dates are not first-sale or photograph-taken dates.

**Reuse:** Unknown image-specific reuse permission; source links only

<!-- hardware-photo:LEG-IMG-BORDEN-DESK3:end -->

<!-- hardware-photo:LEG-IMG-II-MANUAL-WRITER:start -->

### Original I/II USB writer exterior · LEG-IMG-II-MANUAL-WRITER

**Source-linked image; no local reuse permission established.** [Original source page](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip)

Purple translucent USB writer with attached cable and cartridge connector visible through the enclosure.

**View/revision:** Original I/II driver-install manual, with EZ2 source-document context; smaller duplicate view follows..

**Credit:** Unknown. **Inspection:** Inspected unchanged embedded JPEG pixels on 2026-12-30.

**Limits:** No readable underside/type label or fitted-chip markings. The manual context does not identify this as Writer3 or qualify every original writer revision. No standalone public image URL was observed.

**Reuse:** Unknown image rights; source-link only. No permission to rehost inferred from manufacturer publication.

<!-- hardware-photo:LEG-IMG-II-MANUAL-WRITER:end -->

<!-- hardware-gallery:end -->

<a id="41803"></a>
## [41803] Limits and sources

Complete writer PCB/current-host matrix Unknown. Flash Advance Linker at right in REF-020 is a separate third-party product, not an EZ revision. Physical hardware must be distinguished from EZWriter/EZ2Writer software names. Comparison host/interface/save-context fields retain the exact named manual/client eras and 2005 writer notice. Fitted writer memory/cell, quantitative power, exact Writer3 photographs, full current-host/revision support and production-end dates remain unresolved.

- [Hardware Feature EZ-Writer item 1; Hardware Operation Manual item 1](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm)
- [About EZWriter 3 in 1 driver; printed 2005-11-15; three writer roles](http://web.archive.org/web/20060222131415id_/http://www.ezflash.cn:80/en/article.asp?id=11)
- [driver install chinese.mht, MIME part 4 image003.jpg; SHA-256 3d29194488b9304dd51ece5ae3080a41759b31439fa94e7568965ea7097a593a](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip)
- [Writer-type body, displayed 2005-11-15 19:21: original/I-II, Writer2/III, Writer3/both; EZ_MODE.exe and shared EZClient 3.20/EZ3Manager 2.08. Localized time is not a launch day or assigned timezone.](http://web.archive.org/web/20060218215107id_/http://www.ezflash.cn:80/cn/article.asp?id=10)
- [V1.05 Hardware Feature EZ-Writer items 1–5, Hardware Operation items 1–3, Software Installation, Software Manual General/Update/Backup: original Windows 98/2K/XP host, USB power/interface, cartridge capacity/battery and early PC export scope.](http://web.archive.org/web/20021208052856id_/http://www.ezflash.com.cn:80/help_eng.htm)
- [Actual EZ-FLASH 3 Usage.mht in captured 2.05 ZIP: Driver installation, Software usage/System Setting and Console usage; driver_writr2/EZ-Writer2, USB setup, cartridge FAT16, pending backup and PC export.](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)
- [Actual driver install english.mht: Windows XP example and two install stages/green LED; historical example, not an exhaustive current-host claim.](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip)
- [Manufacturer Manager 1.0 announcement, displayed 2004-11-09: driver 1.020 fixes Windows 98 installation; specific historical writer/manager context.](http://web.archive.org/web/20041116113621/http://www.ezflash.cn:80/shownewse.asp?id=43)

