<a id="17300"></a>
# [17300] TheMechanix's Air Kernel Fix

[Community directory](README.md#1513) | [EZ-FLASH Air](../../Models/GBA/2025_EZ-Flash_Air.md#20819)

Applicable model: **EZ-FLASH Air already on FW5/K1.06**, as required by the author. This is unofficial replacement-kernel documentation, not a manufacturer firmware release or independently tested repair. Original discussion and pinned repository documents reviewed **2027-01-02**.

[17301 Identity and prerequisite](#17301) | [17302 Save claims](#17302) | [17303 Testing limits](#17303) | [17304 Preservation and return](#17304) | [17305 Sources](#17305)

<a id="17301"></a>
## [17301] Identity and installed-version requirement

| Field | Source observation |
| --- | --- |
| Author/project | TheMechanix; [The-Mechanix/ezairkernel][repo] |
| Required installed baseline | Author's thread and README explicitly require **FW5/K1.06** |
| Observed source pin | `50d4f0c54d0237aeec23cecbfd7ce00885b729e8`, committed December 6, 2026 at 03:10:23 UTC |
| File name | `ezairkernel.bin`; the earlier January 2 review recorded metadata only, while a later same-day follow-up verified the pinned file's byte identity below |
| Distribution scope | Forum displays `ezairkernel.zip`; the checked GitHub releases collection is empty, which does not exclude forum or other distribution |
| Repository license | Declared Apache-2.0; this is not a separate grant for every bundled/vendor media component |

Read installed versions on stock Air's **HELP page**. A file on the card does not establish the cartridge's installed firmware. No lower-firmware acceptance range, downgrade or additional cartridge target is qualified. [Original post][forum], [pinned README][readme].

<a id="17302"></a>
## [17302] Author-documented save changes

The README describes checked save replacement, retained pending-save flags after failed backup, three previous save versions and Mode B save-handling changes. These are attributed custom-kernel claims, not newly verified stock faults or tested data-loss prevention.

| Software family | Documented extension |
| --- | --- |
| GBA | `.sav` |
| GB/GBC emulator | `.ssv` |
| NES emulator | `.nsv` |

The author describes importing matching progress from an older `.esv` while retaining the original. Exact custom save directories, all conversion/state/RTC compatibility and compiled behavior were not established here. Preserve complete originals rather than renaming containers as a substitute for conversion. [README save claims][readme].

<a id="17303"></a>
## [17303] Testing and feature limits

The author says the build is tested and working, but supplies no identified console/PCB specimen or reproducible hardware matrix in the inspected thread. The last loaded reply asks about lower firmware; no answer appears among its five post bodies.

The earlier **January 2, 2027** documentary checkpoint did not download payloads. A later same-day static follow-up retained the [pinned repository file][kernel-file]: **2,123,424 bytes**, SHA256 `d22deaca7a14a00fd181e4ab17b8d2f87565c0adb6cf2c7dd2c9b23716b15ffa`, with Git blob `e0bc08af8eb8b2a1cb353724c298e87332ebc1e4` matching the [API directory record][kernel-metadata].

This establishes that committed file's identity only. The README's Satoru/PocketNES claims, the forum ZIP's contents, a matching build from source, runtime behavior, physical installation and rollback remain unverified. No version strings, implementation or embedded assets were inspected; no program was built or executed. Kernel changes do not establish a hardware repair, fitted component or FPGA fix. [Thread][forum], [source snapshot][readme].

<a id="17304"></a>
## [17304] Preserve progress before changing kernels

Keep the working stock package and external card/save copies. Complete any pending stock backup first; a last-used Mode B LINK game needs its [explicit export](../../Models/GBA/2025_EZ-Flash_Air.md#20828). The author's FW5 requirement does not replace the official [FW5/K1.06 NOR migration instructions](../../Models/GBA/2025_EZ-Flash_Air.md#20821).

The inspected project documents do not establish a validated return-to-stock or custom-save handoff. Keep newer custom progress separately and do not borrow Oxygen's Prepare procedure or DSSMM's conversion claims for this project.

<a id="17305"></a>
## [17305] Sources and outstanding qualification

- [Original five-post thread][forum]: author statements, required baseline, displayed attachment name and unanswered lower-firmware request. Displayed December 5/7, 2026 dates are not converted to UTC instants.
- [Pinned README][readme] and [LICENSE][license]: original document bytes match their repository Git blob identities; source documentation is distinct from compiled-payload verification.
- [Committed kernel file][kernel-file] and [pinned API record][kernel-metadata]: later January 2 static file identity check; no source-build correspondence, runtime or hardware qualification.
- [GitHub releases collection][releases]: empty at this review, not evidence that no distribution exists elsewhere.

Remaining questions include forum-ZIP equivalence, build/version identity, source-to-binary functional correspondence, installed-source acceptance, physical test matrix, custom save-directory/conversion details and a tested rollback. Existing Air, Oxygen and DSSMM histories retain their separate qualifications.

[repo]: https://github.com/The-Mechanix/ezairkernel
[forum]: https://gbatemp.net/threads/ez-flash-air-kernel-fix.687280/
[readme]: https://github.com/The-Mechanix/ezairkernel/blob/50d4f0c54d0237aeec23cecbfd7ce00885b729e8/README.md
[license]: https://github.com/The-Mechanix/ezairkernel/blob/50d4f0c54d0237aeec23cecbfd7ce00885b729e8/LICENSE
[releases]: https://api.github.com/repos/The-Mechanix/ezairkernel/releases?per_page=10

[kernel-file]: https://github.com/The-Mechanix/ezairkernel/blob/50d4f0c54d0237aeec23cecbfd7ce00885b729e8/ezairkernel.bin
[kernel-metadata]: https://api.github.com/repos/The-Mechanix/ezairkernel/contents/?ref=50d4f0c54d0237aeec23cecbfd7ce00885b729e8
