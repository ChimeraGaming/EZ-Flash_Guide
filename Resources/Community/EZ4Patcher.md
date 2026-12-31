<a id="16620"></a>
# [16620] EZ4Patcher by HiddenRambler

[Return to Index](../../README.md#0000) | [Community Directory](README.md) | [EZ-Flash IV](../../Models/GBA/2005_EZ-Flash_IV.md) | [IV software history](../../Models/GBA/Kernel_Updates/2005_EZ-Flash_IV.md)

Applicable scope: historical EZ4Client-style GBA save patching for the EZ-Flash IV workflow. General review 2026-12-29; original-repository build and output-preservation follow-up 2026-12-30. This is a PC application, not cartridge firmware.

**Preserve existing saves before use.** The published source can overwrite a same-named file in its output `saver` directory without checking the overwrite flag. Generate output into a new, empty working directory, never directly into the only live save library. The source-level encoding concern below also means a generated file must not be assumed to be a correctly sized raw save. The historical downloadable binary was not inspected or run in this follow-up.

[16621 Identity and chronology](#16621) | [16622 Requirements and limits](#16622) | [16623 Use and rollback](#16623) | [16624 Evidence](#16624)

<a id="16621"></a>
## [16621] Original source and dated history

| Field | Record |
| --- | --- |
| Author | HiddenRambler; source copyright credits rambler@hiddenramblings.com |
| Original repository | [HiddenRambler/EZ4Patcher](https://github.com/HiddenRambler/EZ4Patcher) |
| License | Apache License 2.0 for the project's code; this does not relicense the separately required manufacturer DLL |
| Version 1.1 | Original README/`Versions.txt` date 2015-11-21 |
| 1.1 RuntimeFix | Original `Versions.txt` date 2016-01-06; fixes EZBridge.dll runtime dependency caused by a debug build |
| Latest observed commit | [2016-04-07, fix release build configuration](https://github.com/HiddenRambler/EZ4Patcher/commit/d5fabaaff21673ff7a9ffc21a93befa55c8fb564) |
| Maintenance interpretation | Historical source remains available; recent active maintenance was not established |

The version 1.1 notes advertise optional groups of **80** output files, sorting, duplicate skipping, corrected Clear buttons and status-bar progress. Published source at the latest observed commit instead sets `OUTPUT_FILE_GROUP_COUNT = 50` and resets its counter only after `++groupcount > 50`, implying **51 attempted entries per group** in that path. This is a documentation/source discrepancy, not a reproduced historical-binary result. Neither number is the maximum file count of every later IV kernel. [Constant, line 21](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/EZPatcher.cs#L21), [grouping counter, lines 198-219](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/EZPatcher.cs#L198-L219).

<a id="16622"></a>
## [16622] Requirements and exact feature limits

The author describes a replacement user interface for the official client's ROM patching functions. It requires the original EZ4Client `EZ4Patch.dll` and implements additional reserved-area patching. The source offers a Visual Studio 2013 build and an author-linked historical binary location. Read the original README before choosing a build; this guide does not mirror the executable or DLL.

The published build targets **Windows/x86 and .NET Framework 4.0**: the C# project specifies `v4.0` and `x86`, its application configuration repeats that framework target, and the native bridge uses Win32/Visual Studio `v120` plus Windows headers. These are source build requirements, not a test on current Windows or a recommendation to install an obsolete runtime. Linux/macOS operation was not qualified. [C# project, lines 13, 34 and 44](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/EZ4Patcher.csproj#L13-L44), [application configuration](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/app.config#L27), [native bridge project](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZBridge/EZBridge.vcxproj#L1-L31).

It provides basic save patching. The README explicitly excludes reset patching and cheat patching. It does not install a cartridge kernel, add onboard storage, create an RTC, or establish a physical compatibility matrix for every IV Lite/Compact/Deluxe/Reform revision.

For the modern stock IV/Reform 2.xx workflow, the manufacturer's Auto Patch Engine accepts clean ROMs directly. EZ4Patcher belongs principally to the historical client-patching workflow; do not patch every clean ROM twice merely because this program exists. IV Lite Compact's documented GBA restrictions still apply.

<a id="16623"></a>
## [16623] Use, output preservation and rollback

Keep clean source executables and existing saves separately. Follow the author's build/package instructions, placing `EZ4Patcher.exe`, its `.config`, `EZBridge.dll` and the required original `EZ4Patch.dll` together. No installation or executable run was performed for this guide.

Generate output into a separate directory, inspect the reported result and test an expendable program on the exact target workflow. A successful file conversion is not proof of game save correctness. Preserve the existing card and backups while testing.

**Published-source save-file limits:**

- Save generation defaults to enabled in the source settings. Generated files go in `<output-root>/saver/<game-basename>.sav`, even when game output is grouped into subfolders. Preserve that output alongside the prepared game for a historical loader that requires a matching save file. [Default setting](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/Properties/Settings.settings#L11-L13), [output path and call](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/EZPatcher.cs#L169-L182), [save-file naming](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/EZPatcher.cs#L274-L280).
- `GenerateSaveFile` accepts an `overwrite` argument but never checks it or an existing save before writing. The earlier no-overwrite check tests the **ROM destination**, not this save path. A fresh ROM output path therefore does not protect an existing same-named save. [Source, lines 240-280](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/EZPatcher.cs#L240-L280).
- The same function creates a string of U+00FF characters and passes it to `File.WriteAllText`. Microsoft's documented default is UTF-8 without a byte-order mark; this implies `C3 BF` byte pairs and twice the requested byte count, rather than raw `FF` bytes. This is a static implication of the published source and API contract. No generated output or cartridge failure was reproduced, and equivalence to the historical Google Drive binary remains unverified. Do not truncate an existing save as a workaround. [Source, lines 240-245](https://github.com/HiddenRambler/EZ4Patcher/blob/d5fabaaff21673ff7a9ffc21a93befa55c8fb564/EZ4Patcher/EZPatcher.cs#L240-L245), [Microsoft API remarks](https://learn.microsoft.com/en-us/dotnet/api/system.io.file.writealltext?view=netframework-4.8.1#system-io-file-writealltext(system-string-system-string)).

Reverting the PC patching tool means returning to the previous client/output workflow and restoring untouched source files as appropriate. There is no EZ4Patcher cartridge-firmware downgrade operation. Do not restore an old pending SRAM save over an imported card save; follow the target kernel's [save restoration procedure](../../Docs/Save.md#0704).

<a id="16624"></a>
## [16624] Original evidence and remaining gaps

The [README](https://github.com/HiddenRambler/EZ4Patcher/blob/master/README.md), [Versions.txt](https://github.com/HiddenRambler/EZ4Patcher/blob/master/Versions.txt), [license](https://github.com/HiddenRambler/EZ4Patcher/blob/master/LICENSE) and latest commit metadata were accessed on 2026-12-29. The December 30 follow-up re-read the original documentation, current release/issue collections, build configuration and file-output routines at commit `d5fabaaff21673ff7a9ffc21a93befa55c8fb564`. No GitHub release was listed; the only issue-list item was a 2017 spelling-correction pull request, not a newer functional release. The author-linked binary's current availability, its equivalence to published source, execution on modern Windows, output correctness for every save library and every IV-family hardware configuration were not tested. No patched binary is supplied. These are explicit gaps, not implied compatibility.
