<a id="0910"></a>
# [0910] Dumping, checking, and patching programs

[Return to Index](../README.md) | [Previous Section](Cheats.md) | [Next Section](../Docs/Theme_Files.md)

Applicable models: game files must match the target system and loader. Related: [tools](../Docs/Recommended_Tools.md), [homebrew](../Docs/Homebrew.md). General review 2026-12-29; transfer-branch follow-up 2026-12-30.

<a id="0911"></a>
## [0911] Preserve original cartridge data

Use software and hardware that explicitly support the cartridge. [FlashGBX by Lesserkuma](https://github.com/lesserkuma/FlashGBX) supports listed GB/GBC/GBA readers, ROM backup, save backup, and RTC operations where implemented. [GBxCart RW](https://www.gbxcart.com/) is one supported reader. [Epilogue Playback](https://www.epilogue.co/software/playback) is the original software source for GB Operator.

1. Read the reader's instructions, confirm cartridge type, and select **backup/read**.
2. Dump ROM and save separately, plus RTC metadata where supported.
3. Repeat the read and compare results. Consistent reads are useful evidence, not a guarantee that a pre-existing damaged cartridge contains correct data.
4. Keep originals read-only in a dated folder. Never select write/erase while attempting a backup.
5. Compare to the patch author's required checksum if applying a patch.

This guide does not describe cryptographic bypass or DS/3DS extraction procedures. Do not treat a GB/GBA reader as a universal DS dumper. It also does not establish that every multi-game flashcart can be dumped or rewritten like an original single-game cartridge.

<a id="0912"></a>
## [0912] Apply a patch to a copy

1. Read the patch author's required base game, region, revision, and checksum.
2. Copy the original dump to a working folder. Keep its original save separate.
3. Use [Floating IPS](https://github.com/Sir-Walrus/Flips) for its supported IPS/BPS formats or [RomPatcher.js](https://github.com/marcrobledo/RomPatcher.js) for its documented formats.
4. Select input and patch, then write a new output. Do not suppress a checksum mismatch without an explicit explanation from the patch author.
5. Record patch version and resulting filename. Test in an appropriate emulator.
6. Transfer the output through the [target model's preparation and installation workflow](#0913), then test without optional cheats or addons where supported.
7. Use the hack's own save instructions; old saves may not be compatible with a new build.

Browser patching can work on a phone if its browser and file access support the tool. A desktop computer is convenient, not an inherent requirement. Compressed ZIP/7z files generally need extraction unless the selected loader explicitly handles them.

<a id="0913"></a>
## [0913] Loader patching is a different task

I/II fixed cartridges use the matching external writer and PC client; III uses its matching manager. Their client save patching and transfer preparation are separate from applying an IPS/BPS game modification. Use the model's documented transfer process rather than treating a fixed cartridge as an SD folder. See [the legacy workflow](../Docs/Save.md#0703) and [model-specific setup](../Docs/Setup.md).

For a historical EZ4Client workflow, transfer both the prepared game and the client's generated matching `saver/<game-basename>.sav`. Preserve any existing progress before preparing the same game again. The documented old loader needs that save file for backup/loading; copying only the patched program is incomplete. This requirement belongs to that old client/loader workflow. [Original EZ4 family manual, section 2.2 item 6 and section 3.3](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip).

Removable-card loaders documented to accept clean files use their own card-copy and installation steps, including any required NOR installation. Current Omega loaders perform their own save detection and do not need EZClient SRAM patching. Applying a legacy patch to a modern clean game can interfere with detection.

[GBATA](https://gbatemp.net/download/gbata-gba-tool-advance-0-7a.223/) remains a historical header/patch utility by CoolHJ. Use it only for a documented task on a copy. A generic “fix header” or “trim” option is not a universal cure for a white screen.

Sources: linked original projects, [devkitPro gba-tools](https://github.com/devkitPro/gba-tools), and individual cartridge setup pages. No game downloads or firmware mirrors are provided.
