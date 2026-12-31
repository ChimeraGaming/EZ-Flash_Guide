<a id="51200"></a>
# [51200] EZ-Flash IV kernel history and safe updates

Applicable Models: identified standard IV boards. Reform shares the later EZ4 family. Early IV Lite, Compact and Deluxe require their own compatibility check.

[Return to Index](../../../README.md#0000) | [Previous Section: III Software](2005_EZ-Flash_III.md) | [Next Section: Reform Software](2017_EZ-Flash_Reform.md) | [Related Guides: IV Reference](../2005_EZ-Flash_IV.md)

Old documentation often calls the EZ4 loader firmware. The user-installed menu/kernel is written from `ezfla_up.bin`. A separate numbered firmware series was not verified. **A shared filename does not prove hardware compatibility.**

<a id="51201"></a>
## [51201] Kernel release directory

Historical client, cartridge loader and patch DLL were separate downloads. The [original 2008 software directory](http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm) identifies EZ4Client 1.03 at `EZ4_20070521.zip`. That retrieved ZIP contains `EZ4_Client.exe`, `EZ4Patch.dll`, a Chinese family manual and a nested `EZ4loader070315.zip` whose payload is `ezfla_up.bin`.

| Loader/kernel | Evidence and date qualification | Changes and compatibility boundary |
| --- | --- | --- |
| April/May 2006 date-coded loaders and clients | [Original manufacturer update collection](http://web.archive.org/web/20060615194304id_/http://www.ezflash.cn:80/cn/article.asp?id=42), with individually dated entries; details below | The collection was edited after its May 15 heading. Printed per-entry dates support a historical chronology, but do not authenticate original package bytes or untouched first-publication times |
| 1.67 / 1.68 / 1.70 | [Dirtie's review updated 2006-07-13](https://gbatemp.net/threads/ez-flash-iv-review.32250/) identifies 1.67/datecode 20060710; [September 2006 discussion](https://www.elotrolado.net/hilo_hilo-informativo-sobre-el-ez-iv-2_593734_s150) names 1.68/1.70 | Contemporary version context; do not date updated review content to its original May 18 post or infer exact first-release days |
| 2006-10-10-labeled loader | [Retrieved original-host ZIP](http://web.archive.org/web/20061102213403id_/http://www.ezflash.cn:80/zip/EZ4loader061010.zip) | Single `ezfla_up.bin`, no text changelog; static strings corroborate Saver paths but do not establish a numbered UI release |
| 2007-03-15-labeled loader | Nested in the retrieved manufacturer EZ4Client 1.03 package | Actual nested archive and `ezfla_up.bin` manifest inspected; no standalone numbered version inferred |
| 1.75 | [Manufacturer 2016 directory](http://web.archive.org/web/20161106144955/http://www.ezflash.cn:80/download/); original `ez4_update_20150108.zip` retrieved | Saver optimization, skin change and SDHC 4/8/16 GB; manufacturer's note says use original SD media to apply update |
| 1.76 | Same manufacturer directory; original `ez4kernel_1.76.zip` retrieved | Fixes halt at 254 Mbit writing a 256 Mbit game; compatibility and saver changes |
| 1.77 | Manufacturer directory entry exists | Its anchor incorrectly targets V-family `2.0RC20.rar`; do not treat that target as an IV package. Actual 1.77 payload not authenticated |
| 1.78 | [Retrieved original-host ZIP](http://web.archive.org/web/20190129031927id_/http://www.ezflash.cn/zip/ez4kernel1.78.zip); contemporary community discussions | Single `ezfla_up.bin`, no text changelog. File-count/display-limit changes are reported, but exact original release day and universal directory limit remain unverified |
| 2.00 | [Original manufacturer announcement, 2017-06-08](http://web.archive.org/web/20170613132229id_/http://www.ezflash.cn:80/ez-flash-iv-kernel-2-00-released/) | Introduces onboard Auto Patch Engine; normal clean GBA files no longer need PC EZ4Client preparation |
| 2.01 | [Original manufacturer announcement, 2017-06-16](http://web.archive.org/web/20170619041859id_/http://www.ezflash.cn:80/ez-flash-iv-kernel-2-01-released/) | Generated patch-data reuse improves later launches. Announcement date differs from ZIP datecode 20170615; published timings are one manufacturer benchmark, not guaranteed results |
| 2.02 | [Original manufacturer announcement, 2017-07-12](http://web.archive.org/web/20170719190915id_/http://www.ezflash.cn:80/ez-flash-iv-kernel-2-02-released/) | Adds GSS and configurable keys; credits kuwanger's code; compatibility incomplete and L+B bypass documented |
| 2.03 | [Original manufacturer announcement, 2017-07-17](http://web.archive.org/web/20170808141653id_/http://www.ezflash.cn:80/ez-flash-iv-kernel-2-03-released/); [actually retrieved manufacturer forum post](http://web.archive.org/web/20180831164301id_/https://gbatemp.net/threads/ez4-kernel-2-03-released.477687/) | Global/per-game GSS controls; forum post additionally reports GSS compatibility and fixes unwanted appended data when disabled. It does not describe appending unwanted data as a new feature |
| 2.04 | [Original manufacturer announcement, 2017-10-30](http://web.archive.org/web/20171103193552id_/http://www.ezflash.cn:80/ez4kernel-2-04-released/) | Adds Reform support; explicitly says IV users may update or remain on 2.03. Original-host datecoded ZIP retrieved; older packages are not automatically Reform-safe |
| 2.05 | [Original-host package](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip) retrieved; binary and config statically inspected | ZIP filename `ez4_20180104.zip` is not alone proof of public release day. Detailed independent 2.05 changelog remains Unknown |

The original Chinese collection prints a May 15 heading but contains updates through May 25 in the June 15 capture. The table below preserves **its individual dated entries and component labels**, rather than assigning every update to the heading date or deriving dates only from filenames. Original payloads for these entries were not all retrieved or executed. [Actually read manufacturer collection](http://web.archive.org/web/20060615194304id_/http://www.ezflash.cn:80/cn/article.asp?id=42).

| Printed update date | Component label in the collection | Documented change and boundary |
| --- | --- | --- |
| 2006-04-24 | Loader and client 20060424 | Historical DS-mode compatibility update; not a Reform package. |
| 2006-04-25 | Loader and client 20060425 | Loader adds 2 GB miniSD support; client chooses its initial Chinese/English display from the host language. |
| 2006-04-27 | EZ4Patch datecode 20060425 | Separate patch-library update, not another newly numbered full client; the entry reports improved historical DS compatibility. |
| 2006-04-28 | Loader and client 20060428 | Loader corrects a GBA-mode power-loss indication and strengthens automatic save handling; client displays supported archive/program types together. |
| 2006-04-29 | Client 20060429 | Fixes an NDS file being transferred with a GBA extension after opening a RAR archive. |
| 2006-04-30 | Loader and client 20060430 | Loader improves NDS save-size detection/backup; client adds clean-image CRC checking, with translated images not yet in its CRC table. |
| 2006-05-08 | Loader and client 20060508 | GBA soft-reset key becomes L + Up + A + B; client updates its patch library and historical DS list. |
| 2006-05-10 | Loader 20060510 | Reports a backup fix for NDS 2 Mbit FLASH-save games. Another item within the same block carries datecode 20060511, so its component/date assignment is not silently normalized. |
| 2006-05-11 | Loader 20060511 | Separately listed fix for backing up NDS 2 Mbit FLASH saves from GBA mode. |
| 2006-05-15 | Loader/client 20060515; client second update noted | Game-specific DS compatibility/save-backup fixes; this entry requires resending affected prepared images through EZ4Client after the kernel update. |
| 2006-05-18 | Client 20060518 | Adds batch file selection. |
| 2006-05-24 | Loader and client 20060524 | Adds NDS long filenames and page controls. Back up old saves before renaming; finish pending NDS backup in NDS mode because GBA long-name support is not yet present. |
| 2006-05-25 | Loader 20060525 | Adds long filenames in both NDS and GBA modes; keeps the old-save basename migration and PC-backup advice. |

Modern package manifests for `ez4_20170608.zip`, `ez4_20170615.zip`, `ez4_20170717.zip`, `ez4_20171030.zip` and 2.05 are recorded in [the package ledger](../../../Resources/Research/Claims/legacy_packages.json). Numbered 2.00–2.04 announcement dates now come from actually recovered manufacturer pages, with secondary collections retained as cross-checks. Do not assign a release day solely from a ZIP's datecode; 2.05's detailed original change announcement remains unrecovered.

Code credits also require the original developer's context. The manufacturer 2.02 post thanks kuwanger; [kuwanger's own July 20 reply, post 32](https://gbatemp.net/threads/ez4-kernel-2-02-released.477182/page-2) credits **Dwedit chiefly for sleep code** and describes his added reset work. He also warns of game-specific issues. This is shared community-code provenance, not proof of universal GSS compatibility.

<a id="51202"></a>
## [51202] Manufacturer links and compatibility

| Resource | Evidence actually obtained | Remaining limit |
| --- | --- | --- |
| [Current manufacturer directory](https://www.ezflash.cn/download/) | Earlier automated request blocked; Legacy tab read in the ordinary browser on 2026-12-30 | Binary retrieval and historical archive inspection are recorded separately; the earlier request failure is retained. |
| [2016 manufacturer directory](http://web.archive.org/web/20161106144955/http://www.ezflash.cn:80/download/) | Original archived HTML read | Includes a wrong 1.77 download target; labels need checking |
| [Official-origin 2.05 ZIP](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip) | Downloaded for static inspection; ZIP SHA-256 `046c0ea3deae8458c2855532ef228e147bfbf2cb0b58b1d612680705b30d491f` | No cartridge/update execution |
| [Original quick tutorial](http://web.archive.org/web/20170726022809/http://www.ezflash.cn:80/ez4quicktutorial.html) | Archived HTML and package copy read | Memory-unit and save-folder wording contain conflicts |
| [Original 2007 client/manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip) | ZIP, Chinese manual and nested loader manifest read | Historical family instructions do not qualify all later boards |

The inspected 2.05 update binary is 1199562 bytes, SHA-1 `2884e3e622f100250660bc2810245ba552b90cdb`, SHA-256 `9a3c9f4ec1bb5711fcf6aa394dcf196941be9b599c7dc7d95cce32f63530541c`. These identify the retrieved payload, not every file sharing its filename. Keep exact provenance and compare any separately obtained package before use.

Original miniSD update media and later normal-use SDHC media are separate compatibility questions. The manufacturer's 1.75 note requires original SD to install before using SDHC. The [later original-miniSD upgrade discussion](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/) describes the remaining bootloader/media details as Community Reported. Exact 2.05/SDHC support for every Lite/Compact/Deluxe revision remains unqualified.

<a id="51203"></a>
## [51203] Back up and install a matching kernel

1. Start the current kernel normally; let pending save backup finish without holding `L`.
2. Copy the complete card and `SAVER` directory to two external locations.
3. Record board/slot type and installed version.
4. Read the matched package's hardware/media instructions. Use a charged console and supported spare card for experiments.
5. Place the matched extracted `ezfla_up.bin` at the card root.
6. Hold `R` while starting GBA mode; keep power stable until update completion.
7. Restart, check the displayed version and remove the installer after success, keeping a PC copy.
8. Test an expendable supported program prepared for the selected release, then complete a save/menu-backup/reload cycle before restoring a large library. Supported 2.x accepts clean GBA files; the historical client-prepared game branch needs its matching generated save as described below.

The updater procedure is documented by the [2006 tested review](https://gbatemp.net/threads/ez-flash-iv-review.32250/). Follow the exact package readme for original miniSD update-media requirements. exFAT support is not documented.

The original 2007 manual, section 2.2 item 6 and section 3.3, requires transferring and preserving both the prepared game and its client-created `saver/<game-basename>.sav`. A missing or deleted matching file breaks the documented backup/loading workflow. Preserve existing progress before preparing the same game again; this historical requirement is not an instruction to manufacture blank saves on 2.x. The 2.05 tutorial instead says `SAVE`, while the 2.05 binary contains `/SAVER` at zero-based offset 5996. Preserve the documentation conflict and check the actual installed loader's output. Do not rename a working directory or delete a required save stub to match a different document. [Original client/manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip); [reviewed 2.05 package](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip).

For the historical DS interface, section 3.3 distinguishes automatic backup, which any key or touchscreen input can skip, from forced backup, which cannot be skipped. That interface is distinct from the GBA loader's `L` control above. Leave the DS controls alone until the backup completes. This manual context does not qualify modern 2.x or GBA support on Compact.

<a id="51204"></a>
## [51204] Patches, GSS and skins

Supported 2.x kernels generate `PATCH` data. If replacing a ROM under the same filename, back up then rebuild only the matching generated cache. Do not delete the normal save to rebuild a patch.

| Control | Documented later EZ4 behavior |
| --- | --- |
| `A` | Normal PSRAM load |
| `L + B` while launching | Bypass GSS |
| `L + A` while launching | Hard-reset load |
| `SELECT` on a GBA file | Write NOR |
| `L + SELECT` | Write without GSS |
| `L + Up + B` in patched game | Return to menu |
| `L + R + Start` | Enter software sleep |
| `Start + Select` | Wake |

Controls depend on kernel and `KEYSET.CFG`; see [later setup documentation](https://gbasp.ru/ezflash4-en.html). A custom skin may contain a complete older kernel and can downgrade features or remove board support. Verify both skin and kernel versions before flashing.

<a id="51205"></a>
## [51205] Recovery, downgrades and archived versions

If the updater still runs, a known-good matching package and supported spare card may recover the menu after contacts, media and power are checked. Do not rename another model's kernel to force installation. No universal safe recovery for an unbootable board was verified.

A crash can be a patch conflict rather than failed PSRAM. An out-of-space error can be a capacity limit. A lost newest save can result from skipped backup or retention-battery failure. Test clean games, cards and consoles before claiming a chip defect.

Downgrade compatibility across every revision is Unknown. Old versions may require client-patched games or lack modern card support. Retain working packages/readmes locally. Historical source links document preservation; no unsupported or unauthorized binary mirror is supplied as an installation substitute.

<a id="51206"></a>
## [51206] Sources and last review

Primary evidence: [2016 manufacturer directory](http://web.archive.org/web/20161106144955/http://www.ezflash.cn:80/download/), [original 2007 client/manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip), [original 2.05 ZIP](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip), [archived quick tutorial](http://web.archive.org/web/20170726022809/http://www.ezflash.cn:80/ez4quicktutorial.html) and original-host CDX inventory. Static package details and hashes are in [the package ledger](../../../Resources/Research/Claims/legacy_packages.json).

Independent cross-checks include [Dirtie's tested IV review](https://gbatemp.net/threads/ez-flash-iv-review.32250/), [historical announcement collection](https://www.elotrolado.net/hilo_nuevo-update-kernel-2-05-para-ez4-y-goomba-color-05-04-2019_2070973), [later setup research](https://gbasp.ru/ezflash4-en.html), [pejal-git's kernel documentation](https://github.com/pejal-git/ez4-kernel) and the [miniSD upgrade discussion](https://gbatemp.net/threads/i-need-help-to-update-my-ez-flash-iv-and-how-to-install-the-games.586314/).

General review 2026-12-29; targeted 2006 manufacturer chronology and save-migration follow-up 2026-12-30. Static binary hashes were calculated; no update was executed and no physical cartridge or repair was tested. Untouched first-publication times and bytes for many early updates, a complete 2.05 change list, Lite-family modern compatibility and universal recovery/downgrade remain open. See [the research log](../../../Resources/Research/Legacy_Research_Log.md).
