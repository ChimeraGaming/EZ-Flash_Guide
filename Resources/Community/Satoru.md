<a id="1580"></a>
# [1580] Satoru: GB and GBC emulation on GBA

[Return to Index](../../README.md#0000) | [Community Directory](README.md) | [Related: DSSMM](DSSMM.md) | [Save reference](../../Docs/Save.md)

Original developer: **Excalica**. [Project source and instructions](https://github.com/Excalica/Satoru), [release history](https://github.com/Excalica/Satoru/releases), [project website](https://satoru-emu.org/). Reviewed 2026-12-30. Version 2.0a was published during this audit; the original 2.0 save/license review remains pinned below. The information below is developer documented; this guide has not run the emulator or tested a cartridge.

[1581 Submitted example and versions](#1581) | [1582 Exact builds](#1582) | [1583 Setup and controls](#1583) | [1584 Saving and migration](#1584) | [1585 Compatibility and evidence](#1585) | [1586 Credits and references](#1586)

<a id="1581"></a>
## [1581] The submitted community example

The [user-submitted Reddit comment](https://www.reddit.com/r/EzFlash/comments/1ytd7xv/comment/19uq66iyqhl50/?context=1&screen_view_count=4) is in Excalica's Satoru v1.26 XMas announcement. The comment points to **DSSMM** and describes its bundled Satoru **1.20**, with a later integration planned. That establishes the connection between the projects; it does not establish that DSSMM already contains every subsequent standalone release.

| Item | Dated evidence | Interpretation |
| --- | --- | --- |
| Satoru 1.20 | [Original release](https://github.com/Excalica/Satoru/releases/tag/v1.20), 2026-12-21 | Version named in the submitted comment's DSSMM recommendation |
| Satoru 1.26 XMas | [Original release](https://github.com/Excalica/Satoru/releases/tag/v1.26XMas), 2026-12-25 | Version announced by the parent Reddit post; uses Multi-Patcher 1.61 |
| Satoru 2.0 | [Original release](https://github.com/Excalica/Satoru/releases/tag/v2.0), 2026-12-28 | Previous standalone release; uses Multi-Patcher 2.0 |
| Satoru 2.0a | [Original release](https://github.com/Excalica/Satoru/releases/tag/v2.0a), published 2026-12-30T03:12:10Z | Latest standalone release observed on December 30; uses Multi-Patcher 2.0a |
| DSSMM integration | [Inspected release notes and asset dates](DSSMM.md#1529) identify modified 1.20; current assets created December 23 | Separate author integration claim; payload contents were not independently inspected in this follow-up |

An earlier research pass could not retrieve the Reddit comment. Reading the public page through the browser resolved its identity. The stable directory entry [1517](README.md#1517) now points here instead of retaining an unsupported Unknown label.

<a id="1582"></a>
## [1582] Choose the exact emulator build

Satoru is a **GBA program that emulates GB/GBC**. It does not turn an Omega into a native GB cartridge or provide a Junior kernel. Its Goomba-family ancestry includes Goomba, Goomba Color, Jagoomba Color and MiGoomba.

| Release 2.0a file | Developer's intended target | Guide qualification |
| --- | --- | --- |
| `satoru_v2.0a.gba` | General GBA flashcart build | Use the cartridge's normal GBA launch/save workflow; universal hardware qualification was not independently established |
| `satoru_v2.0a_ezo.gba` | EZ-FLASH Omega | Omega-specific emulator build; not `ezkernel.bin` and not an Omega firmware update |
| `satoru_v2.0a_ezode.gba` | EZ-FLASH Omega Definitive Edition, including cartridge rumble | Developer names DE; do not infer qualification for the separate blue DE B or Air from a similar name |
| Multi-Patcher 2.0a | Windows, Linux x64/ARM64, macOS Intel/ARM packages | Builds compilations, applies supported speed translations and manages compatible saves; match emulator and patcher versions |

The release also has EverDrive, batteryless-cart, rumble-GPIO and SuperChis builds. Their hardware assumptions are separate from EZ-FLASH compatibility. In particular, the EverDrive Pro tilt build is explicitly experimental and hardware-untested; it is not an EZ-FLASH tilt feature.

<a id="1583"></a>
## [1583] Setup and controls

1. Back up the cartridge's complete card and existing emulator saves. Finish any pending cartridge-to-card save backup first.
2. Download the exact build and matching Multi-Patcher from the original release. For 2.0a use Multi-Patcher 2.0a; retain 2.0 for emulator 2.0 and 1.61 for 1.26 XMas. The developer lists 1.51 for 1.20 and older.
3. Use the patcher's Create ROM or folder workflow with your own GB/GBC files. It produces a GBA executable. Its optional translator converts selected hot code paths for GBA; it is not a language-translation patch or a promise of perfect emulation. Version 2.0a gives translated outputs a `-tl` suffix, such as `Game-tl.gba`; preserve the matching `Game-tl.sav` name when transferring an existing save. Keep the original pair backed up.
4. Copy the generated `.gba` to the card and launch using the identified cartridge's GBA procedure. An emulator embedded as a custom-kernel plugin can have a different setup path from this standalone executable.
5. Test one disposable save and restart before moving important progress. Preserve the original save even after the conversion appears successful.

The documented menu shortcut is **L+R**. Display modes include original-size and several enlarged modes. Optional state shortcuts are **R+Select** to save and **R+Start** to load, when enabled. States are separate from in-game saves and consume space in the emulator's save container. See the developer's current control list before changing shortcuts or combining them with kernel addons.

<a id="1584"></a>
## [1584] Saving has two separate stages

First the emulated game must reach Satoru's GBA save storage. Then the physical cartridge must preserve that storage in its own way. Seeing an emulator save message does not establish that the microSD already contains the final data.

**Satoru 2.0, with the same saving model documented for 2.0a:** the developer documents direct saves where space allows, with compressed autosaves for other combinations of game RAM, states and cartridge SRAM size. A 32 KiB GB save can be direct with sufficient room in a 64 KiB GBA container, but states and other saves reduce that room. The current instructions use roughly 28 KiB of occupied space as the transition; this is a container rule, not the cartridge's total physical memory specification.

After the game finishes saving, open Satoru's **L+R menu** once before ending the session, and check the game's entry in the release's [Save_Times.txt](https://github.com/Excalica/Satoru/blob/master/docs/Save_Times.txt). Some titles continuously access save RAM and need additional time and a second menu visit. Disabling Autosave also changes which games require the menu. The developer records cases approaching thirty seconds or longer; a universal five-second emulator rule would be misleading.

The pinned Satoru 2.0 README and matching 2.0a instructions separately instruct **Omega DE users to wait another ten seconds**. This is Satoru-specific author guidance. It does not replace the DE's subsequent menu-entry backup to `SAVER/`, or establish a general ten-second requirement for every native DE game. Original Omega still needs its documented SD-write delay. [Cartridge save handling](../../Docs/Save.md#0702) explains the physical layer and pending-save hazards before card removal or restoration.

**Updating 2.0 to 2.0a:** the author says existing saves and states remain compatible. Back up the complete GBA `.sav` first, keep the new executable paired with its existing save basename, and rebuild speed-translated outputs with Multi-Patcher 2.0a to receive the new fixes. Previously built files retain their previous emulator code. If a rebuilt output gains `-tl`, the matching save must use that basename too. This is developer documentation, not a conversion or restore test performed by this guide. [Version 2.0a notes](https://github.com/Excalica/Satoru/releases/tag/v2.0a).

**Migration:** version 1.11 changed the key that identifies each game's save. The developer warns that returning to 1.1 or earlier after migration makes those older versions unable to locate the new saves. Back up the original GBA `.sav` before the first updated launch. Where two games previously shared a key, migration cannot invent separate progress for both. Use the current Multi-Patcher's save tools or the documented `tools/satorusave.py` import/export commands; conversion tools older than 1.4 do not understand the newer keys.

Keep GB raw saves, the GBA emulator container, emulator states and cartridge backups labeled separately. Japanese Pokémon Crystal's 64 KiB RAM mode requires a suitable 64 KiB container dedicated to that game, without states. The developer reports unrepaired save failures for Game Boy Wars 3 and profile damage in Chou Gals!; the menu is not a remedy for those known incompatibilities.

<a id="1585"></a>
## [1585] Compatibility and performance evidence

The developer provides a [game compatibility database](https://satoru-emu.org/games/), a [translator explanation](https://satoru-emu.org/translator/), release-specific known bugs, and measured save timing. Version 2.0 lists **440** translator-supported games; the older XMas announcement's **445** refers to that release. These figures are author-maintained inventories, not independent verification by this guide.

Version 2.0a reports three fixes: crashes involving in-frame palette changes, incorrect graphics after loading some states, and startup hangs associated with an existing save and memory left by the cartridge menu. The author says the other 2.0 behavior remains unchanged; this guide has not reproduced those fixes. The same release attaches `superfw-0.24-satoru-edition-chis.fw` for **SuperChis (ChisCart) only**, with brief author hardware testing. That separate firmware asset does not qualify an EZ-FLASH or SuperFW-EZ4 update.

Rendering trades timing and pixel accuracy for speed on GBA hardware. Enlarging the picture, special mappers, individual games and save-memory pressure can change behavior. Do not summarize the project as universally full-speed, cycle accurate, or compatible with every GB/GBC title. RTC support, cheats and rumble also depend on the selected build and emulated game. GBA cable support does not by itself provide an emulated GB link cable.

This review read the original README, release notes and release metadata. It did not execute downloads, recreate the author's game collection, repeat benchmarks, or test Air/BLUE compatibility. Installation through DSSMM remains subject to [that port's qualification](DSSMM.md#1529).

<a id="1586"></a>
## [1586] Credits, licenses and reproducible references

Do not describe the whole inherited codebase as uniformly GPL. The current README distinguishes Excalica's changes under GPL-2.0-or-later, inherited Goomba-family code without a granted project-wide license, separate flash code, miniLZO, and the Libretro-derived cheat database under CC BY-SA 4.0. Preserve the original component notices when building or distributing anything. Repository metadata alone does not resolve image or inherited-code rights.

- [README at the reviewed commit](https://github.com/Excalica/Satoru/blob/288928bc5d1283784d900fc943883be28d566bff/README.md): builds, controls, saving, compatibility, credits and license qualifications. README blob SHA: `b2321f4262769f9224b0147e7e9766cf9752806e`.
- [Release notes](https://github.com/Excalica/Satoru/blob/master/RELEASE_NOTES.md): dated changes and migration history.
- [Version 2.0 release](https://github.com/Excalica/Satoru/releases/tag/v2.0): original release assets and date.
- [Version 2.0a release](https://github.com/Excalica/Satoru/releases/tag/v2.0a) and [matching README at its tag commit](https://github.com/Excalica/Satoru/blob/d8bdf57ebc8e83190527213191dbe62497405194/README.md): matching patcher, `-tl` names, attributed fixes and save/state continuity. README blob SHA: `bbb6f0a72d5ea686c02d286b7a49feba77cc5c77`. GitHub release metadata and documentation were read; no release payload was downloaded or run.
- [User-submitted comment](https://www.reddit.com/r/EzFlash/comments/1ytd7xv/comment/19uq66iyqhl50/?context=1&screen_view_count=4): relationship to DSSMM, viewed as a public page on 2026-12-29.

Seven original interface PNGs from that pinned README were inspected unchanged on December 30. The [Create ROM](https://raw.githubusercontent.com/Excalica/Satoru/288928bc5d1283784d900fc943883be28d566bff/docs/multipatcher_build.png), [folder](https://raw.githubusercontent.com/Excalica/Satoru/288928bc5d1283784d900fc943883be28d566bff/docs/multipatcher_folder.png), [patch](https://raw.githubusercontent.com/Excalica/Satoru/288928bc5d1283784d900fc943883be28d566bff/docs/multipatcher_patch.png) and [saves](https://raw.githubusercontent.com/Excalica/Satoru/288928bc5d1283784d900fc943883be28d566bff/docs/multipatcher_saves.png) views make the tool workflows easier to identify. A pictured folder count is an example, and pictured checkboxes do not establish untouched defaults. The images reference Satoru 2.0 without independently displaying a separate patcher build version.

The [community image-source entries](../Images/Source_Index.md#16801) also identify the display-menu, eleven-design and five-language composites, with exact hashes, dimensions, credits and limits. These are developer illustrations, not this guide's runtime tests. Image-specific redistribution permission remains unestablished, so the original views remain source links.
