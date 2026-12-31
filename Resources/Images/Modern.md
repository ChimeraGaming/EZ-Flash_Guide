<a id="1570"></a>
# [1570] Modern GBA visual references

[Return to Index](../../README.md#0000) | [Previous Section: legacy GBA](Legacy.md) | [Next Section: GB and DS](GB_DS.md) | [Related Guides: models](../../Models/README.md) | [Sources](Source_Index.md#1558)

Original Omega, original Omega DE Rev A/B, Air and the separate blue DE B require different identification. Local hardware photographs were inspected on 2026-12-29; additional source entries retain their individual review dates. Captions stop where the visible evidence stops.

[1571 Boards](#1571) | [1572 Mode switch](#1572) | [1573 Original DE revisions](#1573) | [1574 Air and BLUE](#1574) | [1575 Version-labeled menus](#1575)

<a id="1571"></a>
## [1571] Omega and original DE: battery-side boards

![PCB battery-side comparison: Omega / original Omega DE](../../Assets/Reference/omega-de-boards.jpg)

**REF-012: Omega board on the left has a tabbed coin cell; original DE board on the right shows a CR1025 holder, rumble motor and additional upper-right memory package.**

Only one side of each board is pictured. The DE cannot be assigned Rev A/B from the FPGA, which is not visible on this side; this is not the separate blue DE B.

[Open full-resolution photo](../../Assets/Reference/omega-de-boards.jpg) (1500 × 1036) · Photo: [Game Boy Advance Encyclopedia / GBASP](https://gbasp.ru/ezflashde-en.html) · [Noncommercial photo permission](https://gbasp.ru/rules-en.html). Unchanged source image; photograph date unknown.

BZL’s [April 2024 original-OMEGA review](https://blog.bzl-web.com/entry/2024/04/12/002944) supplies another [battery/socket-side photograph](https://cdn-ak.f.st-hatena.com/images/fotolife/B/BZL/20240411/20240411212041.jpg) and [opposite logic-side photograph](https://cdn-ak.f.st-hatena.com/images/fotolife/B/BZL/20240411/20240411212051.jpg). Both were inspected unchanged. The `Omega` identifier is visible, but complete chip and cell models remain unresolved. These are original OMEGA references, not original-DE Rev B evidence. Unknown reuse rights keep them as original-source links.

[Omega PCB reference](../../Models/GBA/2018_EZ-Flash_Omega.md#20606) | [Original DE PCB reference](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20706). The manufacturer programming document provides the other-side chip map; do not read a battery-side photograph as a complete component inventory.

<a id="1572"></a>
## [1572] Original DE A/B mode switch

![A/B switch position: Omega / original Omega DE](../../Assets/Reference/de-switch.webp)

**REF-013: The publisher's red arrow points to the original DE's A/B mode switch; the smaller Omega shell is underneath.**

The arrow is part of the original source image. Mode A/B is an operating-mode label, not original-DE hardware Rev A/B.

[Open full-resolution photo](../../Assets/Reference/de-switch.webp) (1500 × 1125) · Photo: [Game Boy Advance Encyclopedia / GBASP](https://gbasp.ru/ezflashde-en.html) · [Noncommercial photo permission](https://gbasp.ru/rules-en.html). Unchanged source image; photograph date unknown.

Identify the physical switch before following [original-DE operating-mode instructions](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20739). Move it only as documented with the console powered off. The switch letters do not identify the FPGA hardware revision.

<a id="1573"></a>
## [1573] Original DE hardware Rev A versus Rev B

Use the FPGA-side markings documented in the [model reference](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20704): original `OMEGA DE` / LX9 versus `EZODE` / LX16. Original hardware Rev B shares the original-DE kernel branch and is distinct from the later blue `EZODE-B` product. A seller title containing “B” is insufficient.

<a id="1574"></a>
## [1574] Air and the separate blue DE B

Consult [Air identification](../../Models/GBA/2025_EZ-Flash_Air.md#20805) and [DE B identification](../../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20905). The public [BLUE sleep/state report](https://www.reddit.com/r/EzFlash/comments/1w4n2oi/ez_flash_omega_definitive_edition_b_ezodeb/) includes an inspected [full-resolution EZODE-B board photograph](https://i.redd.it/j21gywq4oymh1.jpeg). Its printed board name and Spansion `98WS01GPF0FW003` marking are legible; the dark FPGA suffix is not assigned. This is one photographed unit, with no view of the opposite side. Unknown redistribution rights keep it as an original-source link.

A clear, permission-documented set of both PCB sides remains open for these newer products; no original-DE picture is substituted for either one. The linked model evidence separates visible components from the reported behavior of a cartridge.

A separate [issue16 repair photograph](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/16#issuecomment-5861767565), also published in a [Reddit post](https://www.reddit.com/r/EzFlash/comments/1wr9oxu/), shows the component face of an author-reported blue sample with readable `FM28V100-TG`. It is already altered: the annotated footprint has no component. It does not show an opposite `EZODE-B` identifier, a reliable cell type or a verified oscillator frequency/orientation, and must not be paired with the other user’s rear-board photograph. The two postings show the same annotated composition, not two specimens. [Exact source context](Source_Index.md#image-blue_sylviojoao_repair_fram_side).

<a id="1575"></a>
## [1575] Version-labeled menus and save commands

These actual screenshots were inspected on 2026-12-30. They illustrate particular software versions; displayed clocks and forum-edit dates do not date a release. Keep them beside the matching model instructions.

- **Original Omega:** [Taruru’s settings photograph](https://gametaruru.net/wp-content/uploads/2020/09/everdrive-gb-pro-19-scaled-e1599532207148.jpg) visibly shows `FW:7 K:1.07`. The separate [update-progress photograph](https://gametaruru.net/wp-content/uploads/2020/09/everdrive-gb-pro-17-scaled-e1599532124845.jpg) is at 75%, not completion. The article identifies Omega despite the reused image filenames.
- **Original DE:** [manufacturer FAQ page 11](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf#page=11) shows `FW:1 K:1.0`, with no Rev A/B label. [Page 8’s NOR menu](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf#page=8) shows `LOAD SAV FILE` and `SAVE SAV FILE`; the accompanying text limits those transfers to the first NOR game. See [DE save management](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20726) for directions and backup timing.
- **Air:** [manufacturer FAQ page 5](http://web.archive.org/web/20250721150540id_/https://www.ezflash.cn/air.pdf#page=5) explicitly shows `Rev.Air` and `FW:1 K:1.00`. This is an older manual example, not the current FW5/K1.06 package.
- **Separate blue DE B:** [Wokann’s original help-screen image](https://gbatemp.net/attachments/1780418203249-png.576117/) shows `Rev.BLUE` and `FW:1 K:1.01`. It identifies that pictured software, not the complete PCB or current FW3/K1.02 package.

These additional images remain source links because their individual reuse grants were not established. The [source-image entries](Source_Index.md#1558) retain exact captions, documents/pages, inspection status and remaining limits.
