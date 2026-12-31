<a id="0820"></a>
# [0820] NES, Master System, and GB emulation

[Return to Index](../README.md) | [Previous Section](../Docs/Homebrew.md) | [Next Section](Cheats.md)

Applicable models: GBA carts for GBA-hosted emulators; DS carts need DS-targeted software. Related: [native versus emulated](../Docs/Gameplay.md#0801), [save formats](../Docs/Save.md#0706). Reviewed 2026-12-29.

<a id="0821"></a>
## [0821] Select an emulator and workflow

| System | GBA-hosted software | Workflow |
| --- | --- | --- |
| NES | PocketNES, including embedded builds in supported kernels | Raw `.nes` launch where the kernel implements it; otherwise a documented `.gba` bundle. |
| GB/GBC | Goomba/Jagoomba Color | Embedded launch on supported modern kernels or a standalone wrapper. |
| GB/GBC | [Satoru](../Resources/Community/Satoru.md) | Community GBA emulator; standalone exact-cart builds and versioned Multi-Patcher. Its DSSMM integration has a separate release version. |
| Master System / Game Gear | SMSAdvance | Documented standalone bundle or a custom kernel with that plugin. |

Original sources: [PocketNES information](https://www.dwedit.org/dwedit_board/viewforum.php?id=1), [Jagoomba Color](https://github.com/EvilJagaGenius/jagoombacolor), [SMSAdvance](https://www.smspower.org/forums/7813-SMSAdvance), [SimpleLight plugin list](https://github.com/Sterophonick/SimpleLight). Historical workflow references: [PocketNES GameBrew](https://www.gamebrew.org/wiki/PocketNES_GBA), [SMSAdvance GameBrew](https://www.gamebrew.org/wiki/SMSAdvance_GBA).

<a id="0822"></a>
## [0822] Embedded and standalone setup

For a supported embedded emulator:

1. Check the cartridge's kernel release notes for the emulator version.
2. Copy a supported uncompressed file, such as `.nes` or `.gbc`, to the card.
3. Launch it from the kernel. If unsupported, do not merely rename it `.gba`.
4. Read the emulator menu controls, saving procedure, and compatibility limits.
5. Export a test save before committing long play sessions.

For a standalone wrapper:

1. Obtain the emulator and builder from its developer.
2. Add games you are entitled to use using the documented builder.
3. Keep the complete output within the cart's program-memory limit.
4. Launch the resulting `.gba` and test ordinary save persistence.
5. Keep each source game and wrapper version so an emulator-specific save can be extracted later.

A computer or another device capable of running the builder/file tools is needed for building. It is not needed for every embedded launch. Mobile browsers/file managers can perform some setup tasks; the previous absolute “computer required” rule was too broad.

<a id="0823"></a>
## [0823] Compatibility and saves

Expect unsupported mappers, timing differences, sound differences, display scaling, and incomplete special hardware. GB link trading through GBA emulation is not equivalent to native Junior link support. An emulator on a PC having higher compatibility does not predict a GBA-hosted emulator's results.

Follow the exact emulator build's saving procedure, then the cartridge's SD write or backup procedure. **Do not assume that choosing Exit flushes every emulator.** The manufacturer manual bundled with Omega 1.10 instructs users of its stock emulator to open the L+R menu, wait 2–3 seconds, then power off, and explicitly says not to choose Exit. A custom emulator such as Satoru has its own instructions. See [Omega's source-backed workflow](../Models/GBA/2018_EZ-Flash_Omega.md#20626).

Multiple games in one Goomba wrapper share a container with finite allocation. A “memory full” message can refer to that container even when the SD has free space. Preserve it and use [Goomba Save Manager](https://github.com/libertyernie/goombasav) where compatible. See [issue #7](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/7) for the reported symptom, not a confirmed general fix.

For Satoru, use its own [save and migration instructions](../Resources/Community/Satoru.md#1584). Newer save keys, direct versus compressed storage, game-specific timing and known save failures make a universal Goomba conversion or shutdown rule unreliable.
