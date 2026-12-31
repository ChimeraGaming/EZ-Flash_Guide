<a id="17100"></a>
# [17100] Oxygen for EZ-FLASH Air

[Community directory](README.md#1515) | [EZ-FLASH Air](../../Models/GBA/2025_EZ-Flash_Air.md) | [Air save procedure](../../Models/GBA/2025_EZ-Flash_Air.md#20828)

Applicable hardware: EZ-FLASH Air, with the firmware-specific limits below. Oxygen is an unofficial replacement kernel/menu. It is not an official low-level firmware release. Original developer documentation and release metadata reviewed 2026-12-30; no executable or hardware was tested for this guide.

[17101 Identity](#17101) | [17102 Files and prerequisites](#17102) | [17103 Saves and rollback](#17103) | [17104 Features and limits](#17104) | [17105 Sources](#17105)

<a id="17101"></a>
## [17101] Project and release identity

| Field | Checked record |
| --- | --- |
| Author/source | [CouchCoOpRedux/GBA-Oxygen][repo] |
| Latest observed release | [Beta 1][release], a prerelease published 2026-12-06 at 02:46:40 UTC |
| Author's physical test scope | Daily use on one author-identified Rev.Air cartridge with FW3/K1.04 |
| FW5/K1.06 build | Offered, but explicitly not tried on a real cartridge by the author |
| Licensing | Repository declares Apache-2.0; [NOTICE][notice] attributes its dependencies and included vendor material |

These are original developer statements, not an independent test matrix. They do not qualify original Omega, original DE, separate BLUE or every Air hardware batch. Planned ports do not establish additional supported cartridges. [Pinned README, opening beta warning][readme].

<a id="17102"></a>
## [17102] Exact files and installed-firmware prerequisites

Read the installed FW/K values on stock Air's **HELP/question-mark page** before selecting a build. A kernel file on the SD card, or a prep tool's identification of that file, does not establish the firmware actually installed on the cartridge. Review the [Air installation precautions](../../Models/GBA/2025_EZ-Flash_Air.md#20821) separately before changing kernels.

| Installed configuration | Developer's documented path | Limit |
| --- | --- | --- |
| FW3/K1.04 | Construct the kernel using the author's instructions and the matching official 1.04 file already held by the user; the release offers `oxygen-beta1.gba` and `oxygen-sdprep.html` | This is the author's one-unit test configuration; no construction or installation was performed here |
| FW5/K1.06 | The release offers `oxygen-beta1-firmware5-ezairkernel.bin`, which its instructions name `ezairkernel.bin` for Air installation | The author explicitly leaves this physical path untested |
| Other installed versions or cartridges | No qualification established by this release | Do not substitute another firmware lane or another model's binary |

Preserve the current kernel, ordinary saves and card files externally before trying the beta. Complete any pending stock backup first; a last-used Mode B LINK save needs the [Air's explicit export](../../Models/GBA/2025_EZ-Flash_Air.md#20828). Follow the exact selected release's instructions. No accepted-source-version matrix, firmware downgrade or interrupted-update recovery is established here. [Release requirements][release], [current installation text][readme-install].

<a id="17103"></a>
## [17103] Save layout and return to stock

Oxygen documents ordinary save backups in root **`SAVER/`**, shared with stock Air. Its settings and support files use **`OxygenUI/`**. The Beta 1 save-backup preference, On boot or Ask first, is Oxygen's own setting; the stock setting is left separate. [README save/layout sections][readme], [Beta 1 changelog][changelog].

The author requires a separate handoff before returning to the official kernel:

1. Re-enter Oxygen after playing and complete the pending save backup.
2. Power off and preserve the current `SAVER/`, `OxygenUI/` and other card files externally, including newer progress.
3. In Oxygen, run **Settings > Official kernel > Prepare** and read its warnings before replacing the kernel.
4. Follow the author's matching official-kernel return instructions, retaining the backups until progress and the game list are checked.

Prepare places the game list and save note where the official menu expects them. Copying SD files alone is not the documented substitute. With gaps in NOR, the author warns that stock K1.04 may see only the entries before the first gap and must not be used to install/delete over hidden entries. This handoff is developer-documented, not independently verified physical rollback, firmware downgrading or repair. [README return instructions][readme-install], [changelog's Prepare and gap warnings][changelog].

Beta 1 displays the official **Mode B** setting but directs changes to the official menu. Follow the handoff above before changing kernels, and retain the [Air Mode A/B save-transition procedure](../../Models/GBA/2025_EZ-Flash_Air.md#20828). Oxygen's menu does not establish a new Mode B hardware capability. [Beta 1 changelog][changelog].

<a id="17104"></a>
## [17104] Features and qualification limits

The developer documents a graphical library, SD browser/file operations, label files, reset/cheat addons and additional NOR management. These optional-kernel features do not change stock Air's feature table or establish compatibility with every game, emulator or firmware. [README features][readme].

Cart health, repair, surface-test and memory-avoidance features are author descriptions. The surface test **writes flash and consumes erase cycles**; it is not a read-only inspection. Computer fixtures and a single author's cartridge do not establish successful physical repair, a failed-chip diagnosis, lifetime improvement or a complete recovery matrix. The lower/upper-memory labels do not independently identify fitted chips or a production-wide BOM. No implementation or hardware test was performed for this profile. [README features/safety][readme], [versioned changelog][changelog].

The release's files and browser prep tool were not downloaded or executed. No artwork, music, cheat or demonstration pack was acquired. The project's code license is not treated as a separate grant for every vendor/support/media component; retain the original [NOTICE][notice] and dependency licenses.

<a id="17105"></a>
## [17105] Sources and remaining gaps

- [Original repository][repo] and [Beta 1 release][release]: author, prerelease/publication metadata, exact asset names and firmware-lane limits.
- [Tag-pinned README][tag-readme] at `412106a1c78623a739fcbd3b9e443cc2f48ccaac`: release-era text. Its generic download names differ from the currently listed versioned asset names.
- [Current pinned README][readme] and [changelog][changelog] at `a36125590ac133b176cb414838d862fa3802fb63`: later installation/prep wording, save paths, pending-save and Prepare requirements. Current source prose is not proof that compiled release payloads changed.
- [NOTICE][notice]: original developer attribution and dependency context.
- [Stock Air installation precautions](../../Models/GBA/2025_EZ-Flash_Air.md#20821): update steps and NOR requirements, separate from the installed-version inspection above.

Release metadata and source text were inspected; no source/payload equivalence was established. Open questions include the FW5 build's physical behavior, broader board/game coverage, successful real rollback, accepted installed-source versions and independently repeated save/Mode B results. Health/repair labels are not substituted for the missing component evidence or hardware tests.

[repo]: https://github.com/CouchCoOpRedux/GBA-Oxygen
[release]: https://github.com/CouchCoOpRedux/GBA-Oxygen/releases/tag/beta-1
[readme]: https://github.com/CouchCoOpRedux/GBA-Oxygen/blob/a36125590ac133b176cb414838d862fa3802fb63/README.md
[readme-install]: https://github.com/CouchCoOpRedux/GBA-Oxygen/blob/a36125590ac133b176cb414838d862fa3802fb63/README.md#installing
[tag-readme]: https://github.com/CouchCoOpRedux/GBA-Oxygen/blob/412106a1c78623a739fcbd3b9e443cc2f48ccaac/README.md
[changelog]: https://github.com/CouchCoOpRedux/GBA-Oxygen/blob/a36125590ac133b176cb414838d862fa3802fb63/CHANGELOG.md
[notice]: https://github.com/CouchCoOpRedux/GBA-Oxygen/blob/a36125590ac133b176cb414838d862fa3802fb63/NOTICE
