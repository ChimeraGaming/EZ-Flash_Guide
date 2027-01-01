<a id="16600"></a>
# [16600] EZ-Flash II Writer by tinaut1986

[Return to Index](../../README.md#0000) | [Community Directory](README.md) | [EZ-Flash II](../../Models/GBA/2003_EZ-Flash_II.md) | [Legacy software history](../../Models/GBA/Kernel_Updates/2001_EZ-Flash_Advance.md)

Applicable hardware: EZ-Flash II with its compatible AN2131-based EZ-Writer. General review 2026-12-29; compatibility/restore follow-up 2026-12-30; additional release and original-issue review 2027-01-01. This is an unofficial replacement application, writer firmware and GBA menu. It is not an EZ-FLASH manufacturer release.

[EZ-Flash II USB Flasher by YoshKoz](EZFlash_II_USB_Flasher.md) is a different project using vendor writer firmware. Its hardware reports, write limits and Goomba extraction are documented separately.

[16601 Identity and maintenance](#16601) | [16602 Compatibility](#16602) | [16603 Features and save layout](#16603) | [16604 Install, test and restore](#16604) | [16605 Evidence and limits](#16605)

<a id="16601"></a>
## [16601] Original project and release record

| Field | Record |
| --- | --- |
| Author/source | [tinaut1986/ezflash2-writer](https://github.com/tinaut1986/ezflash2-writer) |
| Reviewed release | [v0.7.9](https://github.com/tinaut1986/ezflash2-writer/releases/tag/v0.7.9), published 2026-12-26 09:37 UTC |
| Separate beta | [v0.7.10](https://github.com/tinaut1986/ezflash2-writer/releases/tag/v0.7.10), published 2026-12-31 23:26:38 UTC; explicitly a prerelease from an unmerged release branch |
| Original purpose | Modern replacement for EZClient using the existing II USB writer; source credits J. Panczyk's Free EZ Tool for protocol research |
| Components changed | PC application, RAM-loaded open EZ-Writer firmware, and optionally the cart's original EZLoader/GBA menu |
| Current instructions/downloads | Original [README](https://github.com/tinaut1986/ezflash2-writer/blob/main/README.md) and [release directory](https://github.com/tinaut1986/ezflash2-writer/releases) |
| Maintenance observed | Recent release and original source available on review date; this observation does not guarantee continued support |

The project uses its own firmware for the AN2131-based USB writer. Its README says the original EZClient firmware can be selected in Advanced settings if the user has a copy. This does not make EZClient's historical unsigned driver a requirement for the modern application.

<a id="16602"></a>
## [16602] Exact compatibility and test boundaries

| Target | Original developer's stated qualification |
| --- | --- |
| AMD-type chip pair, 256 Mbit PowerStar | Physically tested by author |
| AMD-type pair, 512 Mbit / 1 Gbit | App capacity detection and full-capacity backup are documented; physical hardware remains untested. The custom GBA menu sees only the first 32 MiB, so a longer list requires the original EZLoader |
| Intel, Sharp, ST and AMD 128M+2M | Untested hardware; erase/write/readback compared with EZClient in a simulator |
| EON | Untested and explicitly least certain; only command sequences compared |
| EZ-Link | Unsupported |
| EZ-Flash I, III, IV, 3-in-1, Omega, Junior | No compatibility inferred from the project name or shared historical client |
| Windows 10/11 x64 | Build physically tested with writer by author |
| Linux x86-64 | Main README still has its earlier untested label. The separate 0.7.10 beta has an author-reported read-only Kubuntu test; another owner's Arch Linux cartridge reads still fail. See the scoped reports below |
| macOS Apple Silicon / Intel | README still says not author-tested with writer; v0.7.9 release separately records one user's successful cartridge read, not full write/save qualification |

The project's simulator checks are valuable implementation evidence, but do not qualify an untested physical board. Before a first write to an untested cart, v0.7.9 warns and requires a successful full backup. The author says a failed write can lose games and saves; this guide has not tested its recovery routines.

The author's [December 3 capacity clarification](https://github.com/tinaut1986/ezflash2-writer/issues/13#issuecomment-7393827650) distinguishes the PC application from its custom GBA menu: the app detects 256 Mbit, 512 Mbit or 1 Gbit and backs up the whole detected cartridge, while the menu's first-32-MiB limit remains. That is documented software behavior, not a successful physical 512-Mbit/1-Gbit backup or write test. The same comment explicitly leaves those larger boards untested.

The [0.7.10 beta notes](https://github.com/tinaut1986/ezflash2-writer/releases/tag/v0.7.10) address a misleading permission message, a writer left busy after a failed read, and one retry of an incomplete read. In [issue 15](https://github.com/tinaut1986/ezflash2-writer/issues/15#issuecomment-8267990576), the author reports successfully **reading only** with his writer and an EZ-Flash II on Kubuntu. The underlying incomplete-read fault was not reproduced there. This later, version-specific report is narrower than full Linux write/save qualification and does not silently replace the main README's older platform statement.

The [independent Arch Linux reporter](https://github.com/tinaut1986/ezflash2-writer/issues/15#issuecomment-8287912661) still reports failed reads with 0.7.10 and a 256 Mb EZ-Cart, including after contact cleaning, while saying the existing compilation works in a GBA. The report has no identified PCB or complete fitted-part inventory. Diagnostic contact warnings alone do not establish a damaged pin, a universally incompatible cartridge, or a successful repair.

<a id="16603"></a>
## [16603] Features, memory and saves

The README documents game-list reads, ROM import/export, per-game `.sav` import/export, full SRAM export, cartridge backups, clock adjustment, game ordering, renaming, replacement and compaction. FLASH/EEPROM save libraries are patched to battery SRAM; `EEPROM_V111` is explicitly unsupported. Optional IPS/UPS/BPS patches and optional PC artwork/database downloads are separate features. PC artwork is not an original EZLoader thumbnail feature.

The custom GBA menu has light/dark themes, six languages, sorting and date/time settings. Its persistent settings reserve the final 4 KiB of a 256 KiB SRAM configuration, leaving 252 KiB for saves; settings are not retained if saves already occupy that area. These figures describe the documented 256 Mbit test configuration. They must not be used as an SRAM specification for every historical II board.

The app stores snapshots of changed blocks and SRAM before modifications, verifies writes by reading them back, and keeps the last ten snapshots by default. Optional full backup before every change is a separate setting. The README describes the tested configuration's full backup as 32 MiB of cartridge data (written as 32 MB in the source) plus 256 KiB of saves, read twice and compared. These figures describe the 256-Mbit configuration; the author's capacity clarification says the application backs up the whole detected larger cartridge. Read the detected size and backup result rather than forcing the test configuration onto a larger board. Larger physical backup/write qualification remains open.

Original retail GBA cartridge dumping/save support is also documented, including SRAM, EEPROM and supported FLASH; Atmel FLASH saves are excluded. Developer tests name Super Mario Advance and Golden Sun. That is a limited test record, not all-retail compatibility. No native GB/GBC execution is provided by this GBA cartridge.

<a id="16604"></a>
## [16604] Installation, controlled test and restoration

1. Identify the cartridge, capacity, chip family and writer. Export readable normal saves and preserve the existing cartridge compilation with a known working method before changing the loader.
2. Read the exact release notes and compatibility table. Obtain the installer or portable package from the author's release page.
3. Follow the platform-specific original instructions. Windows uses WinUSB for writer identities `0547:2131` and `0548:1005`; the installer offers driver installation. Linux uses the provided udev rule. macOS packages are unsigned. Driver changes affect the writer's PC software compatibility.
4. Connect the writer and confirm stable detection. Read the cartridge first. Preserve the original EZLoader copy and full backup outside the application folder before a first write.
5. Review the proposed changes. In the reviewed version, on-screen edits remain pending until **Save to cart**. Do not disconnect or remove the cartridge while writing or verifying.
6. Use an expendable program for the first game/save export-import cycle. Keep important original saves untouched until the restored save works on hardware.
7. If reverting, use the project's documented original-loader/firmware choices and the saved original compilation. A snapshot restores its recorded blocks; it is not a substitute for an independently retained full backup. Do not combine a snapshot from a different cartridge or assumed capacity.

Default snapshots/backups go to `Documents/EZFlash2Writer`, configurable in settings. The portable Windows build keeps settings, data and default backups beside the app. Preserve these directories before moving/replacing the portable build. The README advises extracting updates into a new directory and moving retained data instead of overwriting old `_internal` files.

The original source explains interrupted-write detection and offers snapshot restoration on the next read. Treat that as a project recovery feature with the stated board limits, not an unconditional unbrick guarantee. If detection or contact tests fail, stop before writing and follow the developer's diagnostics.

In [issue 8's December 3 reply](https://github.com/tinaut1986/ezflash2-writer/issues/8#issuecomment-7384810956), the author reports testing **full-backup restoration on the real cartridge**. The README's physical test record identifies only the 256-Mbit PowerStar. This is an author-scoped restore report; independently repeated tests and larger-board restoration remain unverified. Reloading RAM-resident writer firmware after disconnection does not itself undo cartridge game/save writes; those require the appropriate retained backup or snapshot.

The author's [January 1 issue 16](https://github.com/tinaut1986/ezflash2-writer/issues/16) separately relays a contributor's cartridge that stopped being detected and also stopped working in a GBA. Earlier 0.7.7 recognition and the 0.7.8 write-related fix are not a confirmed successful write or recovery for that unit. The author was awaiting logs and explicitly had not ruled out an application problem. The original Discord exchange was not inspected; the cartridge model, cause and outcome remain unresolved. This is a reason to preserve backups and investigate the actual unit, not a diagnosis of every EZ-Flash II or a proven software-caused failure.

<a id="16605"></a>
## [16605] Evidence and unresolved limits

Primary project evidence: [README and compatibility table](https://github.com/tinaut1986/ezflash2-writer), [v0.7.9 notes](https://github.com/tinaut1986/ezflash2-writer/releases/tag/v0.7.9), [protocol notes](https://github.com/tinaut1986/ezflash2-writer/blob/main/docs/protocol.md) and [EZLoader notes](https://github.com/tinaut1986/ezflash2-writer/blob/main/docs/ezloader-notes.md). The December 30 follow-up read the current README (blob `d32b8a05f780fb591982f9f8ec3b42863faa669b`), latest release metadata and the original author's capacity/restore replies. Version 0.7.9 remained the latest observed release; the host-platform test limits above were unchanged. Earlier source review was December 29. No executable was installed or run, no driver changed and no cartridge tested for this guide.

The January 1 follow-up read the current README, stable-release metadata, the exact 0.7.10 prerelease metadata/notes, issue 15 and all three current comments, and issue 16's original author body. Version 0.7.9 remains the latest stable release observed; 0.7.10 is a separate beta. Release-asset sizes and publisher digests are metadata only: no installer, AppImage, firmware or diagnostic was acquired or run. The later Kubuntu reading report does not establish successful Arch Linux operation, writes, every writer revision or a durable hardware repair.

Open questions include complete non-256-Mbit physical qualification, large-capacity menu handling, independently repeated restore tests, Linux writer qualification and exact compatibility with each writer revision. The project's explicit untested labels remain in force even where an algorithm matches EZClient in simulation.
