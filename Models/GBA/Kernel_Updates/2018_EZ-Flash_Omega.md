<a id="50600"></a>
# [50600] EZ-Flash Omega Firmware and Kernel History

[Return to Index](../../../README.md) | [Previous Section: Model](../2018_EZ-Flash_Omega.md) | [Next Section: Firmware Directory](../../../Docs/Firmware.md)

Applicable Models: EZ-FLASH OMEGA; check board identity before updating. Related: [Saves](../../../Docs/Save.md), [Troubleshooting](../../../Troubleshooting/README.md). Reviewed 2026-12-30.

Release metadata: kernel 1.10; firmware 9.0; update file `ezkernel.bin`; archive `omegakernel20240905.zip`. Release date: Unknown exact publication date; archive label 20240905. The [manufacturer download page](https://www.ezflash.cn/download/), read in the ordinary browser on December 30, links this [manufacturer-hosted target](https://www.ezflash.cn/zip/omegakernel20240905.zip); the [retailer release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Downloads.html) also links it. The archived manufacturer package was retrieved and its binary identity checked. Automated binary requests failed separately; that does not mean the manufacturer listing was inaccessible in the browser. No execution or hardware installation test was performed. The retailer is a secondary source, not the manufacturer. Archive date labels are not independently verified publication dates.

For native GBA saves, finish the in-game save, wait at least 2-3 seconds (the bundled manual also suggests counting to five), power off, then copy SD files to another device. Stock OMEGA writes during play; a return to the menu is not a required backup step. For the stock embedded emulator bundled with kernel 1.10, press `L + R`, wait, then power off rather than choose **EXIT**, as its IMPORTANT NOTE directs. See the [model save procedure](../2018_EZ-Flash_Omega.md#20626) and [inspected manufacturer package](http://web.archive.org/web/20260602225245id_/https://www.ezflash.cn/zip/omegakernel20240905.zip). Historical versions below are documentation, not a recommendation to downgrade. No complete downgrade matrix was verified.


<a id="50601"></a>
## [50601] Current Version

- Kernel: 1.10
- Firmware: 9.0
- Update file: `ezkernel.bin`

[Retailer release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Downloads.html)

[Official EZ-FLASH Downloads](https://www.ezflash.cn/download/)

[Official User Manual](https://www.ezflash.cn/omega.html)

---

<a id="50602"></a>
## [50602] Update Instructions

1. Complete the appropriate native-GBA or embedded-emulator save procedure above, power off, then copy `SAVER` and other readable card files to another device.
2. Download and extract the latest official package.
3. Place `ezkernel.bin` in the root of the microSD card.
4. Insert the microSD card into the Omega.
5. Hold `R` while powering on the console.
6. Do not turn off the console during the kernel or firmware update.
7. Restart the console if prompted after the firmware update.
8. Confirm the installed versions in `System Setting`.

Only use `ezkernel.bin` made for the original EZ-Flash Omega.

---

<a id="50603"></a>
## [50603] Version History

| Kernel | Firmware | Changes |
| --- | --- | --- |
| 1.10 | 9.0 | Updated the built-in GBC emulator to Jagoomba Color 0.5. Added addon support for Goodboy Galaxy 1.2. Updated FatFs to version 0.15. |
| 1.09 | 9.0 | Fixed the built-in Goomba emulator being unable to save. |
| 1.08 | 9.0 | Fixed known issues involving Dragon Ball Z anti-piracy and the Digi Communication 2 save system. Original archive target/byte identity remains [unresolved](../../../Resources/Research/Modern_Research_Log.md#16445); keep this documentary row separate from the recovered 1.08/FW8 package. |
| 1.08 | 8.0 | Fixed the long-standing random freezing problem. |
| 1.07 | 7.0 | Updated Goomba to the May 2019 release. Removed the emulator SRAM write action when exiting. |
| 1.06 | 7.0 | Fixed freezing under certain circumstances. |
| 1.05 | 6.0 | Added support for recently released iQue GBA ROMs. |
| 1.04 | 6.0 | Removed automatic battlefield saving from the Fire Emblem series. Added a save-states-only mode with customizable hotkeys and improved compatibility. |
| 1.03 | 5.0 | Refactored the firmware, reduced power consumption, added an option to disable the in-game RTC module, enabled NOR on original GBA systems, fixed an AGS-101 European save issue, and rewrote the addon patch engine. |
| 1.02 | 4.0 | Added automatic cheat-library matching and a recently played games list. |
| 1.01 | 3.0 | Improved compatibility with original GBA hardware and different microSD cards. Fixed soft-reset bugs. |
| 1.00 | 2.0 | Initial factory release. |

---

<a id="50604"></a>
## [50604] Major Changes by Version

<a id="50605"></a>
### [50605] Kernel 1.10

- Replaced the older GBC emulator with Jagoomba Color 0.5
- Added addon support for Goodboy Galaxy 1.2
- Updated the FatFs filesystem library to version 0.15

<a id="50606"></a>
### [50606] Kernel 1.09

- Fixed save failures inside the built-in Goomba emulator

<a id="50607"></a>
### [50607] Kernel 1.08 and Firmware 9

- Fixed anti-piracy problems affecting Dragon Ball Z games
- Fixed the Digi Communication 2 save issue

<a id="50608"></a>
### [50608] Kernel 1.08 and Firmware 8

- Fixed a random freezing problem that had existed across several earlier releases

<a id="50609"></a>
### [50609] Kernel 1.04

- Removed automatic battlefield saving from Fire Emblem games
- Added a separate save-state mode that does not load the full in-game menu
- Improved compatibility when only save states are enabled

<a id="50610"></a>
### [50610] Kernel 1.03

- Rebuilt major portions of the firmware
- Reduced power consumption
- Added the option to disable the in-game RTC module
- Enabled NOR flash on original GBA hardware
- Rewrote the addon patch engine
- Fixed addon problems with games such as Lady Sia and Mario & Luigi

---

<a id="50611"></a>
## [50611] Upgrade Warnings

- Never turn off the console during a kernel or firmware update.
- Use a console with a charged battery or a reliable external power source.
- Do not install firmware made for the Omega Definitive Edition, Definitive Edition B, or Air.
- Return to the official kernel before diagnosing problems caused by a custom kernel or theme.
- Back up the `SAVER` folder before updating.
- Do not interrupt NOR writing, deletion, or formatting.

---

<a id="50612"></a>
## [50612] Known Version Issues

<a id="50613"></a>
### [50613] Kernel 1.01 and Firmware 3

The official changelog listed these unresolved issues:

- NOR flash was not usable on an original GBA
- Final Fantasy Tactics could freeze while saving

NOR support on original GBA hardware was added in Kernel 1.03.

<a id="50614"></a>
### [50614] Versions Before Kernel 1.08 and Firmware 8

Earlier versions could experience random freezing. Kernel 1.08 and Firmware 8 specifically addressed this long-standing problem.

<a id="50615"></a>
### [50615] Fire Emblem Saving

Starting with Kernel 1.04, automatic battlefield saving was removed from the Fire Emblem series.

Use the game's manual battlefield save and chapter save points.

<a id="50616"></a>
### [50616] Addon Compatibility

Cheats, save states, sleep mode, soft reset, and the in-game menu patch the game during loading. Some games and modified ROMs may require Clean Boot.

---

<a id="50617"></a>
## [50617] Sources

- [Retailer OMEGA release listing](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Downloads.html)
- [Official EZ-FLASH Manufacturer Downloads](https://www.ezflash.cn/download/)
- [Official EZ-Flash Omega User Manual](https://www.ezflash.cn/omega.html)


Last verified: 2026-12-30 historical-package follow-up; documentation/static bytes only, no physical update testing. Recovery: Normal R update first; original OMEGA recovery image only, special prepared card. Archived versions: current 1.10/FW9 and older 1.08/FW8 and 1.09/FW9 packages inspected, plus the separately qualified early 1.00–1.07 replay observations below; distinct 1.08/FW9 remains historical listing evidence. Earlier history/source repository retained; no third-party mirrors distributed or universal source-version/downgrade route established.


<a id="50690"></a>
## [50690] Package and source audit

The archived manufacturer ZIP was retrieved. `ezkernel.bin` is 1,400,972 bytes; its SHA-1 is `ecbcddbde9e398103b47844e6c5d3c23167afc6d`. The bundled English HTML manual warns against emulator EXIT and instructs `L + R`, waiting and power-off. Official source commit `ea5cc4e` is dated 2024-09-06. No firmware was executed or flashed.

Two older original manufacturer archives were subsequently recovered from actual returned captures:

| Archive | ZIP bytes | Kernel SHA1 | Static kernel label |
| --- | --- | --- | --- |
| `omegakernel20210711.zip` | 574005 | `40caf88d67c34ade3c94d4549c6f81b0fa766535` | `K:1.08` at offset 1360927 |
| `omegakernel20210824.zip` | 573956 | `b3e2362ccd0d77a93f338e505fc113099a93124c` | `K:1.09` at offset 1360927 |

Both older kernels are 1399380 bytes. The actual July 15, 2021 manufacturer listing labels the first **K1.08/FW8** and publishes its matching SHA1; the later manufacturer listing labels the second **K1.09/FW9** and matches its SHA1. The distinct cumulative-history **K1.08/FW9** row is not identified by the first archive. Its kernel member is stamped June 18, despite the July 11 ZIP filename; the second is stamped August 24. Filename dates, timezone-free member timestamps and archive captures remain separate from exact first publication. A [further community-history and repository-metadata check](../../../Resources/Research/Modern_Research_Log.md#16459) also leaves the complete K1.08/FW9 archive unidentified; it does not relabel the inspected FW8 package.

Both archives contain byte-identical English/Chinese update readmes. They describe the original OMEGA root `ezkernel.bin`, `R` at power-on, a further firmware stage when the installed version is lower and reboot afterward. They supply no explicit source-version minimum, every accepted source bound or downgrade/interrupted-write recovery. The 1.09 ZIP also contains `1.09 offset.txt`, a version-specific UI colour/resource-offset reference; it is not assigned to the current 1.10 binary. No game/media files or updater were executed. Complete archive/member identities are in the [package ledger](../../../Resources/Research/Claims/modern_packages.json).

[Primary archive evidence](http://web.archive.org/web/20260602225245id_/https://www.ezflash.cn/zip/omegakernel20240905.zip) | [Claim-level audit](../../../Resources/Research/Modern_Research_Log.md)

[Original 1.08/FW8 listing](http://web.archive.org/web/20210715202452id_/http://www.ezflash.cn/download/) | [Actual 1.08 archive](http://web.archive.org/web/20231007194311id_/https://www.ezflash.cn/zip/omegakernel20210711.zip) | [Actual 1.09 archive](http://web.archive.org/web/20210831130436id_/https://www.ezflash.cn/zip/omegakernel20210824.zip) | [Matching later 1.09 listing](http://web.archive.org/web/20240904165004id_/https://www.ezflash.cn/download/)


<a id="50691"></a>
## [50691] Early 1.00–1.07 package identities

Ten additional acquisition observations cover the eight literal kernel labels below. These are received archive bodies and metadata, not eight newly established firmware transitions. Exact archive/member hashes, capture/member dates and per-observation limits remain in the [package ledger](../../../Resources/Research/Claims/modern_packages.json). No binary is mirrored here.

| Original filename and recorded replay | Literal kernel label | Maker history pairing | Kernel bytes | Raw replay identity |
| --- | --- | --- | --- | --- |
| [omegakernel20180326.zip](http://web.archive.org/web/20180903012516id_/http://www.ezflash.cn/zip/omegakernel20180326.zip) | `K:1.00` | K1.00 / FW2 | 1067988 | Received raw SHA1 differs from selected CDX |
| [omegakernel20180404.zip](http://web.archive.org/web/20190425212517id_/http://www.ezflash.cn/zip/omegakernel20180404.zip) | `K:1.01` | K1.01 / FW3 | 1219788 | Received raw SHA1 matches selected CDX |
| [omegakernel20180427.zip](http://web.archive.org/web/20180903015637id_/http://www.ezflash.cn/zip/omegakernel20180427.zip) | `K:1.02` | K1.02 / FW4 | 1398036 | Received raw SHA1 differs from selected CDX |
| [omegakernel20180627.zip](http://web.archive.org/web/20180705115319id_/http://www.ezflash.cn/zip/omegakernel20180627.zip) | `K:1.03` | K1.03 / FW5 | 1399188 | Received raw SHA1 matches selected CDX |
| [omegakernel20180807.zip](http://web.archive.org/web/20190129031935id_/http://www.ezflash.cn/zip/omegakernel20180807.zip) | `K:1.04` | K1.04 / FW6 | 1402812 | Received raw SHA1 differs from selected CDX |
| [omegakernel20190327.zip](http://web.archive.org/web/20220419012658id_/https://www.ezflash.cn/zip/omegakernel20190327.zip) | `K:1.05` | K1.05 / FW6 | 1399240 | Received raw SHA1 matches selected CDX |
| [omegakernel20190412.zip](http://web.archive.org/web/20190715185414id_/http://www.ezflash.cn/zip/omegakernel20190412.zip) | `K:1.06` | K1.06 / FW7 | 1399300 | Received raw SHA1 matches selected CDX |
| [omegakernel20200609.zip](http://web.archive.org/web/20200728053040id_/http://www.ezflash.cn/zip/omegakernel20200609.zip) | `K:1.07` | K1.07 / FW7 | 1399300 | Received raw SHA1 matches selected CDX |

The [manufacturer’s cumulative history](https://www.ezflash.cn/download/), rechecked in the ordinary browser on December 30, 2026, explicitly pairs K1.00/FW2, K1.01/FW3, K1.02/FW4, K1.03/FW5, K1.04/FW6, K1.05/FW6, K1.06/FW7 and K1.07/FW7. The added column records that documentary association. It does not identify the embedded firmware in each received archive, authenticate mismatching replay bytes or establish a safe transition from an installed version.

Four of the ten received raw bodies differ from their selected archive-index SHA1 digests. Their received-byte identities remain recorded, while equality with those indexed captured entities is unestablished. No explanation, untouched first-release identity or installed firmware number is inferred from the mismatch.

Two observations require separate container handling. The April-4 filename's two replays return identical ZIP bytes, despite one selected index digest differing. The January 19, 2020 April-12 replay is a **GZIP-wrapped ZIP**: its raw 556,131-byte entity has a distinct hash, while decoding it reproduces the separately acquired 556,778-byte July 15, 2019 ZIP exactly. This is an observed replay-body wrapper, not another demonstrated kernel release or proof of the publisher's original transfer format. Member sizes alone also do not distinguish K1.06 from K1.07; their hashes differ.

The K1.00/K1.02 bilingual readmes only direct readers to the online manual. The K1.01 ZIP contains just `ezkernel.bin`. K1.03–K1.07 readmes additionally describe the ordinary root-file/R update, a further lower-installed-firmware stage and reboot, without an explicit installed-source minimum or complete transition/recovery bounds. These are historical readmes, not a recommendation to install an older version.

K1.07's member SHA1 is `2c6cea96be0d8cab783d5d770b2851b8c2786e59`, matching the retained [manufacturer K1.07/FW7 listing](http://web.archive.org/web/20210625000155id_/http://www.ezflash.cn/download/). Earlier literal kernel labels do not independently establish their embedded firmware or every hardware batch. The separate missing K1.08/FW9 container remains unresolved.

<a id="50692"></a>
## [50692] Historical 2018 FW3 diagnostic scope

[Manufacturer representative EZ-Flash2's May 15, 2018 posts 16/18](https://gbatemp.net/threads/ez-flash-omega-white-screen-micro-sd-initial-error-after-kernel-update.503520/) offered a FW3 diagnostic for affected FW4 original-OMEGA users who could still reach the menu. K1.02's repeated FW4 prompt remained. This is historical diagnosis, not a current all-revision downgrade or dead-card recovery procedure. The [captured utility](http://web.archive.org/web/20180906035805id_/http://www.ezflash.cn/zip/omegafw3downgrade.zip) contains one `omegafw3.gba`; its raw replay digest differs from the selected index. No execution or physical efficacy was verified here.
