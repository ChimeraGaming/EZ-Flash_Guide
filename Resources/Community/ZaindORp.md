<a id="17200"></a>
# [17200] ZaindORp's enhanced original-DE kernel

[Community directory](README.md) | [Original Omega DE](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md) | [Original-DE save handling](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20726)

Applicable hardware: **original EZ-FLASH OMEGA Definitive Edition**. The author explicitly excludes the separate blue **EZODE-B**. This is an unofficial replacement kernel/menu; it is not a new official FPGA-firmware release. Documentary sources reviewed January 1, 2027; no compiled kernel, theme/plugin pack or hardware was tested.

[17201 Identity](#17201) | [17202 Files and qualification](#17202) | [17203 Saves and NOR handoff](#17203) | [17204 Themes and plugins](#17204) | [17205 Sources and limits](#17205)

<a id="17201"></a>
## [17201] Project and release identity

| Field | Reviewed record |
| --- | --- |
| Author/source | [ZaindORp / orzgithub][repo], linked by the author's [original GBAtemp post][thread] |
| Latest listed release | [Stable version 8 based on official kernel 1.06][release], tag `Stable_v8_k1.06`, published June 14, 2026 at 09:02:46 UTC |
| Listed kernel asset | `M8K106_ezkernelnew.bin`, 1,317,232 bytes in GitHub release metadata |
| Hardware target | Original DE; separate BLUE excluded. The README also says the author does not own original Omega and will not make a version for it |
| Licensing | Repository [LICENSE][license] is Apache-2.0. A separate skin release assigns its resources to their contributor and requires separate permission for reuse |

“Stable” is the developer's release label, not this guide's hardware certification. The listed asset was not downloaded, hashed or compared with the official binary. A shared 1.06 base label does not establish identical bytes, a new FPGA version or a minimum accepted installed version. [Release metadata][release].

<a id="17202"></a>
## [17202] Exact files and hardware qualification

Keep the complete existing card, ordinary saves, current kernel and source copies of NOR programs externally before changing menus. Complete the [original-DE pending save backup](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20726) first; a last-used Mode B LINK game needs its [explicit save export](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20728). The author's `L`-at-boot option skips backup and can discard the latest progress; it does not complete a pending backup.

Use the selected release's instructions alongside the [original-DE installation precautions](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20721). Do not substitute an Omega, Air or BLUE binary. The inspected README/release text does not provide a complete console, revision, installed-firmware or SD-card test matrix. The [October 11, 2024 issue 5][issue5] self-identifies Rev.B/FW7/K1.05 while reporting unresponsive buttons in custom settings. That is an unresolved historical user report, not a known-working Rev.B qualification or proof of a defect in version 8.

<a id="17203"></a>
## [17203] Save layout and return to another kernel

The author aims to preserve the stock directory layout by default, unlike SimpleDE's `/SYSTEM/` organization. Optional backup copies and holding `L` to skip backup are documented features. [Pinned README][readme], [author's folder-layout reply][layout].

**Version 8 source path:** the tagged [folder definitions][folders] name `/SAVER` for saves and `/SAVER/BACKUP` for optional backup copies. The ordinary [backup routine][backup-source] uses that backup-folder definition and constructs a `.bak` name beneath it. This differs from `/SAVE/BAK` in the current forum opening post; the README does not name the optional backup directory. These are inspected source definitions, without a matching-source build or physical save test. Preserve the entire card and existing `SAVER/`; a backup copy is not automatically the newest pending save.

Version 8 documents optional NOR management that can remove a middle entry and reuse the space. The author expressly warns that other kernels may then fail to see NOR content. Retain saves and original program files before enabling it. Replacing the menu alone does not establish that another kernel can read the altered NOR catalog. No automatic preparation/export tool, safe firmware downgrade, complete rollback or interrupted-write recovery is qualified by the inspected documentation. [Release notes][release], [pinned README][readme].

<a id="17204"></a>
## [17204] Themes, plugins and source conflicts

The author documents plugins in root `/PLUGINS/` and switchable resource-based themes. These are features of this custom kernel, not stock `.skn` support. The version 8 [built-in theme classifier][theme-source] compares `.ezodetheme` without case sensitivity, agreeing with the README rather than the forum's shorter `.odetheme` spelling. Earlier plugin lookup can take precedence; this is not a claim about arbitrary user plugins or proof that renaming an incompatible file converts it. Keep the selected release's working files and external backups. [Pinned README][readme], [original post][thread].

The README describes editing `image.bin` with UniversalSkinner. No editor, theme or plugin payload was acquired or run here. [The separately published gnatydnac skin collection][skins] has its own attribution and reuse warning; the repository's software license is not treated as permission for every skin, emulator, font or media component.

<a id="17205"></a>
## [17205] Sources and remaining limits

- [Version 8 release][release]: developer label, publication timestamp, original-DE-only target and one asset metadata row. No received-payload identity is claimed.
- [README at the current pinned commit][readme], `b78a023ffca0298cd671353b095db2ae9b1188ec`, and [README at the version 8 tag][tag-readme]: their retrieved text is identical. This is source-text comparison, not compiled-payload equivalence.
- [Original thread][thread], first page: author identity, backup/skip/NOR cautions and directory/theme wording. Actual links to pages 2 and 3 were inaccessible to the text reader; no complete-thread review is claimed.
- [Issue collection][issues]: five issue bodies and all three advertised comments read. [Issue 1's author reply][build-reply] distinguishes this fork's build output from the stock resource-linking workflow; no build was performed. Issue 5 supplies no board photo or successful revision test.
- [Repository license][license] and [separate skin-release notice][skins]: distinct source and contributed-resource statements.
- Version 8 tagged source: [save-folder definitions][folders], [ordinary backup destination][backup-source] and [built-in theme classifier][theme-source]. Only these benign file-path/UI details were inspected; no updater, protection logic, source build or physical test was performed.

The tagged source narrows the backup-directory and built-in theme-extension questions. Exact revision/firmware qualification, compiled-file identity or equivalence to that source, restored-progress results across menu changes, and return from the optional NOR layout remain open. No fitted component, physical capacity, repair outcome or new hardware feature follows from this software profile.

[repo]: https://github.com/orzgithub/omega-de-kernel_ZaindORp
[thread]: https://gbatemp.net/threads/yet-another-enhanced-ez-omega-d-e-kernel.657315/
[release]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/releases/tag/Stable_v8_k1.06
[readme]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/blob/b78a023ffca0298cd671353b095db2ae9b1188ec/README.md
[tag-readme]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/blob/Stable_v8_k1.06/README.md
[license]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/blob/b78a023ffca0298cd671353b095db2ae9b1188ec/LICENSE
[skins]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/releases/tag/Skins4kernel_gnatydnac
[layout]: https://gbatemp.net/threads/yet-another-enhanced-ez-omega-d-e-kernel.657315/
[issue5]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/issues/5
[issues]: https://api.github.com/repos/orzgithub/omega-de-kernel_ZaindORp/issues?state=all&per_page=100
[build-reply]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/issues/1#issuecomment-1519077615
[folders]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/blob/Stable_v8_k1.06/source/ez_define.h#L46-L47
[backup-source]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/blob/Stable_v8_k1.06/source/ezkernelnew.c#L2008-L2028
[theme-source]: https://github.com/orzgithub/omega-de-kernel_ZaindORp/blob/Stable_v8_k1.06/source/ezkernelnew.c#L1867-L1869
