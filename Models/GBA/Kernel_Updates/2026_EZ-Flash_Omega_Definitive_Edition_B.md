<a id="50900"></a>
# [50900] EZ-Flash Omega Definitive Edition B Firmware and Kernel History

[Return to Index](../../../README.md) | [Previous Section: Model](../2026_EZ-Flash_Omega_Definitive_Edition_B.md) | [Next Section: Firmware Directory](../../../Docs/Firmware.md)

Applicable Models: EZ-FLASH OMEGA Definitive Edition B; check board identity before updating. Related: [Saves](../../../Docs/Save.md), [Troubleshooting](../../../Troubleshooting/README.md). Package inspection December 29, 2026; support follow-up December 30, 2026.

Release metadata: kernel 1.02; firmware 3; update file `ezbluekernel.bin`; archive `omegade-B-F3K102.zip`. Release date: Unknown exact publication date. [Manufacturer-hosted target](https://www.ezflash.cn/zip/omegade-B-F3K102.zip) is linked by the [retailer release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-B-Downloads.html). The current manufacturer package was subsequently retrieved through its live official page and statically inspected. Its binary digest matches the manufacturer listing; no updater was executed or flashed. The retailer remains a secondary historical source. Internal ZIP timestamps and filename date labels are not independently verified publication dates.

Back up the active save through the working loader before copying SD files. Use the model page for full setup and save-transition instructions. Historical versions below are documentation, not a recommendation to downgrade. No complete downgrade matrix was verified.


<a id="50901"></a>
## [50901] Current Version

- Kernel: 1.02
- Firmware: 3
- Update file: `ezbluekernel.bin`
- Required hardware marking: `EZODE-B`
- PCB color: Blue

[Retailer release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-B-Downloads.html)

[Official EZ-FLASH Downloads](https://www.ezflash.cn/download/)

The Omega Definitive Edition B is a separate model from the original 2021 Omega Definitive Edition.

The two models do not share kernels or firmware.

---

<a id="50902"></a>
## [50902] Update Instructions

1. Confirm that the cartridge has a blue PCB marked `EZODE-B`.
2. Complete the pending active-save backup through the working kernel, then copy `SAVER` externally.
3. Download and extract the latest Definitive Edition B package.
4. Place `ezbluekernel.bin` in the root of the microSD card.
5. Insert the microSD card into the cartridge.
6. Hold `R` while powering on the console.
7. Do not turn off the console during the kernel or firmware update.
8. Restart the console after the update.
9. After restarting as instructed, confirm the installed kernel and firmware on the HELP page, marked with a question mark. [Current version-display source](https://github.com/ezflash-team/ezbluekernel/blob/109f1a050d9c35008379ce61ae40d05dc528c614/source/helpwindow.c#L19).

Only use `ezbluekernel.bin` made specifically for the Omega Definitive Edition B.

---

<a id="50903"></a>
## [50903] Version History

| Kernel | Firmware | Changes |
| --- | --- | --- |
| 1.02 | 3 | Updated NOR flashing/reading compatibility. |
| 1.01 | 2 | Addressed problems with 32MB and 64MB movie ROMs, improved NOR compatibility on modified GBA systems, and fixed an FC or NES emulator exit problem. |
| 1.00 | 1.0 | Initial factory release. |

---

<a id="50904"></a>
## [50904] Kernel 1.02 and Firmware 3

The checked release listing adds NOR flashing/reading compatibility. Community sleep/save-state reports under this combination remain attributed, not confirmed universal defects. See the model page for symptom-based diagnosis.

<a id="50905"></a>
## [50905] Kernel 1.01 and Firmware 2

This was the first update following the initial factory release.

<a id="50906"></a>
### [50906] Movie ROM Compatibility

- Addressed an issue involving 32MB and 64MB GBA movie ROMs

<a id="50907"></a>
### [50907] NOR Compatibility

- Improved NOR flash compatibility on modified GBA systems

<a id="50908"></a>
### [50908] FC and NES Emulator Exit

- Fixed a problem that could occur when exiting an FC or NES ROM

`FC` refers to the Famicom version of the built-in NES emulator support.

---

<a id="50909"></a>
## [50909] Firmware Compatibility

The Definitive Edition B uses:

`ezbluekernel.bin`

The original 2021 Definitive Edition uses:

`ezkernelnew.bin`

These files are not interchangeable.

Do not install:

- Original Omega `ezkernel.bin`
- Original Definitive Edition `ezkernelnew.bin`
- Air `ezairkernel.bin`

---

<a id="50910"></a>
## [50910] Upgrade Warnings

- Confirm that the board is blue and marked `EZODE-B`.
- Do not identify the cartridge only by the front label or shell.
- Do not install original Definitive Edition firmware.
- Do not interrupt the kernel or firmware update.
- Do not interrupt NOR writing, deletion, or formatting.
- Back up the `SAVER` folder before updating.
- Use a charged console or a reliable external power source.
- Existing custom kernels for the original Definitive Edition are not compatible.

---

<a id="50911"></a>
## [50911] Known Version Issues

<a id="50912"></a>
### [50912] Initial Kernel 1.00 and Firmware 1.0

The first update addressed problems involving:

- 32MB and 64MB movie ROMs
- NOR use on modified GBA systems
- Exiting FC or NES games

These are the fixes historically listed for Kernel 1.01 and Firmware 2. The current listing is Kernel 1.02 and Firmware 3; use the model-specific update instructions and preserve saves before any change.

<a id="50913"></a>
### [50913] Original Definitive Edition Firmware

Installing `ezkernelnew.bin` from the original Definitive Edition will not update the Definitive Edition B correctly.

Use only `ezbluekernel.bin`.

<a id="50914"></a>
### [50914] Limited Update History

The Definitive Edition B is a newer model and has three listed release combinations:

- Kernel 1.00 and Firmware 1.0
- Kernel 1.01 and Firmware 2
- Kernel 1.02 and Firmware 3

Additional entries should only be added when an official changelog is published.

---

<a id="50915"></a>
## [50915] Sources

- [Retailer blue B release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-B-Downloads.html)
- [Official EZ-FLASH Manufacturer Downloads](https://www.ezflash.cn/download/)


Last verified: 2026-12-30 support and historical-package follow-up; documentation and static bytes only, no physical update testing. Recovery: Normal R updater; blue-specific full recovery image/downgrade matrix Unknown. Archived versions: actual manufacturer-linked F1/F2 ZIPs inspected, with K1.00/K1.01 literal kernel labels; no universal source-version/downgrade compatibility or resolution of the separately pictured FW1/K1.01 pair established.


<a id="50990"></a>
## [50990] Package and source audit

The current manufacturer `omegade-B-F3K102.zip` was retrieved through the live official page and statically inspected. It contains only `ezbluekernel.bin`, **2,124,252 bytes**, SHA-1 `ff66ff0413dea3715023c8f04e51faaf96b87014`, matching the manufacturer's displayed digest. No separate changelog is bundled. The updater contains the `1.02` version marker.

The ZIP member timestamp is August 10, 2026, 15:55:02 without a timezone. This is archive/build metadata, not proof of first public publication. Product-page publication metadata is May 26, 2026, separate from the original-DE Rev.B history. No updater was executed or flashed.

The actual manufacturer-linked Chinese folder supplied two older one-member ZIPs, each containing only the 2124252-byte `ezbluekernel.bin`:

| Archive | ZIP bytes | Kernel SHA1 | Static literal |
| --- | --- | --- | --- |
| `ezode-B-F1K1.zip` | 595173 | `beafff0c9b3bbf3ba30276bc5f4a73108d3dd75e` | `K:1.00` at offset 668364 |
| `omegade-B-F2K101.zip` | 594120 | `b88429c98aa28f7f0d857632c68785286aa82f76` | `K:1.01` at offset 667776 |

Neither older ZIP supplies a README/changelog or explicit source-version minimum. The first member SHA1 matches the actual June 2 English manufacturer listing, but its original English href spells the ZIP `omegade-B-F1K1.zip`. That English ZIP was not retrieved, so complete archive equality is unestablished. The Chinese member timestamps June 1 at 14:38:14 and June 25 at 10:49:38 have no timezone and do not independently date publication. Static kernel labels do not prove the installed firmware version. Wokann's separately inspected community HELP screenshot reads FW1/K1.01; its exact package provenance remains unresolved rather than being assigned to either retrieved archive. Original-DE files remain unsuitable, and no safe update/downgrade ladder is inferred.

[Current manufacturer package](https://www.ezflash.cn/zip/omegade-B-F3K102.zip) | [Original product capture](http://web.archive.org/web/20260527164453id_/https://www.ezflash.cn/product/ez-flash-omega-definitive-edition-b/) | [Package fingerprints](../../../Resources/Research/Claims/modern_packages.json)

[Manufacturer-linked historical BLUE folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=164349403&fk=304dde) | [Historical English listing](http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/) | [Wokann pictured version, post 9](https://gbatemp.net/threads/new-version-ez-flash-omega-definitive-edition-b.682007/)

<a id="50991"></a>
## [50991] Official source release and package scope

The first source-content commit in the manufacturer's new official BLUE account is dated November 10, 2026, `109f1a050d9c35008379ce61ae40d05dc528c614`; the original forum post 17 also bounds public availability by that day. This does not establish the exact first push/publication time. Its README identifies `ezbluekernel.bin` as the update output. The source's `image.bin` exactly equals the current updater's resource suffix beginning at byte offset `0x100000`. Its 464,544-byte embedded firmware block matches the FW3 source constant, CRC32 `22DD74FA`.

This links the inspected current distribution package to the source resource image. It is not a physical installation test or a reproduced source build. The source commit date, ZIP member timestamp and first public package availability remain separate events. Original-DE binaries remain unsuitable for blue B.

For failed boot recovery, the manufacturer's December 3 reply specifically warns against writing another blue card's dump because device data differs and permanent damage may result. No device dumps were obtained or analyzed.

[Official source commit](https://github.com/ezflash-team/ezbluekernel/commit/109f1a050d9c35008379ce61ae40d05dc528c614) | [Manufacturer account announcement](https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/) | [Recovery warning, post #3](https://gbatemp.net/threads/looking-for-a-working-eeprom-dump-for-the-ez-flash-omega-definitive-edition-b.685388/)

<a id="50992"></a>
## [50992] Mode B RAM support reports

The manufacturer lists DS RAM expansion and Browser support. The public BLUE loader separately encodes RUMBLE, RAM and LINK, and persists the chosen value when settings are saved. This confirms the intended loader interface, not physical RAM compatibility for every board or firmware.

The [BLUE RAM discussion](https://gbatemp.net/threads/ez-flash-omega-de-b-blue-mode-b-ram-option-pak-does-not-work.684302/) reports RAM behaving like LINK or not being detected by memtestARM. sydstarwave's September 9 report describes working RUMBLE; HippoPilot later reports the same RAM symptom despite a normal kernel reinstall. Twinleaf adds a December 23 report. HippoPilot's [December 29 follow-up](https://gbatemp.net/threads/ez-flash-omega-de-b-blue-mode-b-ram-option-pak-does-not-work.684302/post-10975752) says no solution is known.

The eight inspected posts do not supply an exact installed FW/K pair, a manufacturer reply, confirmed cause or demonstrated fix. Their firmware explanation remains speculation. The DS Style recommendation in the final post concerns navigation/customization, not a tested RAM fix. Do not label this as a proven FW3 defect, promise a reinstall will resolve it, or import original-DE updater files. Complete save backups and record the console, saved Mode B choice, displayed versions and DS-side test before seeking support.

[Pinned Mode B settings source, selections and save action](https://github.com/ezflash-team/ezbluekernel/blob/109f1a050d9c35008379ce61ae40d05dc528c614/source/setwindow2.c#L129) | [Manufacturer operation reference, original DE FAQ page 12](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf#page=12)

<a id="50993"></a>
## [50993] Version-specific RTS reports and author attribution

[Robert1991's official-repository issue](https://github.com/ezflash-team/ezbluekernel/issues/2), created December 1, 2026, reports addon RTS-loading freezes/audio corruption with FW3 and both K1.02/K1.01 on a GBA, using a 64 GB MBR/exFAT card with 32 KiB clusters. Kernel rollback left FW3 installed. The issue was open with zero comments when inspected. Hosting a user report in the manufacturer repository is not a manufacturer-confirmed diagnosis.

Robert1991 is the later community patch maintainer; this issue and his Reddit/project reports must not be counted as independent users. The patch's qualified SD/addon test scope does not resolve all NOR/sleep paths. Separately, [mr-buta's June 29 report](https://gbatemp.net/threads/ez-flash-omega-de-edition-b-ezode-b-load-state-white-screen.682800/) describes addon RTS white-screen/freeze behavior in Mega Man Zero without identifying installed firmware/kernel. That earlier unversioned report cannot be assigned to FW3 from the later issue alone. Neither report proves a universal cause, a firmware downgrade procedure or a general filesystem defect.
