<a id="0900"></a>
# [0900] Cheats and patching

[Return to Index](../README.md) | [Previous Section](../Docs/Gameplay.md) | [Next Section](../Docs/Theme_Files.md)

Applicable models: only loaders with the particular cheat engine; see [comparison tables](../Docs/Comparisons.md). Related: [patching workflow](ROM_Dumping_and_Patching.md), [save backups](../Docs/Save.md). Reviewed 2026-12-29.

[Code systems](#0901) | [Existing libraries](#0902) | [Community resources](#0903) | [Diagnosis](#0904) | [Native format example](#0905) | [Historical diagnosis and credit](#0906)

<a id="0901"></a>
## [0901] Different code systems

| Kind | Meaning | Compatibility requirement |
| --- | --- | --- |
| RAM write | Alters writable game memory | Address, width, value, game version, and engine syntax must match. |
| Conditional / button code | Executes operations only when a condition matches | Target engine must implement that condition and its scope. |
| ROM patch | Alters program data | Requires supported ROM-patch behavior or a separate patch; a simple RAM-write converter is insufficient. |
| Master / hook code | Configures a particular cheat device's execution mechanism | Not automatically needed or meaningful on another engine. |
| DS `usrcheat.dat` | DS loader database | Not the Omega GBA `.cht` library. |
| Omega `.cht` | Kernel-specific GBA format | Not raw GameShark/Action Replay/CodeBreaker text. |

Conversion changes representation only when the target engine can express the operation. The old claim that every RAM-write conversion works, or that all conditional codes merely need a master code, is unsupported. [Issue #14](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/14) remains an unresolved compatibility example.

<a id="0902"></a>
## [0902] Use an existing supported library

1. Finish save backup and keep an untouched copy outside the card.
2. Obtain the matching manufacturer's library or an original developer's documented conversion.
3. Preserve package directories. Stock Omega-family software uses `CHEAT/` with its supplied language/index files; do not substitute a generic `CHEAT.DB`.
4. Match region and revision. A matching title is not enough; hacks may alter addresses and identifiers.
5. Enable the loader's cheat/addon support for the game using that model's menu.
6. Enable one simple supported code first. Check behavior, disable it, and verify a restart.
7. If the game fails, restore clean boot and the untouched save before adding more variables.

Do not apply this workflow to stock Junior, which does not gain a cheat engine merely by placing a `.cht` file on the card.

The inspected manufacturer library contains `CHEAT/Eng/`, `CHEAT/Chn/`, numbered subdirectories, and `CHEAT/GameID2cht.bin`. Original Omega 1.10 reads the four-byte game code at ROM offset `0xAC` and returns without loading cheats if that value is zero. It then tries `/CHEAT/<ROM basename>.cht` before falling back to the game-code index and a numbered library file. This is why an unrelated title's numbered cheat file, a changed ROM hack or a homebrew header with a zero game code can produce misleading results. The [pinned lookup routine][cht-lookup] and the [archived manufacturer library][cht-library] establish this layout; another kernel may implement a different lookup.

<a id="0903"></a>
## [0903] Community conversion resources

[Jer-IRL's update_ezflash_cheats](https://github.com/jer-irl/update_ezflash_cheats) and the [original GBAtemp conversion thread](https://gbatemp.net/threads/convert-the-libretro-database-cheats-to-ezflash.652742/) document converting parts of the [Libretro database](https://github.com/libretro/libretro-database). Credit their authors and inspect conversion limits. A larger database is not proof every entry works.

The earlier AR2CHT web converter returned HTTP 404 during this review. Its original URL is preserved in the baseline archive rather than recommended as an available tool. Do not depend on it as the sole way to recover a save or obtain a working code.

If converting manually, compare supported operations in the target loader's [source](https://github.com/ez-flash/omega-kernel). Preserve operation order and width. Reject unsupported conditional/ROM operations explicitly instead of emitting plausible text. Test on a spare save, never the only copy.

<a id="0904"></a>
## [0904] Diagnose cheat failures

| Symptom | Check |
| --- | --- |
| No cheat menu | Exact model, engine, addon setting, library path |
| Library entry absent | Game code/CRC, language/index files, correct database type |
| Code enables but does nothing | Region/revision, changed hack addresses, required trigger, unsupported operation |
| Crash or damaged save | Disable all codes, restore backup, test clean boot |
| Works in emulator only | Emulator cheat engine may implement device features the flashcart lacks |

Sources: [Omega source](https://github.com/ez-flash/omega-kernel), [DE source](https://github.com/ez-flash/omega-de-kernel), [GameHacking.org GBA reference](https://gamehacking.org/system/gba), linked conversion projects. Support for one code must not be described as validation of an entire converter.

<a id="0905"></a>
## [0905] Synthetic native `.cht` example

This example documents the plain native format in original Omega kernel 1.10 and original DE kernel 1.06. It is for a hypothetical homebrew program whose author has deliberately reserved these RAM locations. These addresses do not identify a real game's variables. Do not enable this example in an existing game.

Assume `ToyRamDemo.gba` owns a byte at `0x02001000` and a little-endian 16-bit variable at `0x02001002`. Its homebrew build also sets a nonzero four-byte header game code, such as `TRDM`, because the original Omega lookup rejects a zero code before checking the custom filename. A custom file at `/CHEAT/ToyRamDemo.cht` can express the two unconditional writes as follows:

```text
[ToyRAMdemo]
ON=1000,2A;1002,34,12

[GameInfo]
Name=ToyRamDemo
System=GBA
Text=Synthetic format example
```

| Part | Meaning in this example |
| --- | --- |
| `[ToyRAMdemo]` | A heading grouping the selectable entry below it. |
| `ON=` | The selectable entry's label followed by its write list. |
| `1000,2A` | Write hexadecimal byte `2A` to `0x02001000`. The native address field is the offset `1000`, not the complete CPU address. |
| `;` | Begin a separate address and byte sequence in the same entry. |
| `1002,34,12` | Write byte `34` at `0x02001002`, then `12` at the next address. For the hypothetical little-endian variable, these bytes represent `0x1234`. |
| `[GameInfo]` | End the selectable cheat entries and provide metadata, following the manufacturer library's layout. |

Use plain text with Windows CRLF line endings, as in the inspected library. The parser handles these files line by line and explicitly removes a trailing character when collecting a value. Keep this small example on one `ON=` line; do not assume arbitrarily long lists are safe. The [parser][cht-parser] reads hexadecimal fields, advances the address for each following comma-separated byte, and starts another address at a semicolon. The [Omega address mapping][cht-map] maps this example's offsets into external work RAM; the [runtime routine][cht-runtime] performs byte stores. The [original DE mapping][de-cht-map] uses the same mapping for these offsets.

This native write list does not encode a game-specific condition, button trigger, or ROM modification. A real RAM entry needs a verified address, value width, byte order, and exact game revision. A translation or ROM hack can move the variable. Discarding a condition changes an operation's behavior even when the resulting text parses. These observations come from static source and library inspection; this synthetic example was not run on hardware.

<a id="0906"></a>
## [0906] Historical custom-cheat diagnosis and credit

Chimera__Gaming's June 2025 [custom-cheat thread][chimera-cheats] is part of this guide's history. The report described a custom entry that appeared in the menu but failed in a ROM hack. Localhorst86 identified the requested operation as a ROM modification, rather than a native RAM write. Chimera__Gaming later reported success after further save/path/name troubleshooting. This preserves the original report and the contributor's diagnosis; it does not establish a universal filename limit or prove that every RAM conversion works. The practical lesson is to identify the operation and exact game version before changing its representation.

[cht-library]: http://web.archive.org/web/20200825005627id_/http://www.ezflash.cn/zip/omegacheatlibrary.zip
[cht-lookup]: https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/source/showcht.c#L752-L824
[cht-parser]: https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/source/showcht.c#L176-L656
[cht-map]: https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/source/GBApatch.c#L467-L487
[cht-runtime]: https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/source/gba_rts_patch.s#L138-L150
[de-cht-map]: https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/source/GBApatch.c#L469-L496
[chimera-cheats]: https://gbatemp.net/threads/ez-flash-omega-ded-i-need-help-with-custom-cheats.671909/#post-10667087
