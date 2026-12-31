<a id="0710"></a>
# [0710] Editing and converting a save safely

[Return to Index](../README.md) | [Previous Section](../Docs/Save.md) | [Next Section](../Troubleshooting/Real_Time_Clock.md)

Applicable models: all with an exportable save; exact transfer method differs. Related: [save timing and restoration](../Docs/Save.md), [tools](../Docs/Recommended_Tools.md). General review 2026-12-29; fixed-cartridge export/import follow-up 2026-12-30.

<a id="0711"></a>
## [0711] Export the real current save

For I/II, create the computer file through the matching external writer and PC client's save export. For III, first enter its matching cartridge OS and let the pending **SRAM-to-NAND backup** finish without skipping it, then export through the matching manager. Preserve early `.ezf` containers with their correct client and use the [legacy export branch](../Docs/Save.md#0703). The editing steps begin with that exported file. Removable-card models use the card-copy workflow below.

1. Finish the cartridge's pending backup. For DE, IV, Junior, and similar deferred workflows, an old SD file is not necessarily current.
2. Power off and copy the save to a computer. Keep an untouched original in a dated folder.
3. Record game region/revision, any patch, cartridge/kernel, file size, and source directory.
4. If using an emulator, export its ordinary battery/in-game save rather than a save state.
5. If using Goomba or another wrapper, extract the individual game's data with a compatible tool; do not rename the container and assume conversion.

<a id="0712"></a>
## [0712] Edit a working copy

1. Use a tool that explicitly supports that game and format, such as [PKHeX](https://github.com/kwsch/PKHeX) for its listed Pokémon formats.
2. Open a copy. If rejected, check game/version, truncation, state-versus-save confusion, or an emulator wrapper. Do not assume the rejection means the cartridge is defective.
3. Make one small change and export to a new filename on the computer.
4. Validate in a compatible emulator where possible. A successful emulator load does not establish RTC or link compatibility on hardware.
5. Restore using [the full import sequence](../Docs/Save.md#0704): I/II import through the matching writer/client; III completes any pending SRAM-to-NAND backup before manager import. For a removable-card model with deferred backup, finish that backup before replacing the SD file.
6. Confirm the edited progress and a subsequent restart, then create another external backup.

A hack's changed structure may be unsupported by a standard editor. “Save twice” does not convert an unsupported layout. Conversion tools remove or add known containers; they do not reconstruct missing gameplay.

<a id="0713"></a>
## [0713] RTC and NOR cases

Clock registers and the game's stored clock offset may need separate treatment. Follow [RTC diagnosis](../Troubleshooting/Real_Time_Clock.md) and preserve the original RTC metadata if the dumper supports it.

For example, the reviewed [DS Style Card Companion source](../Resources/Community/DSSMM.md#1530) explicitly excludes RTC preservation when converting SAV and Goomba ESV files. Importing SRAM from a recognized RTC-bearing save can omit its 48-byte clock trailer. Keep the complete original; successful progress conversion does not establish transfer of the clock or every newer emulator format. This is a documented source path, not a converter run for this guide.

A game in NOR still has separate active save memory. Do not erase NOR to retrieve a save. I/II use their matching writer/client export; III completes pending SRAM-to-NAND backup before manager export. Deferred removable-card workflows use the model's documented menu backup.

For other standalone/NOR or Mode B workflows, follow the exact cartridge and manager's synchronization process with the correct game/save entry. Change any physical mode switch only with console power off, then start the required management loader or manager before exporting or importing data.

Sources: [FlashGBX](https://github.com/lesserkuma/FlashGBX), [mGBA](https://mgba.io/), [Goomba Save Manager](https://github.com/libertyernie/goombasav), [Save File Converter](https://github.com/euan-forrester/save-file-converter), and each model's source section.
