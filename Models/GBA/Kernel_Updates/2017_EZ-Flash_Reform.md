<a id="51300"></a>
# [51300] EZ-Flash Reform shared EZ4 kernel

Applicable Models: identified EZ-Flash Reform board with interchangeable shells and replaceable CR1220.

[Return to Index](../../../README.md#0000) | [Previous Section: IV Software](2005_EZ-Flash_IV.md) | [Next Section: Omega Software](2018_EZ-Flash_Omega.md) | [Related Guides: Reform Reference](../2017_EZ-Flash_Reform.md)

Reform uses the later EZ4 family. Omega, Omega DE, Air, Junior and DE B packages do not apply.

<a id="51301"></a>
## [51301] Versions and downloads

| Field | Documented or unresolved value |
| --- | --- |
| Family | Later EZ4 kernel; original manufacturer Reform announcement confirms shared family |
| Reform-era version |2.04; original manufacturer announcement dated 2017-10-30 |
| Last identified stock package | 2.05 at `ez4_20180104.zip`, actually retrieved through original-host archive |
| Installer | `ezfla_up.bin` |
| Separate firmware series | No separately numbered series verified |
| Original download index | [Manufacturer directory](https://www.ezflash.cn/download/): the earlier automated access check was blocked; the Legacy tab was read in the ordinary browser on 2026-12-30. Listing access and binary retrieval are separate observations. |
| Reviewed archived package | [Original 2.05 ZIP](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip) |
| Reviewed instructions | [Original archived tutorial](http://web.archive.org/web/20170726022809/http://www.ezflash.cn:80/ez4quicktutorial.html) and package copy |
| Binary SHA-1 | `2884e3e622f100250660bc2810245ba552b90cdb` |
|2.05 original release day/full changes | Unknown; filename date does not settle either |
| Universal recovery/downgrade matrix | Unknown |

The [original manufacturer Reform announcement](http://web.archive.org/web/20171021111917/http://www.ezflash.cn:80/ez-flash-reform-announced/) displays 2017-10-18. The separately recovered [2.04 announcement dated 2017-10-30](http://web.archive.org/web/20171103193552id_/http://www.ezflash.cn:80/ez4kernel-2-04-released/) explicitly adds Reform support and says IV users may remain on 2.03. This is stronger than the later November independent version note. Retrieved package hashes identify captured bytes; they do not qualify old 1.x/early 2.x IV binaries for Reform.

See the expanded [IV history](2005_EZ-Flash_IV.md#51201) for older family releases and the misleading official 1.77 download anchor. That earlier history is family context, not a recommended Reform downgrade path.

<a id="51302"></a>
## [51302] Installation and success check

1. Start the existing kernel; let pending SRAM backup finish.
2. Copy the complete card and `SAVER` to two external locations.
3. Identify the board and select a package documented for Reform.
4. Use supported FAT32 microSD media; contemporary specifications list up to 32 GB. exFAT support is not verified.
5. Place the matched `ezfla_up.bin` at the root.
6. Hold `R` while starting GBA mode; keep power stable until completion.
7. Restart, confirm the version and remove the installer while retaining a PC copy.
8. Test a clean game and full save/menu-backup/reload cycle.

The canonical [EZ4 update guide](2005_EZ-Flash_IV.md#51203) covers common patch-cache, GSS and diagnostic instructions. Reform's CR1220 retains pending saves/settings; it does not provide RTC functionality.

<a id="51303"></a>
## [51303] Recovery and known limits

Try a supported spare card and clean matching package after checking contacts and power. An updater that still starts may permit recovery, but not every failure has a verified recovery procedure. Keep error text and installed version. Another model's kernel is not a recovery experiment.

A skin can contain an older full kernel, GSS can conflict with games and old patch data can conflict with a replaced ROM. Back up before rebuilding only the affected generated cache. Do not delete the save as a patch-reset step.

The earlier guide attributed generic "compatibility improvements" to 2.05. A detailed official changelog could not be confirmed, so that claim is not repeated. Downgrade compatibility and a complete archived-release inventory remain research gaps.

<a id="51304"></a>
## [51304] Sources and review date

Sources actually accessed: [manufacturer announcement capture](http://web.archive.org/web/20171021111917/http://www.ezflash.cn:80/ez-flash-reform-announced/), [official-origin 2.05 ZIP](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip), [archived tutorial](http://web.archive.org/web/20170726022809/http://www.ezflash.cn:80/ez4quicktutorial.html), [contemporary specifications](https://blog.livedoor.jp/n3ds/archives/1907322.html) and [community kernel/source documentation](https://github.com/pejal-git/ez4-kernel).

Reviewed 2026-12-29. The 2.05 package, config/manual and update binary were statically inspected and hashed; no update, battery replacement or physical cartridge was tested. Full 2.05 changes, exact original release days and revision-specific downgrade/recovery remain gaps, recorded in [the research log](../../../Resources/Research/Legacy_Research_Log.md).
