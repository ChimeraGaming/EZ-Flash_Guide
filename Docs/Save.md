<a id="0700"></a>
# [0700] Saves and backups

[Return to Index](../README.md) | [Previous Section](Directory_Structure.md) | [Next Section](Gameplay.md)

Applicable models: all. Related: [save editing](../Tutorials/Editing_Save_Files.md), [RTC](../Troubleshooting/Real_Time_Clock.md), [battery reference](../Models/Batteries.md). Reviewed 2026-12-30.

**Back up the original before changing any save. Never delete the only copy.** A cartridge's pending save, its SD file, an emulator's save, and a save state can contain different progress.

<a id="0701"></a>
## [0701] Understand the three save layers

1. **Game protocol:** the game expects EEPROM, SRAM, or a flash-save device. Game Boy games use their mapper's supported RAM/RTC behavior.
2. **Flashcart working storage:** SRAM, FRAM, or another implementation retains the active game's writes.
3. **Backup file:** the loader copies data to removable storage or a PC. This may occur during play, on a later boot, or through a separate transfer tool.

FRAM is not an original GBA game's save protocol. NOR program storage is not automatically the save medium. A battery's role depends on the circuit, not the product's age.

| Common GBA protocol | Logical data size | File qualification |
| --- | --- | --- |
| EEPROM | 512 bytes or 8 KiB | Loader files may be padded. |
| SRAM | Commonly 32 KiB | Some homebrew/loaders use larger or padded buffers. |
| Flash 512 Kbit | 64 KiB | Verify the game rather than assuming from its title. |
| Flash 1 Mbit | 128 KiB | Requires the full supported data size. |
| Emulator wrapper | Emulator-specific | A Goomba container is not necessarily a raw GB save. |

Sources: [GBATEK](https://problemkaputt.de/gbatek.htm), [Omega loader save-size code](https://github.com/ez-flash/omega-kernel/blob/master/source/ezkernel.c), [Pan Docs cartridge types](https://gbdev.io/pandocs/The_Cartridge_Header.html). A file's length alone does not prove it is valid.

<a id="0702"></a>
## [0702] Model-specific save timing

| Model/family | Active save and backup | Before removing storage or replacing a save |
| --- | --- | --- |
| I / II | Battery-retained save RAM; PC linker/client export | Read the save through the matching client before writing or replacing the battery. |
| III | Pending battery-backed save copied to NAND Saver on next OS startup, then client export | Let the existing OS finish backup; export all relevant slots. Internal NAND/NOR is not an SD filesystem. |
| IV / Reform | Battery-backed SRAM; backup on subsequent loader startup | After an ordinary save, allow the next menu boot to finish its backup. A healthy battery preserves pending data across power-off. |
| 3-in-1 | Battery-backed SRAM; Slot-1 loader manages export | Run the same compatible loader and dump the active save before loading another game. |
| V / V Plus / Vi | Kernel-specific DS handling; original V before 1.72 deferred backup, later software writes directly to SD | Allow writes to finish; complete pending backup on old V software. See the V model sources. |
| Omega | Writes to microSD during gameplay | Count slowly to five after saving before power-off/reset. The reproduced manual gives 2-3 seconds minimum and recommends five for extra margin. No general requirement to return to menu. |
| Original DE Rev A/B | In Mode A, nonvolatile FRAM followed by SD backup at menu boot/return | Finish pending Mode A backup before copying or replacing SD saves or switching modes. Mode B LINK uses the first NOR entry's manual [LOAD/SAVE procedure](../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20728). |
| Air | Battery-backed SRAM and loader backup | Let the model-specific menu backup finish before using the SD save; pending data depends on a healthy battery. |
| DE B | FRAM with model-specific loader backup | Finish the SD backup before copying/replacing the file. Do not infer changed behavior from the letter B alone. |
| Junior | Battery-retained RAM; backup on startup/reset | Use physical reset or next boot and let the backup finish. Power-off alone does not write an SD file. |
| Parallel | Stock 1.06 package defaults to `Game.nds.sav` | Finish in-game saving and allow writes to complete; the package's `saveext=.nds.sav` setting establishes this default, not a universal naming rule for all DS loaders. |

Technical bases: [Omega manual](https://www.ezflashomega.com/pages/EZ-FLASH-Omega-User-Manual.html), [DE manufacturer manual](https://www.ezflash.cn/omegade-en.pdf), [Junior research](https://github.com/daid/ezflashjr), [Parallel manual](https://www.ezflash.cn/zip/EZP_E.pdf), and the model pages' sources. Consult the exact installed kernel, especially custom kernels.

The old rule “DE Rev B must save twice” has no adequate support. The [correction report](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/9) identifies 1 Mbit FRAM on both original DE revisions. An extra in-game save is not a substitute for completing an SD backup. Likewise, the old claim that IV or Junior always loses data when powered off in-game ignores battery-retained RAM.

Junior's analyzed stock backup path clears its pending flag before showing the confirmation prompt. Choosing **B/NO can remove the reminder**; do not assume the next boot will offer the same pending backup again. Follow the [version-specific Junior behavior](../Models/GB/2019_EZ-Flash_Junior.md#21026) and preserve important saves before changing kernels.

The reviewed source for [original DE 1.06](../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20726), [Air 1.06](../Models/GBA/2025_EZ-Flash_Air.md#20826) and [BLUE 1.02](../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20926) also clears pending metadata after cancellation and does not use the save-write result before clearing it. Finish a needed backup and investigate any write error; a prompt or pending flag is not a second external backup. This is source-level behavior, not a measured frequency of hardware data loss.

<a id="0703"></a>
## [0703] Locate and back up saves

Stock Omega-family and Junior software use `SAVER/`. The inspected IV 2.05 kernel contains `/SAVER`, while its bundled manufacturer quick tutorial says `SAVE`: the documentation conflict is recorded in the [IV reference](../Models/GBA/2005_EZ-Flash_IV.md#20423). Preserve an existing working layout and check the exact loader; this is not merely a FAT letter-case difference. V-family historical software uses `/SAVE/` for DS saves and `/GBASAVE/` for integrated 3-in-1 saves; see the model page for version details. Other DS loaders often keep saves beside the game, sometimes as `Game.sav` and sometimes `Game.nds.sav`; check the loader settings. Custom Simple kernels may move data under `SYSTEM/`. See [file structure](Directory_Structure.md).

**Early IV software has an additional filename transition.** The [manufacturer’s May 2006 update collection](http://web.archive.org/web/20060615194304id_/http://www.ezflash.cn:80/cn/article.asp?id=42) documents long-name support arriving separately in NDS and GBA modes. Its May 24 notice requires finishing a pending NDS save backup in NDS mode before switching to GBA mode. The May 25 notice calls for a PC backup before changing old 8.3 save names to the full matching basename. Preserve the original card and work on copies when migrating a historical installation; use its [exact client/kernel history](../Models/GBA/Kernel_Updates/2005_EZ-Flash_IV.md), rather than applying the transition to every later IV kernel.

For an old EZ4Client installation, preserve the generated `saver/<same-basename>.sav` as well as the prepared program. The original 2007 manual's sections 2.2/3.3 warn that deleting or omitting it prevents the historical save-backup/read path from working. A file that appears unused is not safely disposable. This qualification belongs to the matching client/loader workflow, not every modern 2.x or Reform kernel. [Historical installation and save-file requirements](../Models/GBA/2005_EZ-Flash_IV.md#20424).

The community EZ4Patcher replacement has separate [published-source output hazards](../Resources/Community/EZ4Patcher.md#16623): its save-generation path can overwrite an existing same-named save and does not establish correctly sized raw padding. Use a new empty working directory and preserve existing saves separately. These are source observations; the historical downloadable binary was not tested.

**I, II and III use their client/manager branch:**

| Cartridge | Export before making a working copy |
| --- | --- |
| I / II | Select the correct game and export its current save with the matching PC client. Preserve the client/game directory first. Early I software can store a combined ROM/save `.ezf`; a bulk saver backup may update an existing container. Client 1.08 removed EZF support, so the early procedure has a version boundary. [I save formats](../Models/GBA/2002_EZ-Flash_I.md#20127), [backup risks](../Models/GBA/2002_EZ-Flash_I.md#20128). |
| III | Let its existing OS complete pending SRAM-to-NAND backup, then export through the matching EZ3Manager. Preserve the Saver library and relevant ordinary-save slots separately from states. [III export and restoration](../Models/GBA/2005_EZ-Flash_III.md#20328). |

The following copy steps apply to removable-storage workflows after the appropriate export. A 3-in-1's files belong to its companion Slot-1 card; I/II/III onboard storage is managed through their clients.

For III, preserve the whole EZ-Disk as well as the manager's exported saves. An original manual screenshot places an `.inv` state at the disk root beside `Saver`; copying only that folder can omit states. That pictured layout does not establish one universal state size or location. See the [III save-format and backup reference](../Models/GBA/2005_EZ-Flash_III.md#20327).

1. Finish the model-specific backup from the table above. Do not launch a different game first on a pending-SRAM workflow.
2. Power off, remove the microSD/miniSD, and copy all save directories to a dated computer folder.
3. Include emulator containers, RTS files, and any automatic-backup directory, while labeling their formats separately.
4. Preserve a second copy on another device. Compare bytes or hashes after copying.
5. Record model, kernel, game version/region, basename, and date. File timestamps may be wrong if the clock is unset.

No stock feature is assumed to retain unlimited historical saves. A custom kernel's rotating backups may overwrite older entries; external backups remain necessary.

[Torii](../Resources/Community/Torii.md#16905) has a separate named-slot layout, such as `/torii/saves/GBA/Example.gba/Main.sav`, plus its own backups and trash policy. Before reverting, preserve the selected slot and the whole `/torii` directory. Its README's stock-import path conflicts with the official loader; use the [source-checked rollback qualification](../Resources/Community/Torii.md#16907) and the import sequence below.

<a id="0704"></a>
## [0704] Restore or transfer a save

For I/II, export the current cartridge save first, then use the matching client's per-game save-write function with a compatible working copy. Early I bulk updates cannot compare file age and can replace newer cartridge progress with an older PC save; its `.ezf` operations apply only to the documented early client. For III, use the version-matched manager's restore workflow after preserving pending SRAM and the NAND Saver library. Follow the [I client qualifications](../Models/GBA/2002_EZ-Flash_I.md#20128) or [III manager reference](../Models/GBA/2005_EZ-Flash_III.md#20328); these operations do not use an SD folder copy.

For removable-storage save files, including a 3-in-1 controller's exported file:

1. Keep the source, destination's current save, and a working copy in separate folders.
2. On a pending-save cart, boot the existing menu and finish backup **before** replacing its SD file. Otherwise old internal data can overwrite the imported file.
3. Confirm the target game revision, format, size, and extension. Export a battery/in-game save from an emulator, not a save state.
4. Copy the working file to the correct directory and exact basename. Do not trim or pad blindly.
5. Safely eject, boot the menu, and launch the intended game. For NOR/direct modes, follow the model's explicit SD-to-save-memory synchronization procedure.
6. Check progress without overwriting the source. Make a new save only after confirming the import is correct.
7. Restart and verify persistence, then create a dated backup.

For an original cartridge, [FlashGBX](https://github.com/lesserkuma/FlashGBX) with supported reader hardware can back up save data and RTC registers where supported. Read and compare multiple dumps. Do not assume a multi-game flashcart in direct mode exposes the same interface as an original cartridge.

<a id="0705"></a>
## [0705] Corruption and recovery

Stop writing to a suspect card. Copy readable data or make an image before attempting filesystem repair. Keep a damaged save as evidence; a game may recover an internal older slot, but launching and saving repeatedly can overwrite it.

| Symptom | First check | Reversible next step |
| --- | --- | --- |
| SD save is older than gameplay | Pending cartridge backup | If still pending, boot the existing loader and finish backup without launching another game; read the cancellation/write-error qualification below. |
| Imported save disappears | Pending internal save overwrote it, wrong directory or basename | Preserve both copies, finish backup, restore a fresh working copy. |
| Only one game fails | Wrong version, save size, patch, special hardware | Test a duplicate in a compatible emulator. |
| Many files corrupt | Card errors, fake capacity, interrupted writes | Retire the suspect card from active use; recover from a duplicate. |
| Junior/IV/3-in-1 progress lost after power-off | Battery-retained RAM did not survive | Back up remaining files, inspect the actual battery circuit and model. |
| Emulator says memory full | Container's internal allocation may be full | Export individual battery saves with a compatible tool; do not delete the only container. |
| RTC events stop but progress loads | Clock registers and game timestamps disagree | Use [RTC diagnosis](../Troubleshooting/Real_Time_Clock.md). |

There is no guaranteed automatic fallback to a newer FRAM copy, no universal recovery button, and no guarantee a converter repairs invalid game checksums. Describe recoverability honestly.

**A fresh boot may not repeat a cleared backup prompt.** On the documented [Junior and modern GBA source paths](#0702), cancellation or a failed write can clear pending metadata. Preserve existing files and the internal save where possible; another boot alone is not a recovery method after that flag has been cleared.

<a id="0706"></a>
## [0706] Emulators, editors, and special formats

Use [mGBA](https://mgba.io/) for supported GBA/GB/GBC testing and raw battery-save export. [PKHeX](https://github.com/kwsch/PKHeX) supports particular Pokémon save layouts; hacks may change structures and be unsupported. [Save File Converter](https://github.com/euan-forrester/save-file-converter) handles listed containers, not arbitrary corruption.

For GB/GBC emulated on a GBA cart, use an emulator-specific extractor such as [Goomba Save Manager](https://github.com/libertyernie/goombasav) where applicable. Raw Junior saves and Goomba containers are not interchangeable by extension alone. Check RTC data separately when transferring time-sensitive games. [Editing walkthrough](../Tutorials/Editing_Save_Files.md).

Junior kernel 1.05's RTC-enabled save format appends **48 bytes of clock metadata**. Preserve that trailer when backing up or converting; a file larger than the game's raw RAM is not necessarily corrupt. See the [source-based format comparison](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/docs/kernel-versions.md) and exact target tool's RTC support.

Match the saving procedure to the emulator **and version**. Omega 1.10's bundled stock-emulator instructions say to open its L+R menu, wait 2–3 seconds and power off without choosing Exit. [Satoru](../Resources/Community/Satoru.md#1584) documents different buffering, timing, migration and conversion rules. A successful emulator-to-cartridge save still needs the physical cartridge's SD-write or deferred-backup procedure.
