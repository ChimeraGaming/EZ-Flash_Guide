<a id="16660"></a>
# [16660] Robert1991 BLUE RTS loading patch

[Return to Index](../../README.md#0000) | [Community Directory](README.md) | [Blue B model](../../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md) | [Save reference](../../Docs/Save.md)

Maintainer: **Robert1991** on GitHub. Applicable hardware: **blue EZODE-B only**, based on stock K1.02/FW3. Release/documentation rechecked 2026-12-30; earlier binary/resource inspection remains dated December 29. This is optional community software; its author's hardware reports and this guide's static inspection are identified separately.

[16661 Identity and release](#16661) | [16662 Actual patch](#16662) | [16663 Compatibility](#16663) | [16664 Test limits](#16664) | [16665 Installation](#16665) | [16666 Backup and revert](#16666) | [16667 Building](#16667) | [16668 Licenses](#16668) | [16669 Sources](#16669) | [16670 Verification](#16670)

<a id="16661"></a>
## [16661] Author connection and exact release

The [public Reddit announcement](https://www.reddit.com/r/flashcarts/comments/1ycvgcd/rts_load_fix_for_the_blue_ezflash_omega/) by **u/endgegener** directly links [Robert1991/ezbluekernel](https://github.com/Robert1991/ezbluekernel). GitHub identifies it as a fork of the manufacturer's `ezflash-team/ezbluekernel`. These are the observed public project identities; no legal-name identification is implied.

Release **`k1.02-fw3-rts1`** was published **2026-12-04 at 18:08:29 UTC**. Its asset is `ezbluekernel.bin`, 2,124,252 bytes. The downloaded file's SHA-256 matches the release API's published digest:

```text
ff8e99367b7533abeb6b0034222dcf438d3ab692d75df4657b9fc5bcc160b798
```

[Original release and test list](https://github.com/Robert1991/ezbluekernel/releases/tag/k1.02-fw3-rts1). The release tag identifies this modification more precisely than a stock K1.02/FW3 label alone. The current published asset metadata still matches the existing cached file's 2,124,252-byte size and SHA-256. This recheck does not establish a reproducible source build.

<a id="16662"></a>
## [16662] What the source actually changes

The functional patch moves one default RTS scratch address in `source/gba_rts_patch.s` from `0x0203FE00` to `0x0203FE20`. The same commit corrects an include's letter case in `draw.c` and adds Linux build scripts/documentation. It does not replace all saving logic or establish a general sleep fix. [Exact patch commit](https://github.com/Robert1991/ezbluekernel/commit/23e5ae363ab151a817441673198ed765177ac631).

Static inspection found the released updater's resource suffix, beginning at offset `0x100000`, byte-identical to the official BLUE source's `image.bin`. Its embedded firmware block remains the stock FW3 resource. This guide did not rebuild the program or test whether the address change resolves a particular game on hardware.

<a id="16663"></a>
## [16663] Compatibility boundary

| Hardware/software | Documented scope |
| --- | --- |
| Blue board marked `EZODE-B`, stock K1.02/FW3 base | Intended target |
| Original DE Rev.A or Rev.B, marked `OMEGA DE` or `EZODE` | Different updater family; excluded |
| Original OMEGA or Air | Outside this build's target |
| SD launch with addons, sleep unused | Author's expressly qualified successful path |
| NOR states or waking from sleep | Not established as fixed |

A stock game save in `SAVER/` and a cartridge save state in `RTS/` serve different purposes. This project addresses an RTS loading symptom. It does not document a fix for every native EEPROM save problem, including the separate Donkey Kong Country 1 report on the [model page](../../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20940).

<a id="16664"></a>
## [16664] Successful tests and unresolved paths

The release lists successful creation/loading tests for Super Mario Advance 4, Donkey Kong Country 3, Kirby & the Amazing Mirror, Wario Land 4 and Crash Bandicoot: The Huge Adventure. Those are **maintainer-reported sample tests**, not an independently repeated compatibility matrix. [Release](https://github.com/Robert1991/ezbluekernel/releases/tag/k1.02-fw3-rts1).

The linked Reddit post is more precise about limits: SD launches with addons and sleep left unused worked on the author's cartridge; NOR state saving remained unreliable, while NOR state loading and sleep wake still needed testing. Retain that narrower qualification even when the release's shorter summary sounds broader. No claim follows for every state file, game version, console or blue production batch. [Author's report](https://www.reddit.com/r/flashcarts/comments/1ycvgcd/rts_load_fix_for_the_blue_ezflash_omega/).

The repository's GitHub issue tracker is **disabled** in the December 30 metadata (`has_issues: false`). An empty issue listing is therefore not evidence of zero bugs. The linked author announcement invites reports identifying the game and SD-versus-NOR launch path; retain its unresolved NOR/sleep limits. [Repository metadata](https://api.github.com/repos/Robert1991/ezbluekernel), [author feedback request](https://www.reddit.com/r/flashcarts/comments/1ycvgcd/rts_load_fix_for_the_blue_ezflash_omega/).

<a id="16665"></a>
## [16665] Installation changes the kernel

Installing this binary replaces the cartridge kernel. Identify `EZODE-B`, finish pending FRAM backup, preserve the full card including `SAVER/` and `RTS/`, and retain official K1.02/FW3 externally. The developer specifies copying `ezbluekernel.bin` to root, safely ejecting, inserting with power off, holding `R` at startup and completing the normal updater with reliable power. Test disposable progress first. [Pinned installation instructions](https://github.com/Robert1991/ezbluekernel/blob/d3549226778a7a9477a942b2b67b15f4f638a15c/README.md#install-on-ezode-b).

The procedure was reviewed without executing or physically testing it.

<a id="16666"></a>
## [16666] Backup, restoration and reverting

Keep a dated stock backup separate from files subsequently created under the community kernel. A successful load of one state does not establish compatibility of every preexisting state. Finish the active cartridge save backup before importing older files, so pending internal data does not overwrite the copy you intend to restore. [Save restoration](../../Docs/Save.md#0704).

To return to stock, use the retained official **blue K1.02/FW3** `ezbluekernel.bin` and its documented normal update procedure, then test a copied ordinary save. This is same-model kernel replacement, not a recommendation to downgrade firmware or use another device's dump. The community resource image matches stock FW3, but a physical rollback test was not performed. No complete state-conversion or guaranteed recovery procedure is documented by this project. [Blue update reference](../../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20921).

<a id="16667"></a>
## [16667] Building and packaging

Developer builds use devkitARM r53; Linux adds Wine, pinned GBA support files and a locale requirement. The author reports newer toolchain attempts produced broken NOR behavior. Those build conditions were not reproduced here. [Pinned build instructions](https://github.com/Robert1991/ezbluekernel/blob/d3549226778a7a9477a942b2b67b15f4f638a15c/README.md#build-on-linux).

<a id="16668"></a>
## [16668] Credits and licenses

The fork retains EZ-FLASH's BLUE ancestry and Apache-2.0 top-level license. Its documentation qualifies inherited components, miniLZO, toolchain notices and unresolved separate vendor-binary licensing. Preserve those distinctions when redistributing. [Pinned license notes](https://github.com/Robert1991/ezbluekernel/blob/d3549226778a7a9477a942b2b67b15f4f638a15c/README.md#licensing), [license](https://github.com/Robert1991/ezbluekernel/blob/d3549226778a7a9477a942b2b67b15f4f638a15c/LICENSE).

<a id="16669"></a>
## [16669] Reproducible sources

- [Original Reddit announcement](https://www.reddit.com/r/flashcarts/comments/1ycvgcd/rts_load_fix_for_the_blue_ezflash_omega/): direct project link and the exact SD/NOR/sleep test boundary.
- [Release `k1.02-fw3-rts1`](https://github.com/Robert1991/ezbluekernel/releases/tag/k1.02-fw3-rts1): publication, asset and maintainer test list.
- [Patch commit `23e5ae36`](https://github.com/Robert1991/ezbluekernel/commit/23e5ae363ab151a817441673198ed765177ac631): actual address change and build-support edits, December 4, 2026.
- [README at reviewed commit `d3549226`](https://github.com/Robert1991/ezbluekernel/blob/d3549226778a7a9477a942b2b67b15f4f638a15c/README.md): target, build, installation and licensing limits.
- [Manufacturer source base](https://github.com/ezflash-team/ezbluekernel/commit/109f1a050d9c35008379ce61ae40d05dc528c614): BLUE architecture and unchanged resource image.

<a id="16670"></a>
## [16670] Last verified date

**2026-12-30** for current release/README/commit metadata, issue-tracker status and rehashing the existing cached asset against the current published digest. The public project connection, actual commit diff, original asset download and resource-image equivalence were checked December 29. Current head remains `d3549226778a7a9477a942b2b67b15f4f638a15c`; the sole reviewed release remains `k1.02-fw3-rts1`. Maintainer hardware claims were not independently reproduced, and no source rebuild or physical rollback test was performed. No software was executed or cartridge flashed. The patch is not documented as a universal fix.
