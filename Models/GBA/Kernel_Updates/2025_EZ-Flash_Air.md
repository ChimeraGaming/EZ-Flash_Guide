<a id="50800"></a>
# [50800] EZ-Flash Air Firmware and Kernel History

[Return to Index](../../../README.md) | [Previous Section: Model](../2025_EZ-Flash_Air.md) | [Next Section: Firmware Directory](../../../Docs/Firmware.md)

Applicable Models: EZ-FLASH Air; check board identity before updating. Related: [Saves](../../../Docs/Save.md), [Troubleshooting](../../../Troubleshooting/README.md). Reviewed 2026-12-30.

Release metadata: kernel 1.06; firmware 5; update file `ezairkernel.bin`; archive `air20260929.zip`. Release date: Unknown exact publication date; archive label 20260929. [Manufacturer-hosted target](https://www.ezflash.cn/zip/air20260929.zip) is linked by the [retailer release listing](https://www.ezflashomega.com/pages/EZ-Flash-Air-Downloads.html). The current manufacturer package was subsequently retrieved through its live official page and statically inspected. Its binary digest matches the manufacturer listing; no updater was executed or flashed. The retailer remains a secondary historical source. Internal ZIP timestamps and filename date labels are not independently verified publication dates.

Back up the active save through the working loader before copying SD files. Use the model page for full setup and save-transition instructions. Historical versions below are documentation, not a recommendation to downgrade. No complete downgrade matrix was verified.


<a id="50801"></a>
## [50801] Current Version

- Kernel: 1.06
- Firmware: 5
- Update file: `ezairkernel.bin`

[Retailer release listing](https://www.ezflashomega.com/pages/EZ-Flash-Air-Downloads.html)

[Official EZ-FLASH Downloads](https://www.ezflash.cn/download/)

[Official User Manual](https://www.ezflash.cn/air.pdf)

---

<a id="50802"></a>
## [50802] Update Instructions

1. Complete the pending SRAM-to-SD save backup through the working kernel. Copy `SAVER`, other readable card files and the original program files needed to rebuild NOR to another device.
2. Download and extract the latest official Air package.
3. Place `ezairkernel.bin` in the root of the microSD card.
4. Insert the microSD card into the Air.
5. Hold `R` while powering on the console.
6. Do not turn off the console during the kernel or firmware update.
7. Restart the console after the update.
8. After restarting as instructed, confirm the installed kernel and firmware on the HELP page, marked with a question mark. [Current version-display source](https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/helpwindow.c#L19).
9. For the **Firmware 5 / Kernel 1.06 upgrade**, before first reuse, **FORMAT NOR or completely DELETE its ROMs**, then rewrite the required programs from the backed-up originals. The inspected package's `changelog.txt` requires this migration; version confirmation alone is insufficient. This is a version-specific requirement, not an instruction to erase NOR after every update. [Current manufacturer package](https://www.ezflash.cn/zip/air20260929.zip).

Only use `ezairkernel.bin` made specifically for the EZ-Flash Air.

---

<a id="50803"></a>
## [50803] Version History

| Kernel | Firmware | Changes |
| --- | --- | --- |
| 1.06 | 5 | Updated NOR compatibility, direct SD-menu boot and Mode B rumble; completely delete/format NOR before first reinstallation. |
| 1.05 | 4 | Redesigned NOR management. Added individual ROM deletion, reusable freed space, real-time NOR usage information, and improved ROM writing and reading compatibility. |
| 1.04 | 3 | Fixed RTC support in Mode B and improved support for certain iQue games. |
| 1.03 | 2 | Buggy and revoked, explicitly documented in the original 1.04 package changelog. |
| 1.02 | Not separately identified | Fixed a rare bug triggered when addon functions were enabled. |
| 1.01 | Not separately identified | Fixed an incorrect ESV save type created with addons enabled, improved GBC emulator usability, and added 256KB alignment for non-standard ROM sizes. |

The public page excerpt omitted 1.03, but the recovered manufacturer 1.04 package explicitly records firmware 2/kernel 1.03 as buggy and revoked.

---

<a id="50804"></a>
## [50804] Major Changes by Version

<a id="50805"></a>
### [50805] Kernel 1.06 and Firmware 5

The current checked listing adds NOR compatibility, direct SD-menu boot and Mode B rumble changes. Back up pending SRAM saves and the SD card, then completely delete/format NOR as required before re-writing games. The older FAQ describes launch behavior and last-first deletion from earlier releases.


<a id="50806"></a>
### [50806] Kernel 1.05 and Firmware 4

NOR management was redesigned.

Changes include:

- ROMs can be deleted individually
- ROMs no longer have to be deleted from the last entry backward
- Freed NOR space can be reused
- Current NOR usage can be checked in real time
- Improved ROM-writing compatibility
- Improved ROM-reading compatibility

<a id="50807"></a>
### [50807] Required First Use After Updating

After installing Firmware 4 and Kernel 1.05:

1. Open the NOR menu.
2. Format NOR or completely delete all existing ROMs.
3. Write the ROMs back to NOR.

The official instructions require a complete NOR erase before the first use of the redesigned management system.

<a id="50808"></a>
### [50808] Kernel 1.04 and Firmware 3

- Fixed Real-Time Clock support while using Mode B
- Improved support for certain iQue GBA releases

<a id="50809"></a>
### [50809] Kernel 1.02

- Fixed a rare bug caused by enabling addon functions

The [actual August 3, 2025 manufacturer listing](http://web.archive.org/web/20250803202919id_/https://www.ezflash.cn/download/) explicitly labels Kernel 1.02, links `air20250802.zip` and prints SHA1 `04ee0f2085fe7ee45d093f5901492f446edad9e0` for `ezairkernel.bin`. The subsequently acquired [sam2895 community attachment](https://gbatemp.net/threads/ez-flash-air-save-problem.675309/post-10840690) contains a 2,123,424-byte kernel matching that SHA1, with literal `K:1.02` at zero-based offset 655062. Both bundled changelogs explicitly identify 1.02 and the rare ADDON-triggered bug fix.

The community ZIP is **559,272 bytes**, SHA256 `0f35b39878952638103b450a5ba0a3bccd48e879b36ae4c341a34ea9606c6ce1`; all three members pass CRC.

Both texts give the ordinary kernel procedure: place `ezairkernel.bin` at the card root, hold R at power-on, follow the A prompt and verify the last-page kernel version. They do not separately identify the low-level firmware or an installed-source minimum.

On **January 1, 2027**, the actual [manufacturer-linked Air folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d) supplied the complete `air20250802.zip`. It is **identical in complete bytes to the earlier community container**, including all three members. This resolves the current whole-container comparison; immutable first-release provenance, the separate firmware pairing and safe downgrade bounds remain unestablished. See the [publisher acquisition](../../../Resources/Research/Modern_Research_Log.md#16467). Earlier access failures remain in the dated [access audit](../../../Resources/Research/Modern_Research_Log.md#16450), followed by the [successful community acquisition](../../../Resources/Research/Modern_Research_Log.md#16458). No updater was executed or physically tested.

<a id="50810"></a>
### [50810] Kernel 1.01

- Fixed an incorrect ESV save type generated when addons were enabled
- Improved the built-in GBC emulator interface
- Added automatic 256KB alignment for ROMs with non-standard capacities

The alignment change prevents one unusually sized ROM from interfering with ROMs written after it.

The [actual original `air20250729.zip`](http://web.archive.org/web/20250730234527id_/https://www.ezflash.cn/zip/air20250729.zip) contains both original changelogs headed Kernel 1.01. The English text supplies the GBC and 256 KB alignment details above; the Chinese text describes broader emulator-compatibility, ESV-generation and nonstandard-ROM-padding corrections. Its updater contains literal `K:1.01` at zero-based offset 655406. It has no separate manual/readme, migration instruction, firmware pairing or source-version minimum. Generic current/target firmware UI placeholders cannot supply concrete bounds; this is static text, not an update test.

---

<a id="50811"></a>
## [50811] Upgrade Warnings

- The **Kernel 1.05 / Firmware 4** upgrade requires FORMAT or complete deletion of NOR ROMs before the first rewrite.
- The separate **Kernel 1.06 / Firmware 5** upgrade also requires FORMAT or complete deletion of NOR ROMs before the first rewrite, even if the earlier migration was completed. Preserve saves and original program copies externally first. [Inspected current changelog](https://www.ezflash.cn/zip/air20260929.zip).
- Do not reuse an old NOR layout across either documented migration without completing its required erase and rewrite.
- Back up normal save files before updating.
- Do not interrupt the kernel or firmware update.
- Do not interrupt NOR writing, deletion, or formatting.
- Only use Air-specific firmware.
- Do not install Omega, Omega Definitive Edition, or Definitive Edition B kernels.
- Use a charged console or a reliable external power source.

---

<a id="50812"></a>
## [50812] Known Version Issues

<a id="50813"></a>
### [50813] Old NOR Layout After Kernel 1.05

ROMs written under an older version may not work correctly with the redesigned Firmware 4 NOR manager.

Completely erase NOR before writing games after the update.

<a id="50814"></a>
### [50814] Mode B RTC Before Kernel 1.04

Earlier versions had incorrect or incomplete RTC behavior while operating in Mode B.

Kernel 1.04 and Firmware 3 corrected this.

<a id="50815"></a>
### [50815] Addon Bug Before Kernel 1.02

A rare bug could occur when addon functions were enabled.

Kernel 1.02 corrected the problem.

<a id="50816"></a>
### [50816] Incorrect ESV Save Type

The initial kernel could generate an incorrect ESV save type when addons were enabled.

Kernel 1.01 corrected the save-type handling.

<a id="50817"></a>
### [50817] Non-Standard ROM Sizes

Before the alignment update, a ROM with a non-standard capacity could interfere with ROMs written behind it in NOR.

Kernel 1.01 added automatic 256KB alignment.

---

<a id="50818"></a>
## [50818] Revoked version recovered from original package

The recovered original package and later release listings contain:

- Kernel 1.01
- Kernel 1.02
- Kernel 1.03 with Firmware 2, revoked
- Kernel 1.04 with Firmware 3
- Kernel 1.05 with Firmware 4
- Kernel 1.06 with Firmware 5

The actual original 1.04 archive contains a firmware 2/kernel 1.03 entry marked buggy and revoked.

Keep the revoked release in the chronology. It is not an installation or downgrade recommendation.

---

<a id="50819"></a>
## [50819] Sources

- [Retailer Air release listing](https://www.ezflashomega.com/pages/EZ-Flash-Air-Downloads.html)
- [Official EZ-FLASH Manufacturer Downloads](https://www.ezflash.cn/download/)
- [Official EZ-Flash Air User Manual](https://www.ezflash.cn/air.pdf)


Last verified: 2027-01-01 focused publisher 1.02 comparison; earlier source checks retain their own dates; documentation and static bytes only, no physical update testing. Recovery: Normal R updater; complete Air loader-image recovery and downgrade matrix Unknown. Archived versions: actual 1.01, 1.04/FW3, 1.05/FW4 and current 1.06/FW5 ZIPs inspected; 1.01 firmware pairing remains unestablished. The received publisher 1.02 ZIP equals the earlier community container in complete bytes, and its kernel matches the original maker checksum; the 1.02 firmware pairing remains unestablished. Cumulative changelogs also identify revoked 1.03/FW2. Exact historical publication dates and accepted source-version bounds remain unestablished.


<a id="50890"></a>
## [50890] Package and source audit

Five complete release-archive identities were inspected without execution. Both the intermediate 1.05 archive and historical 1.02 archive were acquired from two separate sources. These are **seven acquisition observations of five complete archive identities**; the received publisher 1.02 ZIP and earlier community copy are identical in complete bytes:

| Package | Updater | Bytes | SHA-1 |
| --- | --- | --- | --- |
| Early `air20250729.zip`, 1.01; firmware pairing unestablished | `ezairkernel.bin` | 2,123,424 | `a88b42c35534432f522368c69daf49318429d4d2` |
| Publisher/community `air20250802.zip`, 1.02; whole ZIP identical, firmware pairing unestablished | `ezairkernel.bin` | 2,123,424 | `04ee0f2085fe7ee45d093f5901492f446edad9e0` |
| Historical `air20250922.zip`, 1.04/FW3 | `ezairkernel.bin` | 2,123,424 | `dd3c9e089d8142193d08b71555ba3cec68cbc03f` |
| Intermediate `air20260630.zip`, 1.05/FW4 | `ezairkernel.bin` | 2,123,424 | `d8c0b28890958fabc7ef52af281ef919cd5599e6` |
| Current `air20260929.zip`, 1.06/FW5 | `ezairkernel.bin` | 2,123,424 | `facf8094914bb23bf19f4d9a45c7f81547230c61` |

The current digest matches the live manufacturer listing. All five archives include English/Chinese technical changelogs; the two received 1.02 containers match, with first-publication and firmware-pairing limits retained above. The earliest ZIP is 559,044 bytes, SHA256 `9802f19d54c4c767850ffde32fd43c470b37d97b6ecef4ddf60be2ffee64f9cb`; its complete SHA1 matches the actual CDX payload digest. Its updater's ZIP timestamp is July 28, 2025 at 20:34:44, while both changelogs have July 29 timestamps and the actual capture is July 30. These metadata do not establish first publication, sale or an update route. Its three members contain no manual/readme or update prerequisites. [Recovered original 1.01 ZIP](http://web.archive.org/web/20250730234527id_/https://www.ezflash.cn/zip/air20250729.zip).

The current changelog confirms all six historical rows, the revoked 1.03/FW2 and the FW5 complete NOR erase/delete requirement before reinstallation. The intermediate archive's own changelogs separately require FORMAT or complete NOR ROM deletion before first rewrite after FW4/K1.05, and give the prompted root-file/R/A update instructions without an explicit source-version minimum. No universal accepted-source range, downgrade or interrupted-write repair follows from those notes.

The actual intermediate ZIP is **552908 bytes**, SHA256 `7b742e39396b8e4c31c0a90c4595a3e46afb1d949e38de1944b410354989bd5f`; full byte comparison proves that the manufacturer-linked CTFile and retailer copies are identical. They are two acquisition observations of one complete archive identity. Its kernel's literal `K:1.05` at offset 656636 is static text, not a runtime HELP test. The retailer's printed `dd3c...` checksum belongs to the older 1.04 payload; it does not match the actual intermediate file linked on that page. The intermediate kernel ZIP timestamp is June 30, 2026 at 10:42:58, with no timezone or independently established first-publication time.

The current updater's ZIP member timestamp is September 29, 2026, 22:58:48; the English changelog is dated 23:03:42 in ZIP metadata. These are archive records without a timezone, not independently verified first public release times.

[Historical package capture](http://web.archive.org/web/20260602225259id_/https://www.ezflash.cn/zip/air20250922.zip) | [Current manufacturer package](https://www.ezflash.cn/zip/air20260929.zip) | [Package fingerprints](../../../Resources/Research/Claims/modern_packages.json)

[Manufacturer-linked historical Air folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d) | [Actual intermediate retailer archive](https://www.ezflashomega.com/downloads/air20260630.zip)

<a id="50891"></a>
## [50891] Official source release and package scope

EZ-Flash2 announced the official account move from `ez-flash` to `ezflash-team` on December 14, 2025. The new account's initial Air source commit that day explicitly identifies Kernel 1.04. Its resource `image.bin` exactly equals the suffix beginning at offset `0x100000` in the independently recovered original 1.04/FW3 updater.

The October 14, 2026 source revision defines embedded firmware 5. Its resource image exactly equals the current 1.06 updater's suffix at the same offset. The embedded 464,544-byte firmware block matches expected CRC32 `A6AAFD98`; the current updater contains the `1.06` version marker. These are static package/resource consistency checks, without executing the firmware or reproducing an update on hardware. Source upload dates remain separate from package publication dates.

[Manufacturer account announcement](https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/) | [Initial source commit](https://github.com/ezflash-team/ezairkernel/commit/3636dfeb28de53ac1d6752c153125fb5ba270102) | [Current source commit](https://github.com/ezflash-team/ezairkernel/commit/ceab997cce40f87d99e03dd807818520c577b00a)
