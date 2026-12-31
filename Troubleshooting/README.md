<a id="1200"></a>
# [1200] Troubleshooting by symptom

[Return to Index](../README.md) | [Previous Section](../Docs/Recommended_Tools.md) | [Next Section](../FAQ.md)

Applicable models are listed for each symptom. These are diagnostic branches, not assertions that every listed cause has been reproduced. Start with reversible checks and preserve data before write, erase, battery, or repair work. Reviewed 2026-12-30.

- [1201 Make a safe diagnostic record](#1201)
- [1202 Cartridge not detected or Nintendo logo absent](#1202)
- [1203 Black screen or white screen after selecting a game](#1203)
- [1204 Frozen game or random reboot](#1204)
- [1205 Firmware update fails or cannot start](#1205)
- [1206 Kernel not found or menu update fails](#1206)
- [1207 microSD initialization error](#1207)
- [1208 Games do not appear or list is incomplete](#1208)
- [1209 Save file missing or progress appears old](#1209)
- [1210 Save corrupted or editor rejects it](#1210)
- [1211 RTC does not retain time or daily events stop](#1211)
- [1212 Cheats do not work](#1212)
- [1213 Theme fails or graphics are broken](#1213)
- [1214 Thumbnails do not appear or colors are wrong](#1214)
- [1215 NOR writing fails or programmed game will not boot](#1215)
- [1216 Battery failure or unusually short retention](#1216)
- [1217 Possible hardware component failure](#1217)
- [1218 Emulator memory full or GB/GBC save will not transfer](#1218)
- [1219 Link, trading, rumble, or RAM expansion fails](#1219)
- [1220 Sleep or save-state restore breaks the game](#1220)
- [1221 Junior November 27 FW6 loading and cluster sizes](#1221)
- [1222 Parallel hazardous software or old-kernel flash corruption](#1222)

<a id="1201"></a>
## [1201] Make a safe diagnostic record

**Applicable models:** All.

**Diagnose:** Record model, PCB/label, console, power supply, kernel/firmware, card format/cluster size, game revision, and exact message.

**Recommended action and possible causes:** Back up before changes. Change one variable at a time and retain the original card.

**Alternative, limits, and precautions:** Use a spare supported card and one homebrew/test game. Stop if a write/erase is proposed without a backup.

**Related documentation and supporting sources:** [Setup](../Docs/Setup.md), [model sources](../Models/README.md).

<a id="1202"></a>
## [1202] Cartridge not detected or Nintendo logo absent

**Applicable models:** All native cart formats.

**Diagnose:** With power off, inspect contacts and cartridge seating. Test an original known-good cartridge in the same console, then the suspect cart in another compatible console.

**Recommended action and possible causes:** A detection failure occurs before ordinary game selection; contacts, shell fit, power, boot logic, or hardware are candidates. It does not identify an oscillator.

**Alternative, limits, and precautions:** Clean contacts gently with suitable electronics cleaning practice and let them dry. Do not insert at an angle or while powered. If multiple consoles fail, preserve data and seek board-level diagnosis.

**Related documentation and supporting sources:** [Detection and repairs](Crystal_Oscillator_Failure_No_Nintendo_Logo_Fix.md), [issue #2](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/2).

<a id="1203"></a>
## [1203] Black screen or white screen after selecting a game

**Applicable models:** All, within supported native mode.

**Diagnose:** Does the menu work? Does one unmodified supported test game boot cleanly? Does the same card work in another console?

**Recommended action and possible causes:** Wrong platform, unsupported special hardware, patch/addon incompatibility, bad read, or power instability can produce similar symptoms.

**Alternative, limits, and precautions:** Disable cheats/addons and custom kernels; test a supported spare card. Do not conclude from a white screen alone that the NOR chip failed.

**Related documentation and supporting sources:** [Gameplay](../Docs/Gameplay.md), [unresolved issue #12](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/12).

<a id="1204"></a>
## [1204] Frozen game or random reboot

**Applicable models:** All.

**Diagnose:** Separate menu freezes, game-specific freezes, and physical movement/contact triggers. Record exact timing and whether a modified console is involved.

**Recommended action and possible causes:** Compare clean versus addon boot and a known-good power source/card. A low or damaged handheld battery can imitate a cartridge problem.

**Alternative, limits, and precautions:** If only one patched game fails, restore the required base/patch version. If failures span games/consoles, stop software guesses and request measured hardware diagnosis.

**Related documentation and supporting sources:** [Patching](../Tutorials/ROM_Dumping_and_Patching.md), [model issues](../Models/README.md).

<a id="1205"></a>
## [1205] Firmware update fails or cannot start

**Applicable models:** Updatable products only.

**Diagnose:** Confirm the exact model/revision, required existing version and stable power. Removable-storage updates also need the correct root filename, extraction and card format. For I/II/III, identify the writer, driver, matching client/manager and the loader/OS component being written; these do not use a microSD root-file procedure.

**Recommended action and possible causes:** A file for original DE is not DE B firmware. Vi hardware IDs and Junior cluster behavior require separate checks.

**Alternative, limits, and precautions:** Restore a known-working matched kernel if the menu still boots. If not, use only that model's documented recovery. Do not cross-flash or interrupt an active update.

**Related documentation and supporting sources:** [Firmware directory](../Docs/Firmware.md), [Junior FW6 investigation](https://github.com/lukesau/ezgb/issues/18).

<a id="1206"></a>
## [1206] Kernel not found or menu update fails

**Applicable models:** Removable-storage menus.

**Diagnose:** Check the file really sits at root and is not inside the ZIP, an extra extracted folder, or named with a hidden double extension.

**Recommended action and possible causes:** Junior needs ezgb.dat; Parallel needs EZDS.DAT plus __ezds; Omega-family files differ by product.

**Alternative, limits, and precautions:** Copy a clean matching package to a spare supported card. Kernel-file replacement may be reversible; a bundled firmware update has additional risk.

**Related documentation and supporting sources:** [Setup file table](../Docs/Setup.md#0403), [software sources](../Docs/Firmware.md).

<a id="1207"></a>
## [1207] microSD initialization error

**Applicable models:** Removable-storage models.

**Diagnose:** Confirm card type/capacity, filesystem, cluster size, correct partition, and reader function on a computer.

**Recommended action and possible causes:** Back up readable files, inspect the card, and test a known-good card within the model's documented range.

**Alternative, limits, and precautions:** Avoid formatting the original as the first step. A healthy-looking directory listing does not prove the entire capacity is writable.

**Related documentation and supporting sources:** [Storage](../Docs/Directory_Structure.md), [SD Association formatter](https://www.sdcard.org/downloads/formatter/).

<a id="1208"></a>
## [1208] Games do not appear or list is incomplete

**Applicable models:** Removable-storage loaders.

**Diagnose:** Check extension and platform filters, archive extraction, directory count, unsupported filenames, and card errors.

**Recommended action and possible causes:** Put one supported uncompressed file in a simple test directory. Compare exact loader limits in the model page.

**Alternative, limits, and precautions:** Subdivide large directories if a documented listing limit applies. Do not impose a universal two-folder nesting rule.

**Related documentation and supporting sources:** [File organization](../Docs/Directory_Structure.md#0603), [model references](../Models/README.md).

<a id="1209"></a>
## [1209] Save file missing or progress appears old

**Applicable models:** All.

**Diagnose:** Identify the active internal save versus its backup/export. On removable-storage models, check the basename and stock/custom directory. On I/II, preserve the matching client's per-game export; on III, distinguish pending SRAM, the NAND Saver library and separately stored states.

**Recommended action and possible causes:** Complete the model's pending backup or matching-client export before launching another game or replacing a save. On removable storage, check SAVER, SYSTEM/SAVER, SAVE, GBASAVE, or the actual DS game directory as appropriate. For III, preserve the whole EZ-Disk, including root-level `.inv` examples where present, and use the version-matched manager workflow in the [save guide](../Docs/Save.md#0703).

The prompt may not recur if cancellation or a failed write has already cleared pending metadata in the documented Junior/modern GBA paths. Preserve what remains and read the [exact save-control-flow qualification](../Docs/Save.md#0702); repeated reboots are not a guaranteed recovery.

For a historical EZ4Client installation, check whether the matching generated `saver/<basename>.sav` was transferred and retained. The old client-loader workflow needs that file for its documented backup/read path. Preserve any existing progress and follow the [version-matched installation reference](../Models/GBA/2005_EZ-Flash_IV.md#20424); do not apply this old preprocessing requirement to every later kernel.

**Alternative, limits, and precautions:** Preserve every candidate. Do not create a new game save over the only recoverable old copy.

**Related documentation and supporting sources:** [Save behavior](../Docs/Save.md#0702), [restore](../Docs/Save.md#0704).

<a id="1210"></a>
## [1210] Save corrupted or editor rejects it

**Applicable models:** All exportable formats.

**Diagnose:** Check file size, game revision, wrapper/container, state-versus-save confusion, and whether corruption affects other files.

**Recommended action and possible causes:** Work from a duplicate. Open with a compatible emulator/editor, then restore an external known-good backup if needed.

**Alternative, limits, and precautions:** A converter does not regenerate missing bytes. Avoid repeated in-game saves on the damaged original.

**Related documentation and supporting sources:** [Recovery](../Docs/Save.md#0705), [editing](../Tutorials/Editing_Save_Files.md).

<a id="1211"></a>
## [1211] RTC does not retain time or daily events stop

**Applicable models:** Models with actual RTC; game-specific.

**Diagnose:** Determine whether the menu clock resets after power-off or only one game's events fail.

**Recommended action and possible causes:** Clock loss suggests retention/configuration; one game's failure can involve save offsets or emulator support. Save progress and clock registers are separate.

**Alternative, limits, and precautions:** Preserve save and RTC metadata before adjustment. Do not erase NOR or reset a save just to test the clock.

**Related documentation and supporting sources:** [RTC diagnosis](Real_Time_Clock.md), [battery reference](../Models/Batteries.md).

<a id="1212"></a>
## [1212] Cheats do not work

**Applicable models:** Cheat-capable loaders only.

**Diagnose:** Match game revision and engine format; check library paths, selection, addon activation, and supported operations.

**Recommended action and possible causes:** Test one simple known-supported entry on a spare save. Disable all codes to verify clean behavior.

**Alternative, limits, and precautions:** Emulator-only success does not prove hardware-engine compatibility. A master code cannot add missing conditional support.

**Related documentation and supporting sources:** [Cheat guide](../Tutorials/Cheats.md), [issue #14](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/14).

<a id="1213"></a>
## [1213] Theme fails or graphics are broken

**Applicable models:** Custom-kernel or skin-capable models.

**Diagnose:** Confirm the precise target build and required assets/paths. Stock Omega DE has no generic .skn menu.

**Recommended action and possible causes:** Restore the correct stock kernel and stock directory layout from a backup.

**Alternative, limits, and precautions:** Do not install a different model's binary or erase game storage to fix a color/theme issue.

**Related documentation and supporting sources:** [Theme support](../Docs/Theme_Files.md), [Simple author instructions](https://github.com/Sterophonick/SimpleLight).

<a id="1214"></a>
## [1214] Thumbnails do not appear or colors are wrong

**Applicable models:** Stock Omega, original DE, Air, BLUE and explicitly compatible kernels.

**Diagnose:** Inspect the four-byte GBA header code, IMGS directory path, thumbnail view setting, byte length, and pixel layout.

**Recommended action and possible causes:** Compare one image from the matching manufacturer pack. Custom-kernel SYSTEM/IMGS differs from stock root IMGS.

**Alternative, limits, and precautions:** Do not change the ROM header on the only copy. A 24-bit BMP or .bps patch is not the documented stock thumbnail.

**Related documentation and supporting sources:** [Thumbnail format](../Tutorials/Creating_Thumbnails.md), [Omega source](https://github.com/ez-flash/omega-kernel/blob/master/source/ezkernel.c).

<a id="1215"></a>
## [1215] NOR writing fails or programmed game will not boot

**Applicable models:** Models with NOR program storage.

**Diagnose:** Verify available NOR capacity, game size, installed version, and whether the release requires layout migration.

**Recommended action and possible causes:** Back up saves, then follow only the model-specific write/erase sequence. Air's manager migration needs its documented full erase.

**Alternative, limits, and precautions:** Do not interrupt NOR writes. Erase/format is destructive to programmed content and is not a first-line save-recovery step.

**Related documentation and supporting sources:** [Firmware notes](../Docs/Firmware.md), [memory comparison](../Docs/Comparisons.md).

<a id="1216"></a>
## [1216] Battery failure or unusually short retention

**Applicable models:** Battery-equipped models.

**Diagnose:** Identify the actual battery type, circuit role, contacts, and chip revision. Check whether SRAM saves or only RTC are affected.

**Recommended action and possible causes:** Back up pending data before replacement. Use the correct chemistry, voltage, polarity, dimensions, and attachment style.

**Alternative, limits, and precautions:** Never solder directly onto a bare coin cell or fit a non-rechargeable cell in an unmodified charging circuit. A matching diameter is insufficient.

**Related documentation and supporting sources:** [Battery reference](../Models/Batteries.md), [Junior research](https://github.com/daid/ezflashjr).

<a id="1217"></a>
## [1217] Possible hardware component failure

**Applicable models:** All.

**Diagnose:** Check whether the symptom persists across known-good supported cards and consoles after correct software setup.

**Recommended action and possible causes:** Photograph both board sides and markings. Ask a technician to measure power, continuity, clock, or bus activity before selecting parts.

**Alternative, limits, and precautions:** A photograph cannot prove a clock output or memory chip is defective. Avoid blind reflow/replacement and preserve return options.

**Related documentation and supporting sources:** [Hardware diagnosis](Crystal_Oscillator_Failure_No_Nintendo_Logo_Fix.md), [issue #16](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/16).

<a id="1218"></a>
## [1218] Emulator memory full or GB/GBC save will not transfer

**Applicable models:** GBA-hosted emulators.

**Diagnose:** Distinguish the emulator's internal save allocation from free SD space, and container format from raw GB save.

**Recommended action and possible causes:** Copy the entire container, then use a compatible extractor on the copy. Fewer bundled games may simplify future allocation.

**Alternative, limits, and precautions:** Deleting a state or container can erase the only remaining save. Keep original wrapper/emulator versions.

**Related documentation and supporting sources:** [Emulation](../Tutorials/Emulating%20NES%20and%20SEGA%20Master%20System.md), [reported symptom #7](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/7).

<a id="1219"></a>
## [1219] Link, trading, rumble, or RAM expansion fails

**Applicable models:** Only supported native modes/expansion hardware.

**Diagnose:** Identify the exact cable, console mode, game version, direct-mode setting, and companion Slot-1 software.

**Recommended action and possible causes:** Use a documented supported pairing. Where required, configure and save the expansion function in powered Mode A, then power off before moving the physical switch. Synchronize saves before switching direct/management modes. A successful GBA clean boot does not test DS RAM-expansion detection; test that function with its compatible DS software. BLUE's [unresolved RAM-detection reports](../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20940) retain their specific limits.

**Alternative, limits, and precautions:** GB emulation is not native GB cable support. DS-GBA linkage, cable multiplayer, and rumble are separate features.

**Related documentation and supporting sources:** [Multiplayer](../Docs/Gameplay.md#0804), [model expansion references](../Models/README.md).

<a id="1220"></a>
## [1220] Sleep or save-state restore breaks the game

**Applicable models:** Models with those addons; not stock Air GBA RTS/sleep.

**Diagnose:** Record addon settings, entry/exit method, duration, game build, and whether clean boot works.

**Recommended action and possible causes:** Disable sleep/states for the affected title and use ordinary saves. Reproduce only with a spare save.

**Alternative, limits, and precautions:** Report precise versions rather than calling every Rev B defective. Hardware identification in issue #17 is ambiguous.

**Related documentation and supporting sources:** [Gameplay addons](../Docs/Gameplay.md#0803), [issue #17](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/17).

<a id="1221"></a>
## [1221] Junior November 27 FW6 loading and cluster sizes

**Applicable models:** Junior's November 27, 2026 replacement stock FW6, with allocation units of 32 KiB or larger, and any community build that retains the affected path. Earlier FW6 test/withdrawn releases are distinct.

**Diagnose:** Check actual allocation unit and installed firmware, not just card capacity.

**Recommended action and possible causes:** The original developer reproduced lost ROM bytes. Follow the documented 16 KiB-or-smaller stock workaround or the exact compatible community fix.

**Alternative, limits, and precautions:** Do not launch any firmware updater, including public FW7, from the affected installed November 27 FW6 with clusters of 32 KiB or larger. Resolve the documented loading condition first; see the [current version-specific update limits](../Models/GB/2019_EZ-Flash_Junior.md#21021). Back up before reformatting. A corrected kernel, corrected FPGA firmware and smaller-cluster workaround are different interventions; use the exact project's documentation.

**Related documentation and supporting sources:** [Original investigation](https://github.com/lukesau/ezgb/issues/18), [Junior page](../Models/GB/2019_EZ-Flash_Junior.md).

<a id="1222"></a>
## [1222] Parallel hazardous software or old-kernel flash corruption

**Applicable models:** Parallel.

**Diagnose:** Record kernel, failing program, and whether the cart still enumerates. Do not reproduce a known flash-corruption trigger.

**Recommended action and possible causes:** Use current matched kernel files where the cart still boots and consult the independent compatibility index.

**Alternative, limits, and precautions:** Older Casper-related failures and Aging Card NTR risk are not generic save issues; no universal unbrick is established.

**Related documentation and supporting sources:** [Parallel compatibility](https://nds.flashcarts.net/card/ezflash-parallel), [Parallel model](../Models/All_DS/2023_EZ-Flash_Parallel.md).
