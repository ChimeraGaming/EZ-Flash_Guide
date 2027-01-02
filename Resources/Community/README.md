<a id="1510"></a>
# [1510] Unofficial community projects

[Return to Index](../../README.md#0000) | [Previous Section: Sources](../README.md) | [Next Section: Simple kernels](Simple.md) | [Related Guides: Tools](../../Docs/Recommended_Tools.md)

Applicable models: the exact hardware listed for each project. Initial directory review: 2026-12-29; cross-page freshness follow-up: 2026-12-30. Individual remote-source checks retain their recorded dates.

This directory gives community kernels, utilities, research and preservation projects a permanent home in the guide. Follow the original developer's documentation and release page. Entries identify project claims and test limits; inclusion does not imply manufacturer endorsement or hardware testing by this guide.

[1511 Evidence](#1511) | [1512 Choose by cartridge](#1512) | [1513 Kernel directory](#1513) | [1514 Companion tools](#1514) | [1515 Historical and hardware research](#1515) | [1516 Back up, install and revert](#1516) | [1517 Submitted example: Satoru](#1517) | [1518 Add a project](#1518) | [1519 Sources and maintenance](#1519)

<a id="1511"></a>
## [1511] Evidence and maintenance labels

Original developers are primary sources for their own project's features, requirements and release status. A community author's documented feature is not an official EZ-FLASH stock feature. A developer's hardware test remains that developer's test; emulator output is not physical cartridge qualification.

| Label used here | Meaning |
| --- | --- |
| Developer documented | Original project source/readme/release explains the claim |
| Developer tested | Original developer records a test and its scope; independently repeated testing may still be absent |
| Community Reported | Other users report behavior without an authoritative complete test matrix |
| Experimental / hardware unverified | Project explicitly lacks physical qualification for the stated build or hardware |
| Historical | Useful dated release or instructions; current maintenance is not assumed |
| Unverified submission | Project identity, author or original source could not yet be established |

Maintenance observations are dated. A repository not marked archived is not a promise of support. Conversely, old software can remain useful even without a recent commit. A release's original date is recorded separately from archive-upload dates.

<a id="1512"></a>
## [1512] Choose by cartridge

| Exact hardware | Community starting points | Important boundary |
| --- | --- | --- |
| Original Omega | [SimpleLight](Simple.md#1521), [DS Style](DS_Style.md#1525), slot. advance | Original-Omega build only; DSSMM's original-Omega port is separately experimental |
| Original Omega DE Rev A/B | [SimpleDE](Simple.md#1522), [DS Style](DS_Style.md#1525), [DSSMM DE](DSSMM.md#1529), [ZaindORp](ZaindORp.md), slot. advance | These are the original DE revisions, not blue `EZODE-B` |
| Original Omega DE Rev B / LX16 / firmware 7 | [Torii](Torii.md) | Author-tested combination only; Rev A has a black-screen report and current hold-off notice; blue DE B is unsupported |
| Separate Omega DE B / BLUE | [Separate DS Style BLUE port](DS_Style.md#1525), [DSSMM BLUE](DSSMM.md#1529), [Robert1991 RTS patch](BLUE_RTS_Fix.md) | The BLUE launcher ports remain experimental; the RTS patch has a narrow author-tested SD/addon path. Original Omega/DE DS Style and SimpleDE binaries are not BLUE builds |
| Air | [TheMechanix's Air Kernel Fix](Air_Kernel_Fix.md#17301), [Oxygen beta](Oxygen.md), [DSSMM Air](DSSMM.md#1529) | Air Kernel Fix requires FW5/K1.06; its documented claims lack an independent hardware/rollback matrix. Oxygen reports one FW3/K1.04 unit; its FW5/K1.06 build is untested and stock rollback requires its own Prepare handoff. DSSMM Air remains a separate experimental image |
| Junior | [ezgb mods, SGB Enabler and daid research](Junior.md) | Reviewed ezgb mods use the 1.06 baseline; compatibility with public stock 1.07/FW7 remains unqualified. Kernel-file replacement and flashed firmware are different operations |
| Standard IV miniSD/microSD | [SuperFW-EZ4](Tools_and_Legacy.md#1538), [EZ4 skin/research project](Tools_and_Legacy.md#1539) | SuperFW-EZ4 is a separate custom workflow; its 16 MiB ceiling differs from stock NOR use |
| Reform / IV Lite family | [EZ4 skin/research material](Tools_and_Legacy.md#1539) | SuperFW-EZ4's Reform/Lite support is explicitly untested; do not infer compatibility from shared stock software |
| 3-in-1 / supported IV Lite Deluxe configurations | [Historical GBA ExpLoader](#1515) | Host Slot-1 software and exact expansion revision determine support |
| EZ-Flash II, especially AMD-pair 256 Mbit PowerStar | [EZ-Flash II Writer](EZFlash_II_Writer.md) | Modern application, open writer firmware and optional menu; other physical boards remain untested |
| EZ-Flash II / project's documented AN2131-based USB writer | [EZ-Flash II USB Flasher](EZFlash_II_USB_Flasher.md) | Separate YoshKoz utility using vendor writer firmware; experimental writes, unqualified writer revisions and an unresolved original-Writer-I macOS report |
| I/III, V/V Plus/Vi and Parallel | Original client/loader history and [model pages](../../Models/README.md) | No universal replacement is inferred from the II project |

<a id="1513"></a>
## [1513] Kernel and launcher directory

| Project and original author | Base and role | Review observation |
| --- | --- | --- |
| [SimpleLight / SimpleDE, Sterophonick](Simple.md) | Official Omega/DE source plus Simple interface and PogoShell integration | Original repositories reviewed; latest observed commits 2026-03-19; separate hardware targets |
| [DS Style, FrankieT19](DS_Style.md) | Model-specific official source and Simple lineage; replacement launcher | v8.2 for original Omega/DE; a separate experimental BLUE Test 7 project has its own installation, save paths and rollback limits |
| [slot. advance, FrankieT19](DS_Style.md#1526) | slot. interface adapted through DS Style | v1.4.1 documented for Omega/original DE; no blue DE B support |
| [DSSMM, Merkin / voluptuary](DSSMM.md) | DS Style/Simple/official-source derivative | v8.5.0 tags first published December 10; current kernel assets created December 23; exact model qualifications apply |
| [ezgb, lukesau](Junior.md#1533) | Junior software research and custom kernels/optional firmware | Kernel 1.06 mod 1.4 released 2026-12-30; no new firmware. Optional FW6 mod 1.2 remains in the separate 1.3 release |
| [SGB Enabler, nitro2k01](Junior.md#1534) | Historical Junior 1.04e kernel modification | Original 2021 beta instructions reviewed; does not update FPGA firmware |
| [SuperFW-EZ4, kaleb112494](Tools_and_Legacy.md#1538) | Unofficial port of David Guillen Fandos's SuperFW | beta 1.2 dated 2026-12-27; non-flashing Launcher available; board/feature test limits apply |
| [BLUE RTS loading patch, Robert1991](BLUE_RTS_Fix.md) | Manufacturer BLUE K1.02/FW3 fork with a specific state-loading patch | `k1.02-fw3-rts1`, December 4, 2026; author-tested SD/addon path, unresolved NOR/sleep cases |
| [ZaindORp enhanced original-DE kernel](ZaindORp.md) | Original-DE stock-layout derivative; optional backup, NOR and theme features | `Stable_v8_k1.06`, June 14, 2026; BLUE excluded, exact backup/theme wording and return from its optional NOR layout remain qualified |
| [Torii, Erik Båvenstrand](Torii.md) | Original DE 1.06 derivative with its own library, save slots, backups and artwork | v1.0.0 published November 15, 2026; later compatibility warnings distinguish original Rev A, Rev B and blue DE B |
| [Oxygen, CouchCoOpRedux](Oxygen.md) | Separate Air custom kernel/menu using model-specific stock components | beta-1 prerelease published December 6, 2026; exact firmware build, pending-save handling and Prepare requirements apply |
| [Air Kernel Fix, TheMechanix](Air_Kernel_Fix.md) | Air replacement kernel documented for an existing FW5/K1.06 baseline | Pinned December 6, 2026 README describes separate save extensions; forum-ZIP/source correspondence, hardware matrix and stock-return handoff remain unqualified |

Profiles contain original source and release links. This repository does not rehost their binaries.

<a id="1514"></a>
## [1514] Artwork, saves and cheat companions

| Project | Author / original source | Purpose and compatibility |
| --- | --- | --- |
| DS Style Manager | [FrankieT19's browser tool](https://frankiet19.github.io/omega-de-ds-style-kernel/manager/) | Guided DS Style setup, preferences, artwork and style management; select the exact cartridge |
| DS Style Customiser | [FrankieT19 source and releases](https://github.com/FrankieT19/ds-style-customiser) | Windows theme/build tool for separate Omega/original-DE projects |
| DS Style Thumbnail Scraper | [FrankieT19 source and releases](https://github.com/FrankieT19/ds-style-thumbnail-scraper) | Title/box/custom artwork for DS Style; formats exceed stock-kernel assumptions |
| DS Style Card Companion | [Merkin / voluptuary source and releases](https://github.com/voluptuary/dsscc) | DSSMM companion; v2.1.2 dated 2026-12-20. Goomba conversion does not preserve RTC data; see [format limits](DSSMM.md#1530) |
| update_ezflash_cheats | [Jer-IRL source](https://github.com/jer-irl/update_ezflash_cheats) | Python conversion/merge of supported Libretro GBA cheats into an Omega-line library |
| Goomba Save Manager / goombasav | [libertyernie source](https://github.com/libertyernie/goombasav) | Extract/replace supported compressed emulator save data, not arbitrary save repair |
| Save File Converter | [Euan Forrester source](https://github.com/euan-forrester/save-file-converter) | Listed save/container conversions in a browser; select the actual source and destination format |
| Satoru / Satoru-Multi-Patcher | [Excalica's emulator and builder](Satoru.md) | GB/GBC emulation on GBA; exact Omega/DE builds, matched patcher versions, container migration and game-specific save timing |
| EZ Omega Thumbmaker | [Axel-MaV's original thread attachment](https://gbatemp.net/threads/creating-your-own-thumbnails-for-the-ez-flash-omega-firmware.510210/) | Historical stock thumbnail converter; method documented by Drumaster, with kuwanger and EZ-Flash2 credited |

See [tool profiles](Tools_and_Legacy.md#1537), [save workflows](../../Docs/Save.md), [cheat conversion](../../Tutorials/Cheats.md) and [stock thumbnail format](../../Tutorials/Creating_Thumbnails.md). A custom artwork tool does not make an unsupported emulator or file type launch.

<a id="1515"></a>
## [1515] Hardware research and historical utilities

| Project | Scope | Evidence boundary |
| --- | --- | --- |
| [daid/ezflashjr](https://github.com/daid/ezflashjr) | Junior board photographs, register/protocol notes, stage1 and release-preservation records | Original research with contributors including nitro2k01; protocol document explicitly notes possible mistakes |
| [pejal-git/ez4-kernel](https://github.com/pejal-git/ez4-kernel) | Standard IV/Reform hardware, skinning, build and kernel-documentation workflows | Community documentation; not proof every Lite variant accepts a modern kernel |
| [GBA ExpLoader, Rudolph / maintained ApacheThunder fork](GBA_ExpLoader.md) | Slot-1 `.nds` controller for supported Slot-2 hardware | Original 0.58b's tentative 32 MB Plus support differs from the maintained fork's later NOR support; preserve exact version and tester limits |
| [EZ4Patcher, HiddenRambler](EZ4Patcher.md) | Historical EZ4Client-style PC save patcher requiring original `EZ4Patch.dll` | No reset or cheat patching; use empty working output because published source can overwrite saves |
| [EZ-Flash II Writer, tinaut1986](EZFlash_II_Writer.md) | Modern II PC application, RAM-loaded writer firmware and optional GBA menu | v0.7.9 dated 2026-12-26; exact chip, capacity and platform test limits apply |
| [EZ-Flash II USB Flasher, YoshKoz](EZFlash_II_USB_Flasher.md) | Separate modern USB backup/write application using vendor writer firmware | v0.2.1 dated 2026-09-28; real Goomba save extraction untested in that release; do not equate its writer terminology with physical Writer2/Writer3 |
| [Original EZ3Manager source](https://github.com/ez-flash/ez3manage) | III client implementation and historical resources | Manufacturer-origin source belongs in the [official/history directory](../../Docs/Firmware.md); community analysis of it must keep that origin clear |

For early products, retaining an original developer or contemporary source is more useful than adding an untraceable modern reupload. A historical utility entry does not establish compatibility with every current OS, host loader or cartridge revision.

<a id="1516"></a>
## [1516] Back up, install and revert

1. Identify the exact cartridge, hardware revision, installed kernel and low-level firmware. Check the project's supported targets and required stock base.
2. Finish the current cartridge's pending save backup. For linker-based I/II/III, export through the matching writer/client/manager and preserve the relevant save/state data. For removable-card products, copy the full card, current kernel and all save/state directories to two external locations.
3. Save the project's exact release notes with the version you choose. Use the original author's release/download page and compare any supplied integrity information.
4. Distinguish a card-loaded menu file, a non-flashing launcher and an update that writes internal cartridge memory. Read the separate instructions for the selected method.
5. Keep the existing card intact where a spare card can be used. Match the required directory layout; changing software can change save locations and formats.
6. Test one expendable program and save cycle before transferring an important library. Preserve the original save even after the new copy appears to work.
7. To revert a kernel file, restore the previous file and its expected save layout. To revert a flashed kernel, use the exact model's documented stock update process. A low-level firmware change is not undone merely by restoring a menu file.
8. Report problems to the project responsible for the custom build, with exact versions and a reproducible example. A port's maintainer may be different from the upstream author.

Developer rollback claims apply to their stated hardware and procedure. No universal unbrick guarantee is made here. [Save restoration](../../Docs/Save.md#0704) explains pending internal data that can overwrite an imported file. [Firmware reference](../../Docs/Firmware.md) separates manufacturer packages from these community projects.

<a id="1517"></a>
## [1517] User-submitted example: Satoru and DSSMM

| Field | Recorded information |
| --- | --- |
| Submitted source | [User-provided r/EzFlash comment](https://www.reddit.com/r/EzFlash/comments/1ytd7xv/comment/19uq66iyqhl50/?context=1&screen_view_count=4) |
| Project name and author | Satoru by Excalica; the comment links DSSMM by Merkin / voluptuary |
| Exact compatible hardware | GBA-hosted emulator with general and Omega/DE-specific standalone builds; DSSMM ports have their own hardware qualifications |
| Original repository or release page | [Satoru source](https://github.com/Excalica/Satoru), [Satoru releases](https://github.com/Excalica/Satoru/releases), [DSSMM source](https://github.com/voluptuary/dssmm) |
| Review result | Public Reddit page read in the browser after direct/JSON access failed; original repositories and release metadata cross-checked |
| Version distinction | Parent post announces 1.26 XMas; comment and currently inspected DSSMM notes identify its modified 1.20 integration; standalone 2.0 was released on December 28 |
| Guide entry | [Satoru profile: versions, exact builds, setup, saving and licenses](Satoru.md) |
| Last reviewed | 2026-12-29 |

**December 30 follow-up:** [standalone Satoru 2.0a](https://github.com/Excalica/Satoru/releases/tag/v2.0a) was published at **03:12:10 UTC** and requires the matching **Multi-Patcher 2.0a**. The inspected DSSMM v8.5.0 notes still identify modified **1.20**. This later standalone release does not update the December 29 submitted-example observation or establish newer integration inside DSSMM. See the [version table](Satoru.md#1581) and [save/basename migration](Satoru.md#1584).

The original comment's future-integration plan is not evidence that a later version has already shipped inside DSSMM. Check the exact DSSMM release independently of Satoru's standalone releases.

<a id="1518"></a>
## [1518] Add or update a community project

Provide its original author/source, exact model and revision, stock/custom base, purpose, version/date, installation documentation, maintained source/download location, observed maintenance state, test scope, known limits, backup/rollback procedure and review date. Explain whether installation writes internal firmware or only changes files.

Separate a fork's claims from its upstream's. Record when compatibility is merely expected or emulator-tested. Preserve author/component credits and licenses. Link directly to original releases rather than copying firmware mirrors. A screenshot, social post or working download by itself does not verify cartridge compatibility or save safety.

Contribute through the [guide repository](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues). For program bugs, use the original project's issue tracker after checking its reporting instructions.

<a id="1519"></a>
## [1519] Sources and maintenance of this directory

Each profile links to the original source/readme, release notes and relevant test reports. The initial GitHub checks were recorded on 2026-12-29; individual profiles retain their separately dated follow-ups. The December 30 directory review compared the pages with retained original release/README receipts, including Satoru 2.0a and the separate public Junior 1.07/FW7 baseline. It did not repeat every remote-source check. Cached search text disagreed with some current READMEs, notably Junior's newer 1.06-based mod; the dated original repository evidence controls the corresponding installation guidance.

No project binary, artwork pack or private file was installed or downloaded for execution. No cartridge was flashed or physically tested. Maintenance and version observations require rechecking during later updates.

[Simple profiles](Simple.md) | [DS Style profile](DS_Style.md) | [DSSMM profile](DSSMM.md) | [Torii profile](Torii.md) | [Satoru profile](Satoru.md) | [Junior projects](Junior.md) | [Tools and legacy projects](Tools_and_Legacy.md) | [II Writer](EZFlash_II_Writer.md) | [EZ4Patcher](EZ4Patcher.md) | [Return to Index](../../README.md#0000)
