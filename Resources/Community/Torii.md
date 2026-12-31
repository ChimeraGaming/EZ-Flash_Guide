<a id="16900"></a>
# [16900] Torii for the original Omega Definitive Edition

[Return to Index](../../README.md) | [Community directory](README.md) | [Original DE model](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md) | [Claim ledger](../Research/Claims/torii.json)

Applicable Models: the original black Omega Definitive Edition, with the narrow hardware scope below. Reviewed 2026-12-29. This is a documentary profile; the guide did not install Torii or test a cartridge.

Contents: [Identity](#16901), [Hardware compatibility](#16902), [Release record](#16903), [Installation](#16904), [Saves and states](#16905), [Artwork and languages](#16906), [Reverting](#16907), [Limits and reports](#16908), [Sources and verification](#16909).

<a id="16901"></a>
## [16901] Identity and credits

[Torii](https://github.com/ErikBavenstrand/torii-kernel) is Erik Båvenstrand's community kernel, derived from the manufacturer's original DE 1.06 source. It replaces the installed menu and adds its own library interface, named save slots, backups, artwork, languages and in-game state management. These are the developer's documented features, not a claim that this guide reproduced every feature on hardware.

It also uses a separate cheat engine and Libretro-style `.cht` files. The author's November 24 reply explicitly distinguishes these from the original EZ-FLASH native cheat format. A shared extension does not establish interchangeable syntax or behavior; the [stock format example](../../Tutorials/Cheats.md#0905) retains its original-kernel scope.

The project credits EZ-Flash, Jaga's Jagoomba Color, Dwedit's PocketNES, Lee Minseo's Galmuri fonts and other components. Its [README](https://github.com/ErikBavenstrand/torii-kernel/blob/8a43cdf75247bc1b49cac6afeeb45e0e47ddbf7f/README.md#licence) declares Torii's own code Apache 2.0 and the combined release binary GPL 3 or later; retain the [component notices](https://github.com/ErikBavenstrand/torii-kernel/blob/8a43cdf75247bc1b49cac6afeeb45e0e47ddbf7f/THIRD_PARTY_NOTICES.md). It is not a manufacturer release.

<a id="16902"></a>
## [16902] Hardware compatibility

| Hardware | Evidence and current boundary |
| --- | --- |
| Original black DE Rev B, LX16 FPGA, firmware 7 | The author's development/test unit; the release explicitly identifies this combination. This is author testing, not independent testing by the guide. |
| Original black DE Rev A, LX9 FPGA | A user reported a black screen; current author guidance says to hold off. The same user later reported successful recovery. This does not establish compatibility or universal recovery. |
| Blue Omega Definitive Edition B, EZODE-B | Explicitly unsupported by the author; it is a different product. Do not install this binary. |
| Original Omega, Air, other models | Outside Torii's stated target. Similar filenames or branding do not make the binary compatible. |

The original [v1.0.0 release](https://github.com/ErikBavenstrand/torii-kernel/releases/tag/v1.0.0) called other revisions untested. The later [README compatibility notice](https://github.com/ErikBavenstrand/torii-kernel/blob/8a43cdf75247bc1b49cac6afeeb45e0e47ddbf7f/README.md) and [support thread](https://gbatemp.net/threads/torii-a-custom-kernel-for-the-ez-flash-omega-de.686735/) add the Rev A failure and explicit blue-model exclusion. Read the later qualification together with the original release.

<a id="16903"></a>
## [16903] Release and filename record

The [latest-release API](https://api.github.com/repos/ErikBavenstrand/torii-kernel/releases/latest) identified **v1.0.0**, published **2026-11-15 at 20:30:27 UTC**. Its annotated tag resolves to commit `4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28`. The forum announcement was published November 20; its first post was edited December 15. Those are separate events. The current README was inspected at main commit `8a43cdf75247bc1b49cac6afeeb45e0e47ddbf7f`, rather than assumed identical to release-time documentation.

| Relevant published asset | Purpose |
| --- | --- |
| `ezkernelnew.bin` | Cartridge kernel installation file; 1,875,968 bytes in the release metadata |
| `ezkernelnew.elf`, `ezkernelnew.sym` | Developer/debug symbols; not files to substitute for the installation binary |
| `torii-lang.zip` | Matching language packs |
| `torii-licenses.zip` | Component license material |

GitHub reports SHA256 `b2a4f9ed800047d0f2270237e74fd71064e1167b917f8c06d0d62c4e4efb3365` for the v1.0.0 `.bin`. This is publisher/API metadata: the guide did not download the asset or independently hash its bytes. The [changelog](https://github.com/ErikBavenstrand/torii-kernel/blob/8a43cdf75247bc1b49cac6afeeb45e0e47ddbf7f/CHANGELOG.md#v100) calls v1.0.0 the first stable release and describes its change from v0.9.26 as a tested-hardware notice. That wording is not proof of universal stability.

<a id="16904"></a>
## [16904] Installation precautions and documented method

1. Identify the actual original DE board and installed firmware. Apply the compatibility table above; do not try to make Rev A compatible by forcing another board's firmware.
2. Finish pending save backup and copy the whole card to a computer. Retain the working stock kernel and its save layout separately.
3. Read the selected release and current compatibility notice. Obtain its `ezkernelnew.bin` from the developer's release page.
4. Put that file directly at the card root. The developer's method is to hold **R** while powering on the GBA and confirm the kernel update with stable power.
5. After installation, inspect the menu and test a disposable ordinary save, backup and restart before migrating important progress.

This writes the installed kernel; removing the update file later does not restore stock. The author documents FAT32 and exFAT card use, but this profile does not establish a new capacity range or a universal firmware-upgrade path. Language packs must match the selected release.

<a id="16905"></a>
## [16905] Save paths, backup timing and states

Torii documents up to 16 named ordinary save slots per game. Its [v1.0.0 save-path headers](https://github.com/ErikBavenstrand/torii-kernel/blob/4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28/source/saveslot.h) retain the complete ROM path, including its extension, under the central save directory. For `/GBA/Example.gba`:

| Item | Path |
| --- | --- |
| Main (default) | `/torii/saves/GBA/Example.gba/Main.sav` |
| Main beside ROM (optional) | `/GBA/Example.Main.sav` |
| Main backups | `/torii/backups/GBA/Example.gba/Main/` |
| Deleted slots | `/torii/trash/`, with a documented 30-day retention policy |

The [game-save header](https://github.com/ErikBavenstrand/torii-kernel/blob/4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28/source/gamesave.h) places `game.ini` with the game's slots. Preserve the whole `/torii` directory when moving cards.

The README says ordinary saves reach the card at the next Torii startup. Declining its backup prompt leaves that data in the cartridge. Its backup and interrupted-write protections are developer claims; they do not replace an external backup or establish immunity to card faults.

GBA save states require the documented addon launch mode and enabled state support. The default in-game menu hotkey is **L+R+START**, with eight states per ordinary save slot. States and screenshots must be written through **Back to Torii** before power-off. They are separate from ordinary saves and from the embedded Jagoomba/PocketNES menus. No compatibility with stock kernel states was verified.

<a id="16906"></a>
## [16906] Artwork and language qualifications

Torii artwork is distinct from stock Omega's 120×80 BMP/header-code thumbnails. Its [artwork header](https://github.com/ErikBavenstrand/torii-kernel/blob/4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28/source/artkey.h) documents matched `/torii/art/<CRC32>.bin` files and custom `/torii/art/custom/<full game filename>.bin`, such as `Example.gba.bin`. The [display header](https://github.com/ErikBavenstrand/torii-kernel/blob/4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28/source/boxart.h) gives custom art priority and uses an 80×80 display box. That box size alone is not a complete binary-image specification.

For your own artwork, the README describes placing a common image named after the game in `/torii/art/custom-src`, running the matching checkout's custom-art conversion command, and selecting **Settings / Look / Game view / List + art**. Use the project's converter rather than renaming PNG/BMP files to `.bin`. No artwork pack or image assets were fetched for this review.

English is built in. The release's Swedish `sv.lng` pack belongs under `/torii/lang`; absent translation strings fall back to English. The menu's built-in light/dark presentation is not a stock `.skn` installation interface.

<a id="16907"></a>
## [16907] Reverting to the official kernel

The author documents replacing the root update file with the **original DE** official 1.06 `ezkernelnew.bin`, then holding **R** at power-on and confirming the update. Keep the full card backup and selected Torii save slot outside the card first. `/torii` can remain as retained data; stock does not manage Torii's slot system.

**Save-path qualification:** Torii's README says to copy selected saves beside their games for stock. The official DE source instead [defines `SAVER_FOLDER` as `/SAVER`](https://github.com/ez-flash/omega-de-kernel/blob/main/source/ez_define.h#L44). For an ordinary compatible GBA raw save, follow the [stock import sequence](../../Docs/Save.md#0704), finish any pending cartridge backup before replacing files, and copy the selected slot to `/SAVER/Example.sav` with the matching game basename. Preserve its original Torii name and copy externally. GB/GBC/NES containers and save states need their own format checks; renaming does not convert them.

The Rev A reporter later confirmed recovery in the thread. That one result does not make the R update method a universal unbrick procedure. If the bootloader cannot perform an ordinary update, preserve the failure details and use the model-specific manufacturer recovery reference.

The reporter's [original photograph](https://gbatemp.net/attachments/0-jpg.610991/) was inspected unchanged on December 30. It shows **EZ-FLASH SAFE MODE**, with Boot, Test Card and Update Loader options on a GBA. It does not show Torii diagnostics, a readable firmware/kernel version or a PCB revision. Rev A identification and successful recovery come from the user's surrounding report, not the menu photograph. Image-specific reuse permission was not located, so the reference remains at its original source.

<a id="16908"></a>
## [16908] Known reports and remaining limits

The independent Rev A report remains a compatibility failure even though recovery succeeded. A separate user could not display ordinary artwork; the author's answer requires conversion to Torii's native assets. Neither report establishes the behavior of all boards or games.

The developer attributes save fixes, backup durability and in-game behavior to the project. This guide did not reproduce power-loss testing, run regression tests, inspect every game, install a binary or establish independent Rev B compatibility. No ROMs, artwork packs, music or release binaries were fetched. Source inspection for this profile covered ordinary save/artwork paths and metadata, with current documentation kept separate from the tagged release.

<a id="16909"></a>
## [16909] Sources and verification

- [Original repository and developer](https://github.com/ErikBavenstrand/torii-kernel), [pinned current README](https://github.com/ErikBavenstrand/torii-kernel/blob/8a43cdf75247bc1b49cac6afeeb45e0e47ddbf7f/README.md), [v1.0.0 release](https://github.com/ErikBavenstrand/torii-kernel/releases/tag/v1.0.0), [release API metadata](https://api.github.com/repos/ErikBavenstrand/torii-kernel/releases/latest), and [changelog](https://github.com/ErikBavenstrand/torii-kernel/blob/8a43cdf75247bc1b49cac6afeeb45e0e47ddbf7f/CHANGELOG.md).
- [Original announcement and support thread](https://gbatemp.net/threads/torii-a-custom-kernel-for-the-ez-flash-omega-de.686735/): first post November 20, edited December 15; posts 7, 10 and 12 distinguish failure, author advice and later recovery.
- Tagged ordinary source: [save slots](https://github.com/ErikBavenstrand/torii-kernel/blob/4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28/source/saveslot.h), [game-save records](https://github.com/ErikBavenstrand/torii-kernel/blob/4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28/source/gamesave.h), [artwork keys](https://github.com/ErikBavenstrand/torii-kernel/blob/4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28/source/artkey.h), [artwork display](https://github.com/ErikBavenstrand/torii-kernel/blob/4e3fdd0806f8f0d7ebd09c329e5277a7d2554c28/source/boxart.h), and [official stock save-directory definition](https://github.com/ez-flash/omega-de-kernel/blob/main/source/ez_define.h#L44).

Checked **2026-12-29** through the public GitHub connector and readable forum page. Direct forum-post links returned access errors while the complete thread exposed their text; the ledger records that distinction. [Claim records](../Research/Claims/torii.json) identify evidence classes and limitations. [Save management](../../Docs/Save.md), [themes](../../Docs/Theme_Files.md) and the [original DE model](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md) retain their own stock/custom scope.
