<a id="42000"></a>
# [42000] Original Omega DE Rev.A

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md)

**Classification:** Hardware revision. **Period:** Original 2021 generation; retrospectively named Rev.A by the January 2022 comparison.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="42001"></a>
## [42001] Identification

**PCB marking:** OMEGA DE

**FPGA family:** Xilinx Spartan-6 LX9

**Exterior limit:** Closed shell and A/B operating switch cannot identify revision.

<a id="42002"></a>
## [42002] Documented differences

- LX9 rather than later LX16. Manufacturer says features/kernel are shared, but embedded FPGA firmware differs.

<a id="42003"></a>
## [42003] Software and save scope

**Firmware:** Original-DE ezkernelnew.bin family with exact revision/package instructions. No general downgrade ladder follows from shared kernel labels.

**Saves:** Original-DE FRAM workflow. Finish pending Mode A backup before microSD copying or mode changes. Last-used Mode B LINK requires its documented explicit NOR save export.

**Identity:** Original OMEGA DE/LX9 Rev.A, not BLUE.

**Firmware:** Current shared original-DE K1.06 bundle contains firmware 5 for Rev.A.

**Save memory:** Manufacturer pictured Rev.A uses FM28V100 1 Mbit FRAM; pictured component families do not establish every production batch.

**Native:** Native GBA software. The manufacturer explicitly says original Rev.A and Rev.B have the same product features; GB/GBC/NES playback remains embedded emulation, not native cartridge operation.

**Consoles:** Original-DE documented hosts: GBA, GBA SP, Game Boy Micro, Nintendo DS and DS Lite through the GBA slot. The manufacturer retains product features across Rev.A/B; this is documentation, not a test of every host or modification.

**Cartridge slot:** GBA cartridge / DS or DS Lite Slot-2 form factor. Original Rev.A/B are full-height original-DE cartridges; neither gains the original OMEGA short-shell option.

**Storage:** microSD, as documented for the shared original-DE kernel and product features. This does not identify a particular card-controller component or every compatible card.

**Capacity:** Original-DE manual specifies 4-128 GB microSD cards. The revision notice retains product features; this is a published range, not a capacity test of every card on each revision.

**Filesystem:** Original-DE manual documents FAT32 with 32 KiB allocation units for cards up to 32 GB and exFAT above 32 GB. Both original revisions use the shared kernel; format a backed-up card and retain model-specific setup guidance.

**PSRAM:** Documented original-DE game-memory capacity: 256 Mbit (32 MiB) PSRAM. The revision notice retains product features. This is a published usable capacity, not proof of the same fitted MCP or every production batch.

**NOR:** Documented original-DE game NOR capacity: 512 Mbit (64 MiB). The original hardware document separately lists the boot/kernel NOR. Retained product features do not establish identical chip suffixes or a production-wide BOM.

**Battery:** Manufacturer original-DE guidance specifies a holder-mounted CR1025 for RTC only; FRAM saves do not depend on it. This family guidance is distinct from a legible fitted-cell photograph for every revision/batch.

**Save location:** Stock shared original-DE kernel: /SAVER/ for ordinary game saves. Complete pending Mode A backup first; last-used Mode B LINK needs its explicit NOR SAVE SAV FILE export before copying the card.

**Save format:** Ordinary stock GBA game saves use .sav files. Save states are separate from ordinary saves. The shared original-DE kernel/file workflow does not make every game, emulator or custom-kernel format interchangeable.

**RTC:** RTC is a documented shared original-DE product feature. The CR1025 maintains it; game/emulator-specific RTC support remains qualified in the parent guide.

**States:** Addon real-time save is documented for the shared original-DE product. The manual warns of hardware register limits, graphical/audio glitches and possible crashes; it is not a universal game-compatibility guarantee.

**Reset:** Addon soft reset is documented for the shared original-DE product; default L+R+START can be configured. Clean boot and title-specific compatibility remain separate.

**Cheats:** The shared original-DE kernel lists stock .cht cheats with addon launching. Game-specific codes, versions and clean-boot behavior still require the parent guide.

**Rumble:** Rumble is a documented shared original-DE feature: supported GBA uses and the Mode B DS RUMBLE setting. This does not qualify every game or rumble-using homebrew.

**Link:** Mode B LINK presents the first NOR game for supported DS-GBA linking. The original-DE manual requires explicit LOAD SAVE FILE / SAVE SAV FILE synchronization; complete pending Mode A backup before switching modes.

**Expansion:** The original-DE manual documents Mode B RAM expansion and DS RUMBLE settings; the manufacturer says original Rev.A/B retain product features. This is advertised/documentary support, not qualification of every DS application or console.

**Kernel:** Original-DE Kernel 1.06 is explicitly applicable to both Rev.A and Rev.B in the manufacturer listing. The shared updater supplies FW5 for Rev.A and FW7 for Rev.B; historical same-kernel-number packages can contain different complete bytes.

**Update file:** ezkernelnew.bin, the original-DE updater explicitly listed for both original revisions. Separate BLUE uses ezbluekernel.bin and is not this hardware family; no safe downgrade ladder is implied.

**Repair:** The original-DE manual documents CR1025 RTC-cell replacement in its holder. Back up pending game saves first. Exact revision/batch repair parts, fault diagnosis and recovery success are not established by that maintenance instruction.

**SRAM:** The manufacturer pictured original OMEGA DE/LX9 Rev.A sample documents an S71GL064A08 MCP with 8 Mbit (1 MiB) SRAM, separate from 1 Mbit FRAM. This sample documentation is not a complete fitted-parts register for every batch.

**Issues:** The original-DE manual documents title-dependent addon/RTS limits. A universal current Rev.A defect or failure rate is not established; historical package and host reports retain their own dates and configurations.

**Manufacturing status:** The January 2022 manufacturer notice says LX9 sourcing could not continue for the foreseeable future and introduces Rev.B. The original-DE family was later described as discontinued in December 2026; exact Rev.A last production and dealer stock remain unestablished.

**Gaps:** Complete Rev.A fitted-part suffix/substitution chronology, current host/peripheral test matrix and universal update/recovery qualification remain unresolved. The documented original sample is not a production-wide BOM.

**Entry type:** Hardware revision

**Accessory fit:** Parent product: EZ-FLASH OMEGA Definitive Edition

**Save backup requirements:** Original-DE FRAM workflow. Finish pending Mode A backup before microSD copying or mode changes. Last-used Mode B LINK requires its documented explicit NOR save export.

**Documentation:** Source-linked hardware revision entry; unresolved attributes remain explicit.

**FRAM:** Manufacturer pictured Rev.A uses FM28V100 1 Mbit FRAM; pictured component families do not establish every production batch.

<a id="42004"></a>
## [42004] Photographic references

- [Annotated PCB front and back (official_de_pdf_p1)](https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/EZ-FLASH%20OMEGA%20DE%20DOCUMENT.pdf): The document describes its pictured board. Do not extend its component markings to every production revision.
- [Side-by-side PCB identification (official_de_revision_comparison)](http://web.archive.org/web/20260602225247id_/https://www.ezflash.cn/wp-content/uploads/2022/01/ezodeversion.jpg): Identify only visible markings and the documented revision. The image does not establish every production batch.
- [Bare PCB FPGA/component side (beyondconsoles_de_2022_fpga_side)](https://blogger.googleusercontent.com/img/a/AVvXsEi7pW_q57aupan6s8dadEczXumVrphAuYY8Y4VFafYcagkl2WECGfFPmMCofv3DThaCi7uyx4e9o62gZ24A8YNVUwXd39FQKwa-9QjIqS8nwfkCy1v3-P8JQ_q4iZJqxSZ2knVv79rMgLK8igN0BgH1PINErIEzJu33oICVZjL2dVIUeuGKJN1dWMsOTA=s2632): Article publication metadata is not a verified photo-capture date. The publisher presents these as opposite sides of its original DE sample; no batch-wide BOM, exact capacitor/oscillator electrical specification or Rev B/BLUE identification is inferred. The Spansion package text is faint/rotated; no complete MCP suffix is newly assigned from this view.
- [Bare PCB battery/FRAM side (beyondconsoles_de_2022_fram_side)](https://blogger.googleusercontent.com/img/a/AVvXsEg-j7NXkOvUkkfcr8rEwi3MvxxyanvmnfIdCH16ut0okFeAVl5Xz_gLG6KCeDdneCaRzz1QvSIa9LdtGaREHWAbCFA_oiDrJTKbzNjRk5Lt8HYQ4frGwMFsEAwk41tB9xePZlDjQnkHn97MMe25aX9apt2rodPVJ-pdHEMVXyXE4GWDjRipOJ6682pFvA=s2488): Article publication metadata is not a verified photo-capture date. The publisher presents these as opposite sides of its original DE sample; no batch-wide BOM, exact capacitor/oscillator electrical specification or Rev B/BLUE identification is inferred. The exact fitted-cell part is not established from this photograph.

[Parent gallery](../Galleries/ez-flash-omega-de.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="42005"></a>
## [42005] Limits and remaining questions

Identified Rev.A samples have manufacturer and independent paired photos. Complete per-batch suffixes/substitutions are not mapped; source-only photographs retain their own rights limits.

<a id="42006"></a>
## [42006] Sources

- [Left LX9/OMEGA DE board named Rev.A](http://web.archive.org/web/20220524153950id_/https://www.ezflash.cn/ez-flash-omega-definitive-edition-added-a-new-revision/)
- [Pages 1-2 documented original sample](https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/EZ-FLASH%20OMEGA%20DE%20DOCUMENT.pdf)
- [Section 3 paired Rev.A board photographs](https://www.beyondconsoles.tk/2022/03/ez-flash-omega-definitive-edition.html)
- [Ordinary-browser inspection December 30, 2026: original-DE K1.06, applicable to both Rev.A/B, shared ezkernelnew.bin SHA1 939be5c5aef62c3465b99d7bdd8311db1c96ac1a, FW5/Rev.A and FW7/Rev.B; documentary scope only.](https://www.ezflash.cn/download/)
- [Original-DE FAQ/user manual: battery page 2, microSD preparation page 3, save backup and SAVER directory, addon warnings and Mode B LOAD/SAVE/RAM/RUMBLE instructions; shared product features per revision notice.](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf)
- [December 30, 2026 ordinary-browser BLUE warning describes original EZODE as already discontinued; exact production day and dealer stock not established.](https://cn.ezflash.cn/)
- [Original manufacturer Basic OMEGA features table: native GBA, emulated GB/GBC/NES, cheat/state/RTC, 256 Mbit PSRAM, 512 Mbit game NOR, FAT32/exFAT and 4-128 GB. The separate revision notice explicitly retains product features.](http://web.archive.org/web/20210111161856id_/https://www.ezflash.cn/product/ez-flash-omega-definitive-edition/)
- [Original Rev.A review, introduction and Mode B section: GBA/DS host context, DS/DS Lite expansion modes and no half-length DS Lite version. These original sample observations are distinct from manufacturer feature equivalence.](https://www.beyondconsoles.tk/2022/03/ez-flash-omega-definitive-edition.html)

