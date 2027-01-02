<a id="42010"></a>
# [42010] Original Omega DE Rev.B

[Hardware catalog](../README.md) | [Identify a cartridge](../Identify.md) | [Compare hardware](../Compare.md) | [Timeline](../Timeline.md) | [Complete model documentation](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md)

**Classification:** Hardware revision. **Period:** January 2022 announcement: metadata January 18, displayed January 20 after modification. First production day Unknown.

This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.

<a id="42011"></a>
## [42011] Identification

**PCB marking:** EZODE

**FPGA family:** Xilinx Spartan-6 LX16

**Not this product:** Separate 2026 blue EZODE-B

**Mode limit:** Hardware Rev.B is not operating Mode B.

<a id="42012"></a>
## [42012] Documented differences

- LX16 replaces Rev.A LX9; manufacturer retains features/kernel and changes embedded FPGA firmware.

<a id="42013"></a>
## [42013] Software and save scope

**Firmware:** Use original-DE ezkernelnew.bin and exact package revision guidance. BLUE ezbluekernel.bin is incompatible. Historical complete K1.03 updaters differ despite their common displayed kernel version.

**Saves:** Original-DE FRAM workflow. Finish pending Mode A backup before microSD copying or mode changes. Last-used Mode B LINK requires its documented explicit NOR save export.

**Identity:** Original EZODE/LX16 Rev.B, not separate EZODE-B/BLUE.

**Firmware:** Current shared original-DE K1.06 bundle contains firmware 7 for Rev.B.

**Save memory:** Original-DE FRAM workflow. Complete paired readable Rev.B component photos remain unresolved; the no-photo S71PL sample report is not a universal BOM.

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

**SRAM:** Rev.B working-SRAM fitted part and capacity are not independently settled by a readable paired EZODE/LX16 board photograph. Do not copy the Rev.A sample 8 Mbit SRAM component value into a universal Rev.B BOM.

**Issues:** The manufacturer documented FW6 fixing graphical glitches/freezes in a small batch of original Rev.B and later FW7 adding S98 020-suffix support. These are release-scoped statements, not evidence that every Rev.B is faulty or that a present fault has the same cause.

**Manufacturing status:** The Chinese manufacturer BLUE warning describes original EZODE as already discontinued, observed December 30, 2026. Exact Rev.B last production, dealer stock and support-end dates remain unestablished; original-DE Kernel 1.06 remains listed.

**Gaps:** An inspected seller-listing photograph now identifies EZODE/XC6SLX16. Complete MCP marks, serial-bound opposite-face pairing and per-batch component/cell inventories remain unresolved; no universal update/recovery qualification.

**Entry type:** Hardware revision

**Accessory fit:** Parent product: EZ-FLASH OMEGA Definitive Edition

**Save backup requirements:** Original-DE FRAM workflow. Finish pending Mode A backup before microSD copying or mode changes. Last-used Mode B LINK requires its documented explicit NOR save export.

**Documentation:** Source-linked hardware revision entry; unresolved attributes remain explicit.

**FRAM:** Original-DE FRAM workflow. Complete paired readable Rev.B component photos remain unresolved; the no-photo S71PL sample report is not a universal BOM.

<a id="42014"></a>
## [42014] Photographic references

- [Side-by-side PCB identification (official_de_revision_comparison)](http://web.archive.org/web/20260602225247id_/https://www.ezflash.cn/wp-content/uploads/2022/01/ezodeversion.jpg): Identify only visible markings and the documented revision. The image does not establish every production batch.
- [Bare logic/MCP-side board held in a hand (ruten_ezode_lx16_logic_listing_20261128)](https://a.rimg.com.tw/c1/0b7/3af/kid7ye/b/75/22648276847477_989.jpg): The listing groups this logic face with a battery/FRAM-side view, but no serial-bound same-unit pairing, chain of custody, unmodified condition, tested operation, stock inventory or production-wide BOM is established. U2 complete ordering/suffix, U4 part, full FPGA package/speed suffix, fitted-cell type and oscillator specifications remain unqualified. No capacity/allocation or replacement compatibility is inferred from partial marks.

[Parent gallery](../Galleries/ez-flash-omega-de.md). A gallery includes other samples; use the image IDs assigned above for this entry.

<a id="42015"></a>
## [42015] Limits and remaining questions

The manufacturer identifies EZODE/LX16; an independently inspected listing photo now shows those identifiers. Its companion FM28V100-TG face is not independently serial-bound to that board. Complete memory ordering marks, batch-wide BOM and fitted-cell register remain Unknown.

<a id="42016"></a>
## [42016] Sources

- [Right LX16/EZODE board named Rev.B; shared kernel/features and different firmware](http://web.archive.org/web/20220524153950id_/https://www.ezflash.cn/ez-flash-omega-definitive-edition-added-a-new-revision/)
- [Original-DE K1.06/FW7 listing; detailed revision-qualified history retained](http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/)
- [Ordinary-browser inspection December 30, 2026: original-DE K1.06, applicable to both Rev.A/B, shared ezkernelnew.bin SHA1 939be5c5aef62c3465b99d7bdd8311db1c96ac1a, FW5/Rev.A and FW7/Rev.B; documentary scope only.](https://www.ezflash.cn/download/)
- [Original-DE FAQ/user manual: battery page 2, microSD preparation page 3, save backup and SAVER directory, addon warnings and Mode B LOAD/SAVE/RAM/RUMBLE instructions; shared product features per revision notice.](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf)
- [December 30, 2026 ordinary-browser BLUE warning describes original EZODE as already discontinued; exact production day and dealer stock not established.](https://cn.ezflash.cn/)
- [Original-DE changelog: Firmware6 fixes graphics/freezes in a small batch of Rev.B; current firmware and other chip variants are separately qualified.](http://web.archive.org/web/20240304081419id_/https://www.ezflash.cn/download/)
- [Original manufacturer Basic OMEGA features table: native GBA, emulated GB/GBC/NES, cheat/state/RTC, 256 Mbit PSRAM, 512 Mbit game NOR, FAT32/exFAT and 4-128 GB. The separate revision notice explicitly retains product features.](http://web.archive.org/web/20210111161856id_/https://www.ezflash.cn/product/ez-flash-omega-definitive-edition/)
- [Original Rev.A review, introduction and Mode B section: GBA/DS host context, DS/DS Lite expansion modes and no half-length DS Lite version. These original sample observations are distinct from manufacturer feature equivalence.](https://www.beyondconsoles.tk/2022/03/ez-flash-omega-definitive-edition.html)
- [Seller kid7ye groups two sample-board photographs; displayed November28 2026 listing time is not camera time. Same-unit identity, condition and reuse grant unestablished.](https://www.ruten.com.tw/item/22648276847477/)
- [Original800x600 JPEG,67327bytes,SHA25619efe658b1a4de188dc55e75e7bf68e0f0f2969f4b4e18916a960e91c7f3d0a6: EZODE/SPARTAN-6/XC6SLX16 independently read; complete MCP ordering marks not adopted.](https://a.rimg.com.tw/c1/0b7/3af/kid7ye/b/75/22648276847477_989.jpg)
- [Companion800x600 JPEG,82443bytes,SHA256c1cd34e44c6fc8cd93393f98e03e36b0bd508a1e0a12dbc89ffcbfd44b0aea87: RAMTRON/FM28V100-TG visible; parent-DE listing context, not serial-bound Rev.B inventory.](https://a.rimg.com.tw/c1/0b7/3af/kid7ye/b/75/22648276847477_115.jpg)

