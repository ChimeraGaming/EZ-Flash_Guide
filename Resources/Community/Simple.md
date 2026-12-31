<a id="1520"></a>
# [1520] SimpleLight and SimpleDE

[Return to Index](../../README.md#0000) | [Community Directory](README.md) | [Previous Section](README.md#1519) | [Next Section: DS Style](DS_Style.md)

Applicable Models: original Omega for SimpleLight; original Omega Definitive Edition for the distinct SimpleDE project. Source and release metadata rechecked 2026-12-30.

[1521 SimpleLight](#1521) | [1522 SimpleDE](#1522) | [1523 Installation and evidence](#1523)

<a id="1521"></a>
## [1521] SimpleLight for original Omega

| Field | Record |
| --- | --- |
| Author | Sterophonick; credits include kuwanger for PogoShell and Veikkos for save-backup work |
| Original source | [Sterophonick/SimpleLight](https://github.com/Sterophonick/SimpleLight) |
| Developer's release/instructions thread | [Original Simple thread](https://gbatemp.net/threads/new-theme-for-ez-flash-omega.520665/) |
| Hardware | Original EZ-Flash Omega only; a different project targets original DE |
| Base | Official Omega kernel source with community interface/plugin changes |
| Features documented | Light/dark presentation, additional emulator/plugin file handling and save-backup functionality |
| Files/layout | Original-Omega updater; Simple's documented `SYSTEM`/`BACKUP` layout differs from stock |
| Maintenance observation | Repository not marked archived; latest observed commit 2026-03-19. No GitHub release entry was returned by the release API |

The README's extension list does not prove every plugin is bundled or compatible in every package. Read the complete selected package's important-instructions file. Do not infer an installed emulator version from a generic list copied between releases.

The current source head, [`9860445`](https://github.com/Sterophonick/SimpleLight/commit/986044529549f6e6f776d10f547f729dba4704f6), removes `source/pocketnes.h`. The README still contains older emulator descriptions and a `.nes` extension entry. This records a source-tree change, not the contents of a GBAtemp download or proof that a separately supplied NES plugin works. No GitHub release entry was returned in the December 30 recheck.

<a id="1522"></a>
## [1522] SimpleDE for original Omega DE

| Field | Record |
| --- | --- |
| Author | Sterophonick, with upstream/component contributors credited in the source |
| Original source | [Sterophonick/omega-de-kernel](https://github.com/Sterophonick/omega-de-kernel) |
| Hardware | Original Omega Definitive Edition; verify the package's supported revision and required stock firmware |
| Separate product exclusions | This is not a blue `EZODE-B` or Air release |
| Base | Official original-DE kernel source and Simple community changes |
| Important developer instruction | Use the official kernel to update original DE low-level firmware |
| Maintenance observation | Repository not marked archived; latest observed commit 2026-03-19. No GitHub release entry was returned |

The SimpleDE README retains original-Omega-like filename examples. **Those examples do not authorize cross-flashing an Omega file onto DE.** Follow the actual DE package's target, updater filename and accompanying instructions; [original DE model identification](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md) distinguishes revisions from DE B.

The current source head, [`b3cb2b4`](https://github.com/Sterophonick/omega-de-kernel/commit/b3cb2b49b313b4e9bae482057e5366c5bb3a515e), changes the interface credit to **SimpleDE v1.6**. That is a source version string, not an independently identified compiled release. The release API still returned no GitHub release entry on December 30; the selected package's instructions and actual files remain necessary.

<a id="1523"></a>
## [1523] Installation, rollback and evidence

Finish pending saves, copy the entire card and retain the working stock package before changing kernels. Preserve both the stock save path and the path required by the selected Simple package. After installation, test a new expendable save and confirm which directory receives it. A backup feature is not a replacement for external backups.

To return to stock, complete custom-kernel backup first, restore copies to the stock layout and install the correct model's stock kernel. Restoring a menu cannot by itself downgrade or undo a separate firmware update. Detailed common steps: [community migration checklist](README.md#1516) and [save restoration](../../Docs/Save.md#0704).

Evidence is original-developer documentation, not new hardware verification. The original READMEs and [commit histories](https://github.com/Sterophonick/SimpleLight/commits/master/) / [SimpleDE history](https://github.com/Sterophonick/omega-de-kernel/commits/main/) support the dated observations above. No general claim that these builds support Air, DE B or every original-DE firmware revision is made.
