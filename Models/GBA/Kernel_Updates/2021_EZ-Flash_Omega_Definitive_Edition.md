<a id="50700"></a>
# [50700] EZ-Flash Omega Definitive Edition Firmware and Kernel History

[Return to Index](../../../README.md) | [Previous Section: Model](../2021_EZ-Flash_Omega_Definitive_Edition.md) | [Next Section: Firmware Directory](../../../Docs/Firmware.md)

Applicable Models: EZ-FLASH OMEGA Definitive Edition; check board identity before updating. Related: [Saves](../../../Docs/Save.md), [Troubleshooting](../../../Troubleshooting/README.md). Reviewed 2026-12-30.

Release metadata: kernel 1.06; firmware Rev.A5 / Rev.B7; update file `ezkernelnew.bin`; archive `omegade-k1.06-fw7.zip`. Release date: Unknown exact publication date. The [actual manufacturer listing](https://www.ezflash.cn/download/), read in the ordinary browser on December 30, links the [manufacturer package](https://www.ezflash.cn/zip/omegade-k1.06-fw7.zip) and publishes its matching member checksum. The [retailer release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-Downloads.html) links the same current target but remains a secondary source. Automatic binary requests returned HTTP 403; the archived manufacturer ZIP was separately retrieved and its binary identity checked. A successful browser listing read is distinct from that binary-client access limit. No execution or hardware installation test was performed. Archive date labels are not independently verified publication dates.

Back up the active save through the working loader before copying SD files. Use the model page for full setup and save-transition instructions. Historical versions below are documentation, not a recommendation to downgrade. No complete downgrade matrix was verified.


<a id="50701"></a>
## [50701] Current Version

- Kernel: 1.06
- Rev A firmware: 5
- Rev B firmware: 7
- Update file: `ezkernelnew.bin`
- Supported hardware markings:
  - `OMEGA DE`
  - `EZODE`

[Retailer release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-Downloads.html)

[Official EZ-FLASH Downloads](https://www.ezflash.cn/download/)

[Official User Manual](https://www.ezflash.cn/omegade-en.pdf)

This page is for the original 2021 Omega Definitive Edition, including its Rev A and Rev B hardware revisions.

It is not for the separate [2026 Omega Definitive Edition B](../2026_EZ-Flash_Omega_Definitive_Edition_B.md).

---

<a id="50702"></a>
## [50702] Update Instructions

1. Confirm that the cartridge is an original Omega Definitive Edition.
2. Check the back of the board for `OMEGA DE` or `EZODE`.
3. Re-enter the working kernel in Mode A and complete the pending FRAM-to-SD save backup first. Then copy `SAVER`, `RTS` and the other readable microSD files to another device.
4. Download and extract the latest official package.
5. Place `ezkernelnew.bin` in the root of the microSD card.
6. Insert the microSD card into the cartridge.
7. Hold `R` while powering on the console.
8. Do not turn off the console during the kernel or firmware update.
9. Restart the console after the firmware update.
10. Confirm the installed kernel and firmware on the HELP page, marked with a question mark, after restarting as instructed.

The update package automatically installs the appropriate firmware for Rev A or Rev B hardware.

---

<a id="50703"></a>
## [50703] Version History

| Kernel | Firmware | Changes |
| --- | --- | --- |
| 1.06 | Rev A: 5 / Rev B: 7 | Optimized the NOR flash driver; carries the earlier Rev.B FW7 branch. |
| 1.05 | Rev A: 5 / Rev B: 7 | Updated the built-in GBC emulator to Jagoomba Color 0.5. The original 1.05 listing already records FW7 S98 `020`-suffix support for Rev.B. |
| 1.04 | Rev A: 5 / Rev B: 6 | Added addon support for Goodboy Galaxy 1.2 and updated FatFs to version 0.15. |
| 1.03 | Rev.A 5 / Rev.B 6 | Fixed graphical corruption and freezing affecting a small batch of Rev B cartridges; the shared bundle retains FW5 for Rev.A. |
| 1.03 | Firmware 5; maker explicitly lists both Rev.A/Rev.B | Fixed EEPROM saves on certain S71 chips. The maker says the kernel release is unchanged, but the complete updater bytes differ from the FW4 bundle. |
| 1.03 | Firmware 4 | Fixed Dragon Ball Z anti-piracy problems and the Digi Communication 2 save issue. |
| 1.02 | Firmware 3 | Improved stability, fixed random freezing on some consoles, and repaired the NOR problem introduced by Firmware 2. |
| Not separately identified | Firmware 2 | Attempted to improve stability and random freezing but could make NOR unusable. This firmware was revoked. |
| 1.01 | Firmware 1.0 | Patched the built-in Goomba emulator to support GBC rumble games. |

---

<a id="50704"></a>
## [50704] Revision-Specific Firmware

<a id="50705"></a>
### [50705] Rev A

- Uses Firmware 5 with the current package
- Uses the same kernel interface as Rev B
- Identified by the original `OMEGA DE` board marking

<a id="50706"></a>
### [50706] Rev B

- Uses Firmware 7 with the current package
- Added support for additional internal flash-chip revisions
- Received fixes for graphical corruption and freezing on a small hardware batch
- Usually identified by the `EZODE` board marking

Rev B is a hardware revision of the original Definitive Edition. It is not the separate Omega Definitive Edition B released in 2026.

---

<a id="50707"></a>
## [50707] Major Changes by Version

<a id="50708"></a>
### [50708] Kernel 1.06

- Optimized the NOR flash driver
- Intended to improve NOR writing and management reliability

<a id="50709"></a>
### [50709] Firmware 7 for Rev B

- Added support for S98 chips ending in `020`

<a id="50710"></a>
### [50710] Kernel 1.05

- Updated the built-in GBC emulator to Jagoomba Color 0.5

Previously used GBC games may retain settings created by the older Goomba emulator.

When a GBC game has incorrect compatibility settings:

1. Open the emulator menu with `L + R`.
2. Open the additional Game Boy settings.
3. Select `Prefer GBC over SGB`.

<a id="50711"></a>
### [50711] Kernel 1.04

- Added addon support for Goodboy Galaxy 1.2
- Added improved rumble support for the game
- Updated FatFs to version 0.15

<a id="50712"></a>
### [50712] Kernel 1.03 and Firmware 6

- Fixed graphical corruption
- Fixed freezing on a small batch of Rev B cartridges

The recovered [original FW6-labelled archive](http://web.archive.org/web/20220327212519id_/https://www.ezflash.cn/zip/omegade%20k1.03-fw6.zip) contains a third distinct complete `K:1.03` updater. The [matching manufacturer page](http://web.archive.org/web/20240304081419id_/https://www.ezflash.cn/download/) explicitly assigns FW5 to original Rev.A and FW6 to Rev.B, and says Rev.A users already on 1.03/FW5 need not download this version. This is revision-specific publisher guidance, not a universal transition or downgrade route.

<a id="50713"></a>
### [50713] Kernel 1.03 and Firmware 5

- Fixed EEPROM save failures involving certain S71 chips
- Required affected users to run the kernel update again so the corrected firmware could install

The actual January 23, 2022 manufacturer page labels this package K1.03/FW5 and explicitly marks it for both original Rev.A and Rev.B. Its “kernel has no change” note is release/version wording, not evidence that the complete updater file is unchanged. The recovered FW4 and FW5 `ezkernelnew.bin` files are 2000592 and 2562524 bytes respectively, with different hashes but the same literal `K:1.03`. Their original PDF manuals are identical; no separate source-version minimum, complete accepted-source range or safe downgrade route was established. [Original FW5 notice](http://web.archive.org/web/20220123014034id_/https://www.ezflash.cn/download/).

<a id="50714"></a>
### [50714] Kernel 1.02 and Firmware 3

- Fixed random freezing on some consoles
- Repaired NOR flash made unusable by the revoked Firmware 2 release

---

<a id="50715"></a>
## [50715] Official Version-Label Inconsistency

The checked retailer release listing labels the newest package as:

`Kernel 1.06 and Firmware 7.0`

It also includes a Kernel 1.06 changelog entry for the optimized NOR flash driver.

However, older text remaining on the same page states that the installed kernel is `K105`.

The current 1.06 identification also rests on actual retrieved bytes: its 2562524-byte `ezkernelnew.bin` has SHA1 `939be5c5aef62c3465b99d7bdd8311db1c96ac1a`, matching the manufacturer listing read on December 30 and the official repository binary. The `1.06` marker and NOR-driver changelog corroborate that identity. Stale `K105` prose and the retailer's `724306...` checksum remain separate: the latter identifies the independently recovered 1.05 payload, while its current first download href still targets the correct 1.06 ZIP. [Manufacturer listing](https://www.ezflash.cn/download/), [package evidence](#50790).

---

<a id="50716"></a>
## [50716] Upgrade Warnings

- Firmware 2 was revoked because it could make NOR flash unusable.
- Do not install the revoked Firmware 2 package.
- Do not interrupt a kernel, firmware, or NOR operation.
- Confirm whether the cartridge is Rev A or Rev B before troubleshooting.
- Only use `ezkernelnew.bin` made for the original Definitive Edition.
- Do not use `ezbluekernel.bin` from the 2026 Definitive Edition B.
- Do not use `ezkernel.bin` from the original Omega.
- Do not use `ezairkernel.bin` from the Air.
- Back up the `SAVER` folder before updating.

---

<a id="50717"></a>
## [50717] Known Version Issues

<a id="50718"></a>
### [50718] Revoked Firmware 2

Firmware 2 attempted to address freezing but could leave NOR flash unusable.

Kernel 1.02 and Firmware 3 fixed the NOR issue.

<a id="50719"></a>
### [50719] Certain S71 Chips

Some cartridges using specific S71 chips had EEPROM save failures.

Firmware 5 corrected the issue.

<a id="50720"></a>
### [50720] Small Batch of Rev B Cartridges

Some Rev B cartridges experienced:

- Graphical corruption
- Freezing
- Stability problems

Firmware 6 for Rev B addressed these problems.

<a id="50721"></a>
### [50721] GBC Emulator Settings After Kernel 1.05

The switch from Goomba to Jagoomba Color can conflict with settings already stored in older GBC save data.

Set the affected game to `Prefer GBC over SGB` from the emulator settings.

<a id="50722"></a>
### [50722] NOR Problems on Older Versions

Install Kernel 1.06 before diagnosing persistent NOR-writing problems. Kernel 1.06 specifically optimized the NOR flash driver.

---

<a id="50723"></a>
## [50723] Sources

- [Retailer original DE release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-Downloads.html)
- [Official EZ-FLASH Manufacturer Downloads](https://www.ezflash.cn/download/)
- [Official Omega Definitive Edition Manual](https://www.ezflash.cn/omegade-en.pdf)


Last verified: 2026-12-30 historical-package follow-up; documentation/static bytes only, no physical update testing. Recovery: Normal R updater first; original-DE-specific prepared recovery image only. Archived versions: three distinct actual K1.03 updater archives labelled FW4/FW5/FW6 plus 1.04/1.05/1.06 packages inspected with revision-specific manufacturer descriptions; earlier listings and firmware 2 withdrawal retained. Exact older first-publication/source-version bounds and universal downgrade safety remain unestablished.


<a id="50790"></a>
## [50790] Package and source audit

The archived manufacturer 1.06 ZIP and official repository binary match: 2,562,524 bytes, SHA-1 `939be5c5aef62c3465b99d7bdd8311db1c96ac1a`. The retailer checksum text `7243068080de03140f07dbd01ff7520f7713531b` matches official 1.05 at commit `3d308354`; the first DOWNLOAD link checked December 30, 2026 correctly targets the manufacturer's `omegade-k1.06-fw7.zip`. Stale text is not evidence that this link serves the older payload. Official 1.06 source/binary commit `12cb68be` is dated 2025-09-08. No firmware was executed or flashed.

The actual original publisher 1.04 and 1.05 ZIPs were recovered separately:

| Archive | ZIP bytes | `ezkernelnew.bin` SHA1 | Static kernel label |
| --- | --- | --- | --- |
| `omegade k1.04-fw6.zip` | 1511341 | `849b3fa8bc4c2d16029b9cd3627727d176982aec` | `K:1.04` at offset 668368 |
| `omegade-k1.05-fw7.zip` | 1514746 | `7243068080de03140f07dbd01ff7520f7713531b` | `K:1.05` at offset 668608 |

Both kernels are 2562524 bytes and match their respective historical manufacturer's displayed SHA1s. The recovered 1.05 kernel is also byte-identical to the previously retrieved official repository binary at `3d308354`, corroborating the current retailer's stale-checksum mapping without changing its actual 1.06 target. Kernel member dates are April 22 and September 2, 2024, without timezone or exact first-publication implication. Each ZIP contains the same original 2021 English/Chinese PDF manuals as current 1.06; no separate version-specific readme/changelog is bundled. Those manuals give the normal kernel-first/prompted-firmware sequence but no explicit 1.04/1.05 source minimum or universally safe downgrade/interruption-recovery path.

The actual May 2, 2024 manufacturer page explicitly assigns **FW5 to Rev.A/FW6 to Rev.B for 1.04**. Its September 4 page assigns **FW5 to Rev.A/FW7 to Rev.B for 1.05**, with `K105` on both, and already lists FW7's S98 `020` support. The later 1.06 page repeats that firmware note; it is not evidence that the support first appeared with 1.06. Rev.A/Rev.B are the original-DE hardware revisions, not BLUE. Firmware 2's withdrawal remains a distinct historical warning; no update ladder is inferred from these labels.

Three earlier **K1.03** archives were also acquired from their actual manufacturer-host captures:

| Archive | ZIP bytes | Kernel bytes | Kernel SHA1 |
| --- | --- | --- | --- |
| `omegade1.03.zip`, FW4-labelled | 1411453 | 2000592 | `c7fa2414ffef71b97596b36bdf7c15253e8526ef` |
| `omegade1.03-fw5.zip` | 1513949 | 2562524 | `d6fc838cdb373ce9ae69ecab6cf9c56029be01e9` |
| `omegade k1.03-fw6.zip` | 1510157 | 2562524 | `7c60430b473dc615cb2ed1142496b8063d3ff71a` |

Each has exactly its kernel and the same 2021 English/Chinese PDF manuals as current 1.06, without a separate version-specific readme/changelog. All three member SHA1s match the corresponding actual manufacturer pages. Literal `K:1.03` appears at offset 667039 in the FW4-labelled member and 667112 in both later members; these are static strings, not runtime HELP checks. Kernel member timestamps August 13, 2021, January 20, 2022 and February 19, 2022 have no timezone and do not prove exact first release. Whole updater-file differences were confirmed without inspecting changed regions, implementation or the cause of size growth. The January 23 FW5 page explicitly qualifies both original revisions; no corresponding Rev.B qualification was established for the August 2021 FW4 page.

[Primary archive evidence](http://web.archive.org/web/20260602225243id_/https://www.ezflash.cn/zip/omegade-k1.06-fw7.zip) | [Claim-level audit](../../../Resources/Research/Modern_Research_Log.md)

[Original 1.04 revision/checksum listing](http://web.archive.org/web/20240502132810id_/https://www.ezflash.cn/download/) | [Original 1.05 revision/checksum listing](http://web.archive.org/web/20240904165004id_/https://www.ezflash.cn/download/) | [Actual 1.04 ZIP](http://web.archive.org/web/20240805151009id_/https://www.ezflash.cn/zip/omegade%20k1.04-fw6.zip) | [Actual 1.05 ZIP](http://web.archive.org/web/20240907060117id_/https://www.ezflash.cn/zip/omegade-k1.05-fw7.zip) | [Full package fingerprints](../../../Resources/Research/Claims/modern_packages.json)

[Original K1.03/FW4 listing](http://web.archive.org/web/20210831130418id_/https://www.ezflash.cn/download/) | [Original K1.03/FW5 qualification](http://web.archive.org/web/20220123014034id_/https://www.ezflash.cn/download/) | [Actual FW4 archive](http://web.archive.org/web/20210831130442id_/https://www.ezflash.cn/zip/omegade1.03.zip) | [Actual FW5 archive](http://web.archive.org/web/20220223045229id_/https://www.ezflash.cn/zip/omegade1.03-fw5.zip)

[Original K1.03 FW5/Rev.A and FW6/Rev.B qualification](http://web.archive.org/web/20240304081419id_/https://www.ezflash.cn/download/) | [Actual FW6-labelled archive](http://web.archive.org/web/20220327212519id_/https://www.ezflash.cn/zip/omegade%20k1.03-fw6.zip)
