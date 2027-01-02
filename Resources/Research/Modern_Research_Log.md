<a id="16400"></a>
# [16400] Modern GBA primary-source audit

[Return to Index](../../README.md) | [Previous Section: Sources](../README.md) | [Next Section: Model Coverage](Coverage.md)

Applicable models: original OMEGA, original Definitive Edition Rev.A/Rev.B, Air, and the separate blue Definitive Edition B. Research opened 2026-12-29; latest visual-reference follow-up 2026-12-30 UTC. Status: ongoing research. [Claim records](Claims/modern.json) and [image candidates](Claims/modern_images.json) record source access and remaining limits separately from the presence of page headings.

<a id="16401"></a>
## [16401] What was examined

The reopened audit recovered complete manufacturer product pages, user manuals, programming documents, a revision announcement and five original update archives. It also retrieved current official GitHub commit histories and pinned source files. PDF text was extracted and relevant PCB, menu and instruction pages were visually checked. Package members and binary digests were inspected without executing or flashing firmware.

The ledger currently contains 185 individual claims across four models. These records cover the findings reviewed in this pass; they are not a declaration that every technical claim in the guide has passed an exhaustive audit. Each record gives its exact source, page/section/code locator, evidence class, access state, review date and limitation.

<a id="16402"></a>
## [16402] Recovered manufacturer publication records

| Product | Manufacturer metadata | Recovered capture |
| --- | --- | --- |
| OMEGA | Product page published 2018-03-23, 02:20:41 UTC | [2018-03-26 product page](http://web.archive.org/web/20180326063032id_/http://www.ezflash.cn:80/product/omega/) |
| Original DE | Product page published 2021-01-11, 02:37:58 UTC | [2021-01-11 product page](http://web.archive.org/web/20210111161856id_/https://www.ezflash.cn/product/ez-flash-omega-definitive-edition/) |
| Air | Product page published 2025-07-17, 07:22:20 UTC | [2025-07-21 product page](http://web.archive.org/web/20250721144007id_/https://www.ezflash.cn/product/ez-flash-air/) |
| Blue DE B | Product page published 2026-05-26, 03:48:57 UTC | [2026-05-27 product page](http://web.archive.org/web/20260527164453id_/https://www.ezflash.cn/product/ez-flash-omega-definitive-edition-b/) |

OMEGA uses OpenGraph `article:published_time`; the other three captures expose JSON-LD `datePublished`. These identify manufacturer page publication. First factory production, dealer shipment and regional retail availability require their own evidence.

The [manufacturer's original DE announcement](https://gbatemp.net/threads/ez-flash-omega-definitive-edition-announced.580634/) is dated January 11, 2021. EZ-Flash2's post #3 reports dealer packages sent that day. OMEGA's March 29 review release fields and the earlier March 23 manufacturer page record therefore remain separately described events.

<a id="16403"></a>
## [16403] Physical memory and PCB evidence

| Documented sample | Primary evidence | Scope |
| --- | --- | --- |
| OMEGA | `S71GL064A08`: 64 Mbit loader NOR and 8 Mbit SRAM; `S98WS512PE0`: 512 Mbit game NOR and 256 Mbit PSRAM | [Official programming document, pages 1-3](https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/docs/EZ-FLASH%20OMEGA%20DOCUMENT.pdf) |
| Original DE Rev.A | The same two MCP families plus `FM28V100`, 1 Mbit FRAM | [Official programming document, pages 1-2](https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/EZ-FLASH%20OMEGA%20DE%20DOCUMENT.pdf) |
| Air launch sample | `HY62U8100B` family visible in the official FAQ's PCB photograph | [Complete official FAQ, page 6](http://web.archive.org/web/20250721150540id_/https://www.ezflash.cn/air.pdf#page=6) |
| Blue DE B | Manufacturer confirms 512 Mbit direct loading, 960 Mbit usable game NOR and FRAM | [Recovered manufacturer product page](http://web.archive.org/web/20260527164453id_/https://www.ezflash.cn/product/ez-flash-omega-definitive-edition-b/) |
| Identified BLUE user sample | Blue `EZODE-B` and `98WS01GPF0FW003` package marking visibly inspected; full FPGA suffix and opposite side unresolved | [Original user photograph](https://i.redd.it/j21gywq4oymh1.jpeg); one board only |

The OMEGA/DE documents resolve a previous working-memory gap: 8 Mbit SRAM is 1 MiB. The original DE's two 64 KiB FRAM banks together hold 128 KiB. The code copies both banks for larger saves; this does not establish any need to save twice. The physical working SRAM and the game's save protocol are different concepts.

The Air SRAM family is 128K x 8, equivalent to 1 Mbit or 128 KiB, according to the [actual preserved Hynix scan](https://datasheet.datasheetarchive.com/originals/scans/Scans-060/DSA2IH0067966.pdf), PDF page 1 (printed page 119). PDF page 2 (printed page 120) carries the Hynix logo and ordering table. Both pages were visually inspected. This resolves the independent review's inconsistent byte/bit conversion. The earlier revision 13 locator was only indexed and is superseded by this retrieved artifact. Full chip suffixes and substituted production batches still require matched photographs.

The manufacturer's [January 2022 original-DE revision announcement](http://web.archive.org/web/20220524153950id_/https://www.ezflash.cn/ez-flash-omega-definitive-edition-added-a-new-revision/) explicitly identifies Rev.A as LX9/`OMEGA DE` and Rev.B as LX16/`EZODE`, with the same features/kernel and different FPGA firmware. Its metadata gives January 18 publication; its displayed modified date is January 20. The 2026 blue `EZODE-B` remains a separate product.

The programming document's OMEGA sample itself has a blue PCB. Color alone is therefore insufficient identification. Use markings, product identity and the correct software family.


Both new official source trees define `First_game_address = 0x00800000`, `NOR_end_address = 0x08000000` and `NOR_FAT_SIZE = 960`. The logical map therefore reserves 8 MiB before the 120 MiB game region; it is no longer inferred solely from advertised usable capacity. This is source-level allocation evidence, not a raw-die measurement. [Air definitions](https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/ez_define.h#L18-L55), [blue definitions](https://github.com/ezflash-team/ezbluekernel/blob/109f1a050d9c35008379ce61ae40d05dc528c614/source/ez_define.h#L18-L57).

A [firsthand May 29, 2026 blue inspection](https://www.omega.im/922/) reports `S98WS01GPF0FW003`, removal of the separate kernel MCP and `FM28V100-TG` FRAM. Its author explicitly published no PCB photographs. The findings are retained as sample-specific community observations. Later GBAtemp posts quoting that article do not count as independent physical corroboration.

<a id="16404"></a>
## [16404] Saving instructions changed by complete-source review

The OMEGA manual inside the retrieved 1.10 package specifies a native-save delay of at least 2-3 seconds and suggests counting to five. For its embedded-emulator path, the same manual's final IMPORTANT NOTE specifies `L + R`, a wait and power-off, warning against choosing EXIT. The earlier guide's generic instruction to exit after waiting was corrected for this stock path. Different kernels and emulator builds need their own documented procedure. [Original package containing the manual](http://web.archive.org/web/20260602225245id_/https://www.ezflash.cn/zip/omegakernel20240905.zip).

The full original DE FAQ documents pending-save backup and Mode A/B overwrite risks on pages 1, 3, 9 and 13. The full Air FAQ documents its corresponding SRAM workflow on pages 1-3 and 7. These complete documents now replace reliance on indexed snippets. [Original DE FAQ](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf), [Air FAQ](http://web.archive.org/web/20250721150540id_/https://www.ezflash.cn/air.pdf).

Static review of the published original-DE 1.06 source found another limitation: `Check_save_flag` calls the backup routine and then clears pending metadata without checking its return value. Cancelling the prompt also reaches that clearing code. This describes the inspected source's control flow; hardware incidence and runtime behavior have not been reproduced. Users should not assume that a failed or declined backup remains queued. [Pinned source, lines 1813-1874](https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/source/ezkernelnew.c#L1813-L1874).


The later official Air and blue source inspections show the same control-flow concern: metadata is cleared after the backup prompt, including cancellation, without checking the backup routine's result. This extends the documented static observation to the inspected revisions; it remains separate from hardware incidence. [Air lines 1634-1688](https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/ezkernelnew.c#L1634-L1688), [blue lines 1987-2049](https://github.com/ezflash-team/ezbluekernel/blob/109f1a050d9c35008379ce61ae40d05dc528c614/source/ezbluekernel.c#L1987-L2049).

<a id="16405"></a>
## [16405] Update packages and checksum discrepancy

| Retrieved original package | Inspected binary | Bytes |
| --- | --- | --- |
| `omegakernel20240905.zip` | `ezkernel.bin`, OMEGA 1.10 | 1,400,972 |
| `omegade-k1.06-fw7.zip` | `ezkernelnew.bin`, original DE 1.06 | 2,562,524 |
| `air20250922.zip` | `ezairkernel.bin`, Air 1.04/FW3 | 2,123,424 |
| `air20260929.zip` | `ezairkernel.bin`, Air 1.06/FW5 | 2,123,424 |
| `omegade-B-F3K102.zip` | `ezbluekernel.bin`, blue B 1.02/FW3 | 2,124,252 |

Recorded SHA-1 digests identify the inspected files:

```text
OMEGA 1.10:
ecbcddbde9e398103b47844e6c5d3c23167afc6d

Original DE 1.06:
939be5c5aef62c3465b99d7bdd8311db1c96ac1a

Air 1.04/FW3:
dd3c9e089d8142193d08b71555ba3cec68cbc03f

Air 1.06/FW5:
facf8094914bb23bf19f4d9a45c7f81547230c61

Blue B 1.02/FW3:
ff66ff0413dea3715023c8f04e51faaf96b87014
```

The original DE 1.06 binary matches the [official repository file at commit `12cb68be`](https://github.com/ez-flash/omega-de-kernel/blob/12cb68be1d24152f7b6a68ed2abfca0725337207/ezkernelnew.bin) byte for byte. The retailer's `7243068080de03140f07dbd01ff7520f7713531b` digest instead matches the [official 1.05 file at commit `3d308354`](https://github.com/ez-flash/omega-de-kernel/blob/3d3083548f4177941b22e9e22b051f75243aad38/ezkernelnew.bin). The retailer's first DOWNLOAD link was separately checked December 30, 2026 and correctly points to the manufacturer's `omegade-k1.06-fw7.zip`. This comparison identifies stale checksum text; it does not establish that the linked payload is 1.05.

The Air digest above belongs to the inspected 1.04/FW3 package. Its reuse in retailer 1.05/FW4 text cannot validate that intermediate payload, which was not retrieved. The current 1.06/FW5 package was subsequently downloaded from the live manufacturer page; its distinct digest is recorded above, along with the current blue 1.02/FW3 package. Both match the manufacturer listing. Full current package fingerprints and exact member timestamps are in [modern_packages.json](Claims/modern_packages.json). Manufacturer capture and package provenance are recorded in the [claim ledger](Claims/modern.json). Inspection did not include running an updater or testing an update on a cartridge.

<a id="16406"></a>
## [16406] Air's previously omitted revoked release

The actual `changelog.txt` in the manufacturer's archived `air20250922.zip` documents firmware 2/kernel 1.03 as buggy and revoked. The public download-page excerpt omitted it. The earlier statement that no separate 1.03 changelog had been published was corrected in both the model and detailed history.

The subsequently retrieved current 1.06/FW5 package's full original changelog corroborates every intermediate version heading and the revoked entry. It also confirms the FW5 NOR erase/delete-first-use requirement. The historical 1.04 and current 1.06 payloads have separate recorded fingerprints. No recommendation to install the revoked release or force a downgrade follows from preserving that history. [Recovered original package](http://web.archive.org/web/20260602225259id_/https://www.ezflash.cn/zip/air20250922.zip).

<a id="16407"></a>
## [16407] Source dates and release dates

Official GitHub metadata identifies OMEGA's `k1.10` source commit as September 6, 2024, and original DE's `k1.06` source/binary commit as September 8, 2025. Package filenames and commit publication times are kept separate from first public binary-release times. [OMEGA commit](https://github.com/ez-flash/omega-kernel/commit/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457), [original DE commit](https://github.com/ez-flash/omega-de-kernel/commit/12cb68be1d24152f7b6a68ed2abfca0725337207).

An initially incomplete check examined only the historical `ez-flash` account. Further provenance research recovered EZ-Flash2's **December 14, 2025 announcement** that the team lost access to that account and moved to **`ezflash-team`**. The [manufacturer's announcement, post #1](https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/) establishes this new account as an official source, rather than relying on a community fork's attribution.

The current account exposes seven repositories: `ez3manage`, `ez3pda`, `omega-kernel`, `omega-de-kernel`, `ezairkernel`, `ezbluekernel` and `ezgbkernel`. Air's [initial December 14, 2025 source commit](https://github.com/ezflash-team/ezairkernel/commit/3636dfeb28de53ac1d6752c153125fb5ba270102) explicitly says Kernel 1.04. Its `image.bin` exactly matches the suffix at byte offset `0x100000` in the independently retrieved original 1.04/FW3 updater.

The [October 14, 2026 Air source revision](https://github.com/ezflash-team/ezairkernel/commit/ceab997cce40f87d99e03dd807818520c577b00a) defines firmware 5. Its resource image's 464,544-byte firmware block matches the expected CRC32 `A6AAFD98`. Blue source was [uploaded November 10, 2026](https://github.com/ezflash-team/ezbluekernel/commit/109f1a050d9c35008379ce61ae40d05dc528c614); it defines firmware 3 and its corresponding resource block matches CRC32 `22DD74FA`. Both current distribution ZIPs were subsequently retrieved. Their updater resource suffixes, beginning at byte offset `0x100000`, exactly match their respective pinned official `image.bin` files. The binaries include the expected `1.06` and `1.02` version markers. This checks package/resource consistency, without reproducing a source build or testing hardware installation.

<a id="16408"></a>
## [16408] Authentic image candidates

The [image candidate file](Claims/modern_images.json) records 28 candidates: 18 observed product-gallery URLs, two official programming-document pages, the original Rev.A/Rev.B comparison, the Air FAQ's board photograph, two independent full-resolution Air/original-DE comparison photographs, three original thumbnail conversion screenshots and one Usenti exporter screenshot. One observed OMEGA gallery image failed retrieval and is flagged accordingly. Product photos were visually inspected where retrieval succeeded; unreadable part markings remain unreadable in the documentation.

Product-gallery photos retain manufacturer copyright, with no explicit image reuse license located. They are cataloged for source linkouts pending rights clarification. The official source repositories contain Apache-2.0 licenses and programming PDFs, but the image-specific scope is separately flagged for review before extracting or rehosting photographs. No hardware photograph was generated or invented. The two August 2025 review photographs were accessed at their actual full-resolution image links and visually inspected. They corroborate Air SRAM/FPGA/MCP markings. The lower original-DE board is not evidence for the separate blue B product.

<a id="16409"></a>
## [16409] Current unresolved evidence

| Question | Current state | Evidence still needed |
| --- | --- | --- |
| Air FW5/K1.06 release timing | Current ZIP, original changelog, manufacturer digest and source resource image inspected | Exact first public publication time, distinct from internal September 29 ZIP timestamps |
| Blue FW3/K1.02 release timing | Current ZIP, manufacturer digest and source resource image inspected | Exact first public publication time, distinct from internal August 10 ZIP timestamp and November 10 source upload |
| Blue cell and FRAM by batch | Chinese manufacturer explicitly names CR1025; a firsthand report names FM28V100-TG without PCB photos | Matched high-resolution front PCB and cell photographs |
| Air/blue physical flash by batch | Official source now establishes an 8 MiB system reservation and 120 MiB game range in a 128 MiB logical span | Matched physical datasheet and clear component photographs for each batch |
| Power across revisions | Original author's September follow-up now supplies matched Rev.A/Rev.B readings; Air also documented | Comparable blue-B measurements and broader sample coverage |
| Recovery and downgrades | Product-specific original OMEGA/DE references exist | Authenticated current Air/blue recovery procedures and validated compatibility matrix |

Reports of NOR corruption, sleep/state failures or save problems remain tied to their stated board, software and console conditions. This review does not convert them into universal hardware-defect claims.


Blue recovery has a primary caution beyond file-name compatibility: EZ-Flash2's December 3, 2026 [post #3](https://gbatemp.net/threads/looking-for-a-working-eeprom-dump-for-the-ez-flash-omega-definitive-edition-b.685388/) warns that individual cards have different device data and writing another card's dump can cause permanent damage. This review records the defensive repair guidance only; it did not obtain dumps or inspect protected device internals.

<a id="16410"></a>
## [16410] Retrieval method and access limits

Initial automated requests to live manufacturer pages, manual URLs, no-www variants, RSS and public WordPress REST routes returned HTTP 403. The normal browser route subsequently completed the manufacturer's passive security check and exposed the live official download page and current package links. The two current ZIPs were downloaded through those visible links without bypassing a security control. The initial Archive HTTPS attempt encountered a local certificate-chain encoding compatibility issue. Normal public HTTP CDX, availability and replay endpoints subsequently returned the actual capture records and full payloads using the standard client configuration. HTTPS certificate-chain and hostname verification were not disabled for these source checks.

Capture timestamps came from CDX/availability results, rather than guessed snapshot dates. Some replay responses retained gzip transport encoding; those bytes were decompressed before HTML inspection. PDF extraction warnings were followed by visual checks of relevant pages. Cache copies and retrieved binaries stay in the ignored local research directory; the repository publishes evidence records and original-source links rather than redistributing firmware.

<a id="16411"></a>
## [16411] How to review the ledger

Each record in [Claims/modern.json](Claims/modern.json) identifies one statement. `source_access` distinguishes a fully accessed payload from an indexed excerpt or blocked target. `source_locator` names the exact PDF page, archive member, HTML metadata field, forum post or commit-pinned code range. `limitations` preserves sample, date and testing boundaries.

The evidence classification describes the kind of support. Manufacturer source code can establish the inspected control flow without establishing its failure frequency on real hardware. A product specification can establish advertised capacity without measuring a raw flash die. The same distinctions apply to the model pages and comparison records.

<a id="16412"></a>
## [16412] Continuing research

The next work is to identify paired blue-board and cell photographs, extend the newly obtained rear-board part evidence, corroborate physical flash parts against the recovered logical source map, establish exact first package publication dates where possible, and extend hardware-revision and peripheral test records. The current Air/blue payload access gap is resolved. Open questions remain visible in each model's final category and in the claim ledger.

Useful information found in the original guide and earlier research remains preserved in the historical source archive. Current instructions are changed only where the stronger evidence supports the correction. The research date is not a certification that every cartridge, board, program or update procedure has been physically tested.

<a id="16413"></a>
## [16413] Baseline preservation audit

The original four model pages and four firmware histories were read from `Resources/Archive/guide-02446fd.zip` and compared with their active counterparts. All **27 original firmware table rows** remain active: 12 original OMEGA combinations, nine original DE combinations, four Air combinations and two blue B combinations. This includes OMEGA's repeated 1.08 labels, DE's revision-specific firmware combinations and revoked firmware 2, rather than flattening the histories into current-version summaries.

All substantive firmware bullet notes remain in active histories. Current-version labels were updated where newer evidence supports them, and retailer links were relabeled to identify their actual publisher. Air now has six rows after adding current FW5/K1.06 and the revoked FW2/K1.03 recovered from the original manufacturer ZIP; blue now has three rows after adding FW3/K1.02.

The model audit preserved useful loading, mode-transition, NOR, save, battery and peripheral details, while correcting stock `.skn` claims, the blue FAT16 assumption, the Air 1.03 omission and stock OMEGA emulator exit advice. Preservation does not require retaining an instruction contradicted by stronger primary evidence. The archived original remains available for the exact prior wording.

<a id="16414"></a>
## [16414] BLUE issue reports and a narrowly scoped community patch

The [Robert1991 BLUE RTS profile](../Community/BLUE_RTS_Fix.md) records a newly identified original community release, its direct Reddit project link, actual source diff, exact release date and asset fingerprint. Static inspection verified the one-address RTS change and unchanged stock FW3 resource image. The author's SD/addon success report leaves NOR and sleep paths unresolved; it does not establish a universal cure.

A separate [Donkey Kong Country 1 native-save report](https://www.reddit.com/r/EzFlash/comments/1xn6jya/ezflash_omega_definitive_edition_b_donkey_kong/) supplies identified blue hardware, FW3/K1.02 and multiple console/card tests. It remains an attributed report, with no independently established cause. Native in-game saving and RTS loading are kept separate in the model's issue section.

<a id="16415"></a>
## [16415] Revision-specific power follow-up

Makho's [September 2, 2025 addendum](https://www.youtube.com/watch?v=WULtAzBXN7A) explicitly identifies the earlier August video's original DE as Rev.A, then measures both original revisions in the same setup. At 3.7 V, the Rev.A readings are 183/197/200 mA and Rev.B readings are 191/198/203 mA for direct load, NOR and Mode B respectively. The baseline is 154 mA. The model now keeps this retest distinct from the earlier Rev.A run's 186/201/209 mA.

The actual YouTube HTML player metadata and original author's description were retrieved. No audio/video was downloaded. These are published independent measurements on an AGS-001 with a 9380 backlight and consistent brightness, not this guide's own tests or cartridge-only ratings. They provide no blue B measurement.

The continuing blue photo search examined the archived official product gallery and the public CDX index for actual `2026/05/ezode*` image captures. Only five gallery derivatives were returned, all corresponding to the already documented packaging/shell views. Independent Chinese review text explicitly omits board photographs. Original-DE and Air comparison boards are not relabeled as blue. The public June 26 Sina post was subsequently opened through the normal root browser and its nine observed image assets were inspected jointly. All are title/gameplay screenshots, providing no PCB or cell evidence. They were not rehosted. These limits document examined leads rather than claiming that no other photos exist.

<a id="16416"></a>
## [16416] Central tutorial peer review and recovered build instructions

All four stock thumbnail sources use fixed pixel offset `0x36` and a 120 by 80 two-byte image. The renderer therefore consumes 19,254 bytes including header, although the read requests 19,256. An earlier summary could wrongly turn that request into an absolute file-size rejection rule. The model pages and ledger now state the distinction. The original Drumaster thread also notes Thumbmaker's 19,254-byte output in post #5; its author had not retested it at that time.

Three actual Photoshop screenshots were recovered through returned CDX records and visually inspected. They specify swapping red/blue output channels, Windows 16-bit BMP and Flip row order. The renderer copies rows directly and does not parse general BMP orientation. This supports a versioned original-editor conversion recipe while retaining packing/layout verification for other software.

The full Atapi/Sterophonick skinning article was recovered from the [April 14, 2025 capture](http://web.archive.org/web/20250414023729id_/https://atapi.space/site/projects/atlantis/howtoskinsimple). Current source was pinned separately, and actual build/Grit scripts were read. Original SimpleLight uses `source/images`; SimpleDE uses `images`. Grit generates source headers rather than `.skn` files. The author’s Usenti screenshot was retrieved through the original website-source repository and visually checked.

[Creating Themes sections 1014-1015](../../Tutorials/Creating_Themes.md#1014) now preserve a concrete, versioned workflow with those distinctions, actual output names and safe target selection. The copied SimpleDE README's original-OMEGA naming is flagged against the author article and pinned Makefile. The old universal computer requirement for embedded emulation, unsupported 24-bit thumbnail recipe and invented `.skn` compiler remain corrected rather than restored. The original header-offset explanation, image examples and developer credits were reviewed for useful preservation; a concise header-field table remains a suggested central improvement.

<a id="16417"></a>
## [16417] Preserved component documents and production limits

The [Spansion A6 MCP datasheet](https://www.datasheetarchive.com/datasheet/S71PL064JA0/Spansion?term=s71pl064ja0&version=1), November 22, 2004, was retrieved from its public DatasheetArchive record. Its 196-page PDF contains the original family datasheet and component material. Pages 1-2 identify S71PL064JA0 as 64 Mbit NOR plus 16 Mbit pSRAM; page 2 was visually checked and page 16's valid combinations were read. A firsthand report names this part on its older LX16 DE, but supplied no board photo. The model now distinguishes that sample report from the official photographed Rev.A's 8 Mbit working SRAM. Neither working-memory specification replaces the separate FRAM save-memory description.

[Spansion notice 2799](https://datasheet.datasheetarchive.com/originals/library/Datasheets-SW19/DSASW00371440.pdf), July 14, 2010, was also retrieved and visually inspected. It places related S98WS01GPF0FW0030 variants in a 512M DDR SDRAM MCP group. Its product-identification and final affected-part lists differ, so no universal lifecycle, per-board BOM or unexposed Air RAM feature is inferred. The usable logical memory map remains grounded in the official kernel source.

The [current Infineon FM28V100-TG page](https://www.infineon.com/part/FM28V100-TG) independently confirms the part family as 1 Mbit/128K x 8 nonvolatile FRAM. Direct PDF retrieval encountered a certificate-chain error and no verification check was disabled; the actual manufacturer HTML specification was accessed instead. An attempted alternate S71 mirror timed out or returned 404; the subsequently accessed DatasheetArchive payload supplies the cited component evidence.

<a id="16418"></a>
## [16418] Native cheat-format preservation

The original baseline cheat tutorial was compared with the active page. A small native-format example is restored in [Cheats 0905](../../Tutorials/Cheats.md#0905), using deliberately hypothetical homebrew RAM locations. Actual game-specific codes are not required to explain a section heading, selectable entry, hexadecimal byte list, address offset, semicolon or little-endian value.

The actual [manufacturer library capture](http://web.archive.org/web/20200825005627id_/http://www.ezflash.cn/zip/omegacheatlibrary.zip) was retrieved after the public CDX query returned that timestamp. The ZIP contains 5,059 entries, including 2,491 English and 2,371 Chinese `.cht` files, the directory entries and `CHEAT/GameID2cht.bin`. Its SHA256 is `cfd12791e78068c1bf16e999996766d19c92eb5f636ef73b663672e3800d7944`. The inspected English entry uses CRLF line endings and trailing `[GameInfo]` metadata. The pinned original Omega 1.10 parser, address mapper and byte-store routine were read, with the corresponding original DE 1.06 mapper checked separately. No code or loader was executed.

Chimera__Gaming's [June 2025 original report](https://gbatemp.net/threads/ez-flash-omega-ded-i-need-help-with-custom-cheats.671909/#post-10667087) remains credited in [Cheats 0906](../../Tutorials/Cheats.md#0906), alongside Localhorst86's diagnosis that the requested operation was a ROM modification. The guide preserves the compatibility distinction and reported troubleshooting outcome without reproducing protected game codes, encrypted-code handling or patch internals. The report does not establish a universal path-length limit.

<a id="16419"></a>
## [16419] Original Omega shell procedure evidence

The launch gallery's packaging and two-cover photographs were visually rechecked. They show the original Omega and an alternate short front cover. The English and Chinese manuals in the official 1.10 package and the recovered March 29, 2018 manual contain no shell/screw procedure. A mechanical walkthrough must therefore identify its actual supporting sources rather than attribute its steps to those manuals.

Tom White's [firsthand April 2018 article](https://gbatemp.net/threads/ezflash-omega-gba-flash-cart-in-house-at-gbatemp.500357/page-9), in the opening article repeated above the replies, describes sliding shell clips and a middle screw. The [retailer setup page](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Setup.html?fullSite=1) separately gives one rear screw, a small Phillips driver, board seating and microSD-slot alignment. These support retaining a carefully scoped original Omega cover-change procedure. Exact slide direction, driver number and torque were not established. No procedure was generalized to original DE, Air or BLUE, and no hardware was handled.

<a id="16420"></a>
## [16420] Focused original DE Rev B photograph search

A further search sought a legible original `EZODE`/`XC6SLX16` board pair that could independently check the [Chinese sample report](https://www.omega.im/922/) naming `S71PL064JA0BAW07` and `S98WS512PE0FW020`. No stronger paired-board photograph was established in the avenues below. This result leaves the report sample-specific; it neither disproves the stated parts nor extends them to every Rev B cartridge.

| Avenue examined | Actual result and limit |
| --- | --- |
| English searches for original DE Rev B, LX16, S71PL, Spansion and PCB photographs | Results repeatedly returned the already identified early LX9 samples, manufacturer revision illustration, retailer stock images and text-only revision descriptions. Image-search descriptions were treated as leads, not as verified chip readings. |
| Chinese `EZODE` teardown/board/image searches and Japanese DE disassembly/board-photo searches | No newly legible Rev B pair was identified. The Chinese article explicitly supplies no photographs; its complete part strings remain an attributed written report. |
| [Joe Greathead's guide](https://joevg.dev/guides/omega-definitive-edition/) | Actual page retrieved and parsed: no image elements. Its revision-identification text is not photographic corroboration of the MCP parts. |
| [Retro Fixer's flashcart guide](https://retrofixer.it/en/flashcarts/) | Actual page and image URLs examined. The filename containing `EzBvo8o.png` was retrieved and visually checked, but is a Sega 32X comparison, not EZ-FLASH hardware. Other text repeats revision identification without supplying the required new component view. |
| [Gekkio's hardware-photo repository](https://github.com/Gekkio/gb-hardware-db) | Actual default-branch tree retrieved, not truncated. No `ezflash`, `ez-flash`, `omega` or `flashcart` paths were returned. This is a bounded repository check, not a claim about every hardware database. |
| [Phosphor_DE repository](https://github.com/f3bandit/Phosphor_DE) | Actual image-path tree retrieved. The listed images are launcher/UI art and a walkthrough, not a Rev B PCB pair. No protection, key or dump internals were inspected. Global GitHub filename/content searches for `EZODE` and `S71PL064JA0` also returned no identified paired-board photograph. |
| [GBAtemp cartridge-fit thread](https://gbatemp.net/threads/ez-flash-omega-de-freezing.667050/) | Jham reports `EZODE` Rev B in post 1. Post 5 links [2.jpg](https://gbatemp.net/attachments/2-jpg.486195/) in a paper-fit discussion. That observed image URL was inaccessible in the web tool and returned HTTP 403 to the normal static client. It is cataloged as an uninspected candidate, with no visible-board or chip claim. |
| [GBAtemp repair discussion, page 4](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/page-4), [page 5](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/page-5), [page 6](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/page-6) and [page 7](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/page-7) | Accessible text was checked for relevant image attachments. Located examples describe Junior display glitches or game error screens, not the required original DE component pair. Pages 2 and 3 were inaccessible through the web tool. The separate [2022 clock thread](https://gbatemp.net/threads/ez-flash-omega-definitive-edition-clock-not-working.609142/) supplied no identified paired-board attachment. |
| [Makho's September 2025 Rev B addendum](https://www.youtube.com/watch?v=WULtAzBXN7A) | The actual author description establishes an original Rev B test sample. The exact poster URL observed in the cached player metadata was retrieved and visually checked; it shows a console/power setup without a legible MCP marking. The full video was not inspected, so it remains a possible video-only lead rather than a claimed negative result. No audio/video was downloaded. |

The new forum candidate is kept separate from inspected photographs in [modern_images.json](Claims/modern_images.json). None of these findings establishes a complete Rev B bill of materials or changes the documented distinction between early `S71GL064A08` samples and the later sample-reported `S71PL064JA0` family. A useful next photograph must show an identifiable original Rev B board, a readable complete MCP marking and preferably the reverse side of the same cartridge. Attribution and image-specific reuse permission remain necessary before any rehosting.

<a id="16421"></a>
## [16421] Access-label reconciliation and actual Hynix artifact

An audit found six stale `source_access=indexed` records. The original DE announcement's full post text was read again, including EZ-Flash2's January 11 announcement and same-day dealer-package statement. Actual YouTube HTML/player metadata supplies the full author descriptions for Makho's RTC-cell repair and August power measurements; the September description independently identifies the earlier DE as Rev A. Those records now say `accessed`, with explicit limits: metadata/description access does not mean the full videos were watched, and no audio/video was downloaded.

The Air SRAM locator required a substantive correction. Earlier wording named a revision 13 datasheet and pages without a retrieved PDF; the cited JakeElectronics document was only indexed. The normal live Jake request remained HTTP 403. A separate actual [DatasheetArchive record](https://www.datasheetarchive.com/datasheet/fb4b800e025a3fe3?term=HY62U8100B) exposed an observed [manufacturer-scan PDF](https://datasheet.datasheetarchive.com/originals/scans/Scans-060/DSA2IH0067966.pdf), which was downloaded and visually inspected.

The 11-page scan is 278,518 bytes, SHA256 `521c22e28f4cb982a232d449267ef842b8c95fc9775512ea3cff6fabf45295eb`. PDF page 1, printed page 119, identifies `HY62U8100B`, 1 Mbit and 131,072 words by 8 bits. PDF page 2, printed page 120, has the Hynix logo and ordering table. The model, data sources and claim 20800-015 now cite this actual artifact. This scan does not establish revision 13, so that locator was removed. The observed Air board marking and component-family capacity remain separate from a claim about every production batch.

The sixth record, 20900-022, is now supported by the full public BLUE Reddit page read through the normal root browser. Its exact test scope and newly inspected photograph are documented below. All access labels describe the particular artifact actually reached, not general confidence in a publisher.

<a id="16422"></a>
## [16422] Identified BLUE rear-board image and launch-path reports

The [original public report](https://www.reddit.com/r/EzFlash/comments/1w4n2oi/ez_flash_omega_definitive_edition_b_ezodeb/) by SmellMop- became fully readable through the normal root browser. The image manifest maps its observed original photo to [j21gywq4oymh1.jpeg](https://i.redd.it/j21gywq4oymh1.jpeg). The unchanged full-resolution image was independently viewed by both agents. Blue `EZODE-B` silkscreen and `98WS01GPF0FW003` are legible; the Spartan-6 family is visible. The dark full FPGA suffix and oscillator electrical specifications remain unassigned. No opposite-side FRAM or battery is shown, and this one photograph does not establish every board's BOM. Unknown reuse rights mean source link only, with no rehosting.

The author identifies FW3/K1.02, GBA SP and DS Lite, plus a replacement cartridge with the same symptoms. Reported SD/addon sleep wake freezes after about 30 seconds to one minute asleep, while NOR wake does not; NOR RTS loading freezes, while SD/addon RTS loading does not. Comment `p79o6sy` says an older kernel left firmware 3 in place, without establishing a safe firmware downgrade. Endgegener's comment `19tmkluuwtcrp` retains the community patch's SD/addon-only test scope, unreliable NOR state saving and untested NOR loading/sleep. These are attributed reports, not independent hardware reproductions or universal defect findings.

The original DE Rev B/LX16 photo gap in [16420](#16420) remains separate. A clearly identified BLUE photograph cannot resolve the earlier product's `S71PL064JA0` versus `S71GL064A08` sample question. No device protection, key or EEPROM internals were examined.

<a id="16423"></a>
## [16423] Version-labeled menu references inspected December 30

The visual-reference follow-up inspected actual PDF pages and original image pixels, alongside their surrounding captions. The new references below help distinguish the software interfaces without treating a photographed clock, an archive timestamp or a forum posting date as a firmware release date. All remain source links; no unknown-rights image was copied into the public guide.

| Product and source | What the pixels establish | Important limit |
| --- | --- | --- |
| Air [manufacturer FAQ, page 5](http://web.archive.org/web/20250721150540id_/https://www.ezflash.cn/air.pdf#page=5) | Help screen explicitly reads `FW:1 K:1.00` and `Rev.Air`; reset, cheat, thumbnail, multiboot and file-delete controls are visible. | `Rev.Air` is the pictured software label, not proof of a physical PCB revision. This historical screen is not current FW5/K1.06. |
| Original DE [manufacturer FAQ, page 11](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf#page=11) | Help screen explicitly reads `FW:1 K:1.0`; recent games, thumbnail, multiboot and delete controls are visible. | The manual supplies the original DE identity. No `Rev.A` or `Rev.B` label is visible in this screenshot. |
| Original Omega [Taruru / たるる article](https://gametaruru.net/game/game-other/gba-ez-flash-omega) | The author's settings photograph clearly shows `FW:7 K:1.07`. A separate update photograph shows `Finding [ezkernel.bin]` at `Progress:75 %`. | The article's September 8, 2020 HTML date is marked `updated`; it does not establish first publication or firmware release. A 75% frame is not a completed-update test. |
| BLUE [Wokann post 9](https://gbatemp.net/threads/new-version-ez-flash-omega-definitive-edition-b.682007/) | The original [240 by 160 PNG](https://gbatemp.net/attachments/1780418203249-png.576117/) explicitly reads `FW:1 K:1.01` and `Rev.BLUE`; the Chinese help labels are visible. | The post was published May 31 and edited June 2, 2026. Neither date proves when the screenshot was captured or when the firmware first shipped. This is not a current FW3/K1.02 or physical-board claim. |

Air FAQ page 2 also supplies a clearly captioned mode-A SD browser and NOR-write launch popup. The popup lists `WRITE TO NOR CLEAN`, `WRITE TO NOR ADDON`, `SAVE TYPE` and `CHEAT`; it does not show a clean SD-boot item. Original DE FAQ page 4 instead pictures both `CLEAN BOOT` and `BOOT WITH ADDON`, followed by the two NOR-write options. These are documented historical screens, not a claim that future or custom kernels must share that interface.

Original DE FAQ page 8 pictures the exact NOR commands `LOAD SAV FILE` and `SAVE SAV FILE`. Its adjacent text restricts them to the first NOR game, with transfer directions explained on page 9. The screenshot is useful for recognizing the menu, but is not a pictured save-backup confirmation prompt. The displayed settings clock on page 4 was not used as publication evidence.

The BLUE attachment had previously been unavailable to the static client and had no result in the exact-URL CDX query. Ordinary browser access later displayed the original image. The unchanged 2,095-byte PNG has SHA256 `fbc3eaa59ae102931fab6542ff45bc207d2a85c6d5e9c17481894ba7f7a5cccc`; two independent visual reviews read the same labels. This access result replaces an uninspected lead, without inventing a replay URL or bypassing a barrier. The original image retains unknown reuse rights.

<a id="16424"></a>
## [16424] Explicit visual status and remaining interface gaps

At the version-screen checkpoint, the [modern image catalog](Claims/modern_images.json) had 38 entries. Each record has a reader-facing `visual_status` and a separate visual-inspection date when the pixels were actually seen. Thirty-six references then had inspected pixels. The unavailable original Omega gallery URL and Jham's cartridge-fit attachment were still explicitly uninspected at that checkpoint; a reachable source page is not silently promoted into an inspected photograph. Earlier inspection dates are retained, while new December 30 inspections use `2026-12-30`.

Manufacturer photos, original document pages and independent photographs remain distinguished by attribution and reuse status. For example, the BLUE help screenshot supplies a visible software label, while the separately inspected `EZODE-B` board photograph supplies physical identification. Neither substitutes for the missing original DE Rev B paired-board image. Closed-shell photographs also do not establish obscured cell or chip markings.

Specific gaps remain open:

- No newly verified original-manufacturer Omega menu screenshot was found in the recovered text-only HTML manuals; the new version-screen reference is an attributed independent photograph.
- The verified Air and original DE manual help screens show early versions. No new manufacturer screen labeled current Air FW5/K1.06 or original DE FW7/K1.06 was established in this pass.
- The newly readable BLUE `Rev.BLUE` image is community-posted. A manufacturer-published current BLUE FW3/K1.02 help screen remains unverified.
- The inspected manuals describe save-backup confirmation in prose, but this pass did not establish an original, model/version-labeled photograph of that confirmation prompt. The NOR save-transfer popup must not be captioned as the backup prompt.
- An identifiable original DE Rev B/LX16 paired-board photograph with legible complete MCP markings, and a legible BLUE opposite-side cell/FRAM view, remain unresolved hardware-image gaps.

No full video was treated as watched from its metadata, no device firmware was executed or flashed, and no private protection data was examined. These bounded findings improve the reference trail while leaving the larger audit ongoing.

<a id="16425"></a>
## [16425] BLUE opposite-side image-search follow-up

On December 30, 2026, a distinct image-search pass sought an actual blue `EZODE-B` battery/FRAM-side photograph. Thirteen English, Chinese and Japanese queries combined the board identifier or full product name with battery, FRAM, PCB, teardown, rear side, `电池`, `拆解`, `背面`, `基板`, `分解` and `裏面`. An identifier query also excluded the retailer, GBASP and GBAtemp domains to seek independent sources. These were image-discovery queries, not guessed direct-image URL grids.

The one new plausible bare-board result led to the [retailer's BLUE download page](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Definitive-Edition-B-Downloads.html). Its actual HTML supplied the observed [board image](https://www.ezflashomega.com/product_images/q/466/ez-flash-omega-definitive-edition-b-board__53159_zoom.jpg). The unchanged pixels were retrieved normally and visually inspected: this is a crop of the FPGA-side contact edge, with a clear `EZODE-B` identifier. It does not show the battery or FRAM side. The dark, partial IC marking was not assigned a complete suffix. This retailer is not the manufacturer, and no image reuse permission was established.

Other returned results were the already known original DE comparison and repair images, older Omega battery views, closed-shell retail packages, legacy flashcarts or unrelated game cartridges. Their search-generated summaries were not adopted as component evidence. The known SmellMop rear-board photograph, old LX9 reviews, Jham fit attachment and unreadable video posters were not re-fetched for this pass. A newly surfaced battery-thread page was unavailable through the web reader, so it supplied no new inspected BLUE image.

No strong new opposite-side candidate was established within these queries. This is a bounded search result, not a claim that no such photograph exists. The missing BLUE cell/FRAM view remains open, and the active image/claim catalogs were not inflated with a duplicate contact-edge crop. The ignored inspection receipt retains the exact queries, observed source/image URLs and the inspected JPEG's SHA256 `9533c97882ee88785327c55cc225abd8e44e86146015f46eed1c5e615b00a715`. No image was rehosted, and no video, audio, operational or protection-data analysis was undertaken.

<a id="16426"></a>
## [16426] BLUE Mode B RAM reports and loader settings

The [BLUE RAM thread](https://gbatemp.net/threads/ez-flash-omega-de-b-blue-mode-b-ram-option-pak-does-not-work.684302/) is by **sydstarwave**, beginning September 9, 2026. The initial report says RUMBLE works, while RAM acts like LINK and memtestARM does not detect the expansion. HippoPilot's September replies report the same RAM behavior despite a normal kernel reinstall; twinleaf adds a December 23 report. These reports do not supply an exact installed kernel/firmware pair.

The normal browser supplied the complete eight-post discussion where the web reader exposed an older six-post version and the static client returned HTTP 403. HippoPilot's [post 8](https://gbatemp.net/threads/ez-flash-omega-de-b-blue-mode-b-ram-option-pak-does-not-work.684302/post-10975752) has exact DOM time `2026-12-29T05:15:53+0000`, distinct from a relative date label. It says no solution is known and recommends experimental DS Style for navigation/customization, without demonstrating a RAM fix. No manufacturer reply appears in the eight inspected posts. The suggestion that FPGA firmware causes the failure remains unverified; it is not assigned to FW3 from guesswork. No new board or version-screen image appears in these posts.

The [manufacturer BLUE product capture](http://web.archive.org/web/20260527164453id_/https://www.ezflash.cn/product/ez-flash-omega-definitive-edition-b/) explicitly advertises DS Browser and RAM expansion. Its linked [original DE FAQ, page 12](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf#page=12), describes saving the Mode B selection and intended Browser/compatible-homebrew operation. Those are intended features and family instructions; they do not independently reproduce this BLUE test or prove an original-DE updater is suitable.

The official November 10 source at commit `109f1a050d9c35008379ce61ae40d05dc528c614` was examined separately. Freshly fetched `source/setwindow2.c`, `source/reset.s` and `source/gba_rts_patch.s` matched their Git blob hashes in the official tree. Only ordinary settings/reset behavior was reviewed. In [setwindow2.c](https://github.com/ezflash-team/ezbluekernel/blob/109f1a050d9c35008379ce61ae40d05dc528c614/source/setwindow2.c), lines 129-139 show distinct RUMBLE/RAM/LINK choices; lines 349-361 encode 0/1/2 and the explicit save action; lines 397-416 persist that selection. `CheckSwitch` accepts those three values and defaults an invalid value to LINK. This establishes a functioning source-level selection/persistence path, not physical expansion behavior or a proven fault cause.

The BLUE model, structured comparison and firmware history now qualify the advertised RAM feature with these unresolved reports. They retain normal save backups, power-off mode changes and exact-version reporting. Reset guidance also avoids assuming an in-game RESET has returned the physical card to Mode A or completed SD backup. No firmware was executed, flashed, rebuilt or downgraded. The official repository's public issue/commit metadata was also retrieved for a distinct support follow-up; it did not expose a published RAM fix in this check.

<a id="16427"></a>
## [16427] Full receipts for previously inspected update archives

The readable package index required complete receipts for original Omega 1.10 and original DE 1.06, not only the live Air/BLUE distributions. Their existing cached original manufacturer archives were read again locally, with ZIP and member byte counts, timestamps and digests recomputed. No payload was downloaded again for formatting. The already inspected historical Air 1.04/FW3 archive was included for the same reason. [modern_packages.json](Claims/modern_packages.json) now records all five actually retrieved ZIPs, with original links and exact archive replays separated.

| Previously retrieved archive | Actual replay | ZIP bytes | ZIP SHA256 |
| --- | --- | --- | --- |
| Original Omega `omegakernel20240905.zip` | [June 2, 2026 capture](http://web.archive.org/web/20260602225245id_/https://www.ezflash.cn/zip/omegakernel20240905.zip) | 724,511 | `1e9c6e834aacbff6ef21f7892fec40efcfdf54dbdc538aae17f2877a501dcf85` |
| Original DE `omegade-k1.06-fw7.zip` | [June 2, 2026 capture](http://web.archive.org/web/20260602225243id_/https://www.ezflash.cn/zip/omegade-k1.06-fw7.zip) | 1,514,749 | `cf3668f8e4244d51531bfc6d03df4a5a46c6e09d281aa82e000f32c7465aa881` |
| Historical Air `air20250922.zip` | [June 2, 2026 capture](http://web.archive.org/web/20260602225259id_/https://www.ezflash.cn/zip/air20250922.zip) | 550,817 | `14a68e63f000c66dd6ecae3555faa5f0e2b44647f0477444b5aaaa45798bc5cb` |

The original Omega archive includes English and Chinese HTML manuals; original DE includes English and Chinese PDF manuals; historical Air includes both changelogs. Member timestamps are preserved without invented timezones. The original DE record explicitly separates its actual 1.06 bytes from the earlier inspected retailer checksum text that matches official 1.05. These are different artifacts; checksum text is not substituted for the downloaded archive's digest. First inspection on December 29 remains recorded separately from December 30 local rehashing. No archive member was executed or flashed.

<a id="16428"></a>
## [16428] BLUE RTS support chronology without cross-post duplication

The [manufacturer repository's issue 2](https://github.com/ezflash-team/ezbluekernel/issues/2) was retrieved through the actual public API, including its complete body and author metadata. **Robert1991** created it on December 1, 2026 at 22:32:07 UTC. It was open with zero comments at inspection. The reported configuration is a GBA, BLUE cartridge, FW3, K1.02 and K1.01, a 64 GB MBR/exFAT card with 32 KiB clusters, and addon launching. The user reports RTS-loading freezes/audio corruption and says replacing the kernel left firmware 3 installed. That last observation does not demonstrate a firmware downgrade.

Robert1991 later published the [separately profiled community patch](../Community/BLUE_RTS_Fix.md). His issue, project and Reddit posts therefore form one author's evidence trail, not multiple independent testers. The report's presence on an official repository also does not turn it into manufacturer confirmation. The patch retains its narrower successful SD/addon tests and unresolved NOR/sleep limits.

A distinct [June 29, 2026 report](https://gbatemp.net/threads/ez-flash-omega-de-edition-b-ezode-b-load-state-white-screen.682800/) by **mr-buta** was read in full through the web reader. It describes a newly purchased `EZODE-B` and Mega Man Zero addon RTS loading to a white screen or immediate freeze. Exact installed firmware/kernel, console, SD settings and game revision are not supplied. The page has zero replies in the inspected version. Suspected corrupted state data remains the author's guess, not a demonstrated cause. The earlier symptom cannot be assigned to FW3 by borrowing the later report's version pair.

The model and history now retain these dates and attribution limits alongside the already identified SmellMop- SD/NOR comparison. Different reported outcomes do not prove one shared fault or establish a universal success/failure path. No game files, state files or video/audio were fetched, and no software or hardware test was run.

<a id="16429"></a>
## [16429] Actual new support lead and current DE link check

The newly observed [x86tora thread](https://gbatemp.net/threads/ez-flash-ode-b-ezode-b.685926/) was read in full on December 30. Its sole post is dated October 28, 2026 and reports multi-game graphical glitches/crashes despite different SD cards, a claimed current update, NOR attempts and disabling the fast patch engine. It supplies no exact FW/K pair, confirmed cause, board photograph or cell/component evidence. No reply or repair is present in the inspected page. The public username is not evidence of a connection to another project's maintainer. This closes an unread support lead without resolving the BLUE opposite-side or original DE Rev B paired-board gaps.

The original DE retailer's first DOWNLOAD link was separately inspected through the ordinary browser and correctly targets the manufacturer `omegade-k1.06-fw7.zip`. The previously identified 1.05-matching checksum is stale text; it is not evidence that the current target serves that older binary. The model, history, package receipt, structured firmware note and claim limitation now state this explicitly. Actual 1.06 package bytes remain the separately verified archive recorded in [16405](#16405) and [16427](#16427).

The [current manufacturer/public-folder listing audit](Claims/official_download_listings.json) distinguishes visible filenames and listing dates from downloaded-byte verification and first publication. Its original DE 1.06 target agrees with the checked retailer link. Listing metadata was not silently substituted for the cached payload hashes or an exact first-release day.

<a id="16430"></a>
## [16430] Torii attachment access history and inspected safe-mode photo

The [Torii discussion](https://gbatemp.net/threads/torii-a-custom-kernel-for-the-ez-flash-omega-de.686735/) supplied one concrete attachment lead: todorko985's [post 12](https://gbatemp.net/threads/torii-a-custom-kernel-for-the-ez-flash-omega-de.686735/post-10970579), dated December 20, 2026, lists `0.jpg` after an author-reported original Rev.A recovery/safe-mode account. At first, the web reader exposed the filename and post context without a usable image URL or inspected pixels, so the attachment was left unclassified.

Normal static access returned HTTP 403. An initial ordinary-browser post-permalink attempt reached automatic verification without exposing the attachment; no challenge was solved. An early separate canonical-page browser retry was aborted before dispatch and is not counted as a second access result. Exact public CDX queries then returned no capture for the post permalink and one November 23 capture for the canonical thread, predating this December 20 post. No image filename, direct URL or replay timestamp was invented, and the earlier thread capture was not treated as containing the later attachment.

Later on December 30, the actual canonical thread loaded normally in the browser and exposed [attachment 0.jpg](https://gbatemp.net/attachments/0-jpg.610991/), even though the post permalink had remained at verification. The original image was downloaded unchanged through its displayed image locator and independently visually inspected. It is 3,676 by 2,039 pixels and 1,053,165 bytes, with SHA256 `e045b38f88535317684ec37461ee8201c223337e2327c34259a747e048587119`. The earlier access failures and CDX results remain part of the record rather than being retroactively counted as image-access successes.

The photograph shows a dark GBA displaying `EZ-FLASH SAFE MODE`: `Boot` is selected, followed by `Test Card` and `Update Loader`. No PCB, visible Rev.A/Rev.B identifier, kernel/firmware version, battery, chip marking or diagnostic FPGA word is displayed. The Rev.A attribution comes from the surrounding author's prose only. The menu photo does not establish a repair procedure or tested hardware health. The [image catalog](Claims/modern_images.json) now includes this inspected, source-linked reference credited to todorko985; unknown reuse rights mean no rehosting. The original DE Rev B paired-board and BLUE opposite-side gaps remain open.

<a id="16431"></a>
## [16431] New written power table and missing measurement conditions

The bounded power follow-up read the existing 2025 author descriptions first, then found a distinct earlier primary dataset through Makho's [original public post](https://www.reddit.com/r/Gameboy/comments/kv9y87/after_playing_with_the_new_ezflash_omega/) and linked [written video description](https://www.youtube.com/watch?v=HrGTzSrdCyA). Actual player metadata dates that description `2021-01-11T10:29:54-08:00`; no video or audio was downloaded or watched. The author directly links the [public measurement sheet](https://docs.google.com/spreadsheets/d/1baIDOZlUjERhOsmc5Uexz-6v63oGIfMhQQ3zYBDSzL8/edit?usp=sharing).

Both the ordinary document HTML and the actual observed [sheet page](https://docs.google.com/spreadsheets/u/0/d/1baIDOZlUjERhOsmc5Uexz-6v63oGIfMhQQ3zYBDSzL8/htmlview/sheet?headers=true&gid=0) were retrieved. The tab is **Sheet1, gid 0**. Rows 1-4 give the method notes; row 6 labels columns C/D `Min`/`Max`, E `Average` and F estimated battery life. The current sheet supplies no publication/last-edit timestamp or individual row dates. In particular, later rows labeled Release Firmware are not assigned the video's publication date by assumption.

| Sheet row | Author's label | Min current | Max current |
| --- | --- | --- | --- |
| 8 | OEM | 195 mA | 222 mA |
| 12 | EZ OMEGA | 265 mA | 309 mA |
| 17 | EZ ODE (Release Firmware) | 235 mA | 280 mA |
| 18 | EZ ODE (Release Firmware - LED Disabled) | 233 mA | 272 mA |
| 19 | EZ ODE (RF - MODE B) | 249 mA | 291 mA |

The sheet states **whole-system measurements at 3 V** and calls 5-8 mA within the author's error margin. The written description specifies fixed maximum volume, a soft-latching power-switch substitution and soldered power leads. These controls are useful context, but the written material does not identify the exact physical console/display, SD card, individual kernel/firmware, game scene, meter, sample rate/window or dates for the later rows. The sheet presents all rows as whole-system at 3 V; it does not independently establish that every later row reused an identical complete setup. `GBA`/`GBC` section labels are not a physical console-model identification.

The quoted Average cells equal the midpoint of the listed min/max values. This review therefore retains the min/max columns and does not present those cells as a verified time-integrated mean. Battery percentages are expressly calculated with a linear-efficiency assumption; they are not measured battery rundown. The Time column was not treated as runtime. Small LED-row differences must not become a precise LED-current claim given the stated margin and missing sampling details.

The original Omega and DE model pages now include the separately scoped historical table. The existing **3.7 V AGS-001/9380** August/September 2025 measurements remain separate. Their written descriptions identify the console, display type, consistent brightness, modes and original-cartridge baseline, but do not independently establish every per-cart game scene, exact software/card configuration or meter/sample window. These published totals are not isolated cartridge ratings or this guide's own tests. No controlled BLUE measurement was established.

A separate [May 25, 2026 Reddit post](https://www.reddit.com/r/Gameboy/comments/1tnma6i/) by **jrharbort** was read through the ordinary browser, including relevant loaded comments. It tests a Replay Modding single-game RTC cartridge with Heart and Soul against retail Emerald, using a FunnyPlaying M2 display at brightness 9 and a RetroBOY V3 adapter. Its 3-5% or 0.8 W figures must not be transferred to an EZ-FLASH model: no identified EZ specimen is tested. Comments add unspecified current anecdotes, speculation and video references without a complete EZ model/version/game/method combination. Images were not inspected because no relevant identified EZ cartridge was established. The earlier BLUE written review also expressly lacks measurement tools; manufacturer power-saving language remains qualitative.

The ignored `power-followup/inspection.json` receipt records exact URLs, tab/row locators, cached HTML hashes, the written description and the bounded Reddit exclusion. No hardware test, cartridge-current subtraction, calculated chip draw or runtime ranking was added.

<a id="16432"></a>
## [16432] Direct Chinese manufacturer BLUE CR1025 guidance

The manufacturer's [Chinese page](https://cn.ezflash.cn/) was read through the ordinary browser on December 30. Under the visible **EZ-FLASH OMEGA Definitive Edition B** heading, its feature cell explicitly names a replaceable **CR1025**. The surrounding BLUE-only update warning and 512 Mbit/960 Mbit additions establish which product that feature table describes. A separate normal static request returned HTTP 403; that failure does not erase the successfully inspected visible primary text.

This is stronger than the earlier English product page's generic replaceable-cell statement and its link to the original DE-family FAQ. The BLUE model, structured battery field and claim 20900-050 now record direct manufacturer part guidance. Claim 20900-015 retains its earlier English FAQ/gallery scope and points to the later evidence, rather than continuing to imply CR1025 is only a family-document inference.

The new text is still not a legible photograph of the fitted BLUE cell, a matched opposite-side FRAM view or an every-batch BOM. Those physical-image gaps remain open. FRAM retention and RTC-cell power remain separate functions, and the original FAQ's updater filename is not made BLUE-compatible by the battery guidance. No cartridge was opened or tested.
<a id="16433"></a>
## [16433] Independent workflow review and dated original-DE production status

A fresh review on **December 30, 2026** found three places where an update summary omitted a save or migration step already supported elsewhere in the guide. The Air history's update sequence and warning list now explicitly include the **FW5 / Kernel 1.06** first-use NOR FORMAT or complete ROM deletion and rewrite requirement. The actual `air20260929.zip` English `changelog.txt` was reread statically: it states this separately for FW5/K1.06 and the earlier FW4/K1.05. Saves and original program copies must be backed up before that destructive migration; this is not a generic rule for every Air update.

Original DE and BLUE installation step 1 now completes the pending FRAM-to-SD backup before copying card files externally. This makes the backup current; it does not claim updating inherently erases FRAM. The original OMEGA history instead specifies its native direct-to-SD save wait, power-off and card-copy sequence, plus the stock kernel 1.10 embedded-emulator L+R/wait/power-off rather than EXIT instruction from the inspected bundled manual. The structured firmware installation fields now preserve those model-specific differences.

The Chinese manufacturer's [BLUE feature warning](https://cn.ezflash.cn/), read in the ordinary browser on December 30, calls the original EZODE **already discontinued** (`已经停产的EZODE`) while separating its update files from BLUE. Both histories and claim 20700-043 preserve this as a dated production-status statement. No exact final production day, remaining retailer stock or software-support end is inferred; original-DE 1.06 remains on the current official download page. No updater or cartridge software was executed, and no hardware test was performed.

<a id="16434"></a>
## [16434] Community release metadata, save paths and stale source documentation

The Simple, DS Style and DSSMM profiles were reread and their original repository text and release metadata checked through the GitHub connector on **December 30, 2026**. The ignored `community-followup/inspection-2026-12-30.json` receipt preserves the inspected text, exact source heads, relevant guide excerpts and release/asset metadata. No kernel, artwork, music, demo or video payload was fetched, built or executed. Only the three profiles and this log entry were changed; claim proposals were retained in the receipt for separate ledger integration.

[SimpleLight's current head](https://github.com/Sterophonick/SimpleLight/commit/986044529549f6e6f776d10f547f729dba4704f6), dated March 19, removes `source/pocketnes.h`, while its README retains older emulator descriptions and extension listings. [SimpleDE's same-day head](https://github.com/Sterophonick/omega-de-kernel/commit/b3cb2b49b313b4e9bae482057e5366c5bb3a515e) changes its source credit to v1.6. Both release collections still returned no GitHub release entry. The profiles distinguish those source observations from the composition or version of a compiled GBAtemp package. The inspected open issue list adds historical reports, not a current payload or hardware qualification.

Both [original-Omega](https://github.com/FrankieT19/omega-ds-style-kernel/releases/tag/v8.2) and [original-DE](https://github.com/FrankieT19/omega-de-ds-style-kernel/releases/tag/v8.2) DS Style 8.2 release pages were published November 13. Their currently listed standard ZIP assets were created December 22. The edited notes attribute that update to licensing clarification and state that kernel behaviour did not change; this review did not independently compare the ZIP bytes. The [original guide source](https://github.com/FrankieT19/omega-de-ds-style-kernel/blob/f28111b64d1e27e3f68ca0aa07ae027bea5ccbf7/docs/index.html) explicitly places saves in `SYSTEM/SAVER`, optional backups in `SYSTEM/BACKUP`, and requires preserving newer saves before restoring the stock layout. These concrete paths now appear in the profile without extending rollback to internal firmware.

DSSMM's current head remains `76a0c1366d457ab1fab4ec3e59062850fc386974`; the four current kernel asset names, sizes, GitHub-published digests and December 23 creation times match the earlier receipt. Its [OMEGA-family setup](https://github.com/voluptuary/dssmm/blob/76a0c1366d457ab1fab4ec3e59062850fc386974/docs/setup/omega-family.md) still names 8.4.3, its [DE lane README](https://github.com/voluptuary/dssmm/blob/76a0c1366d457ab1fab4ec3e59062850fc386974/ezfomegade/README.md) names 8.4.0/MiGoomba, and its [Air setup](https://github.com/voluptuary/dssmm/blob/76a0c1366d457ab1fab4ec3e59062850fc386974/docs/setup/ezflash-air.md) says no release is published and plugins are unsupported. Those statements conflict with the current top README and exact [8.5.0 Air release notes](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0-air). The profile now identifies these stale documents, gives current release notes priority for release/component claims, and retains the Air/BLUE/original-Omega physical-test limits. Neither current source nor edited notes independently establish compiled-payload equivalence.

<a id="16435"></a>
## [16435] Newly inspected March 2022 Rev.A board pair

An actual link in the previously inspected Air review led to Beyond Consoles' [March 15, 2022 original-DE review](https://www.beyondconsoles.tk/2022/03/ez-flash-omega-definitive-edition.html). Section 3 supplies two full-resolution bare-board photographs through explicit image anchors. Both originals were retrieved unchanged and visually inspected on **December 30, 2026**. The publisher's `datePublished` is `2022-03-15T20:09:00+01:00`; this is not an independently verified image-capture date. The article's author field did not expose an individual name, so attribution remains **Beyond Consoles**.

| Catalog record | Original pixels and bytes | SHA256 |
| --- | --- | --- |
| `beyondconsoles_de_2022_fram_side` | 2488 × 1672; 839,846 bytes | `bed3985a83f3310a6409446d9ab670489e6f25153e1531815b59c2ce65844ea4` |
| `beyondconsoles_de_2022_fpga_side` | 2632 × 1760; 806,810 bytes | `ba29df2ebdf5fd78f6e052197c35ebf53ff628185fba5811346812bbb059f20b` |

The battery/FRAM side visibly reads **FM28V100-TG**, alongside a holder, wired motor, microSD socket and mode switch. The opposite side clearly reads **OMEGA DE** and **XC6SLX9**. The reviewer also explicitly calls this the first revision. These are useful paired **Rev.A** references; the faint, rotated Spansion text was not assigned a complete MCP suffix, and no exact fitted-cell part was inferred from the photograph. The [image catalog](Claims/modern_images.json) now has **41 entries**, with exact observed image URLs, original hashes/dimensions, visible markings, paired-record links and inspection/reuse limits. No explicit image reuse license was located, so these remain source links rather than hosted copies.

The finite follow-up also checked the actual manufacturer revision-image `srcset`: it exposes the already inspected 1024-pixel original and smaller derivatives, without a larger observed filename. The public WordPress media record derived from its actual image ID returned HTTP 403; an exact ordinary HTTP CDX request returned no capture. The recently read DS Style guide exposed only embedded logo references, and the repair discussion still ended at page 7. Prior failed page 2/3 requests were not repeated. These results are retained in the ignored `physical-reference-followup` receipts.

The original DE **Rev.B/LX16** paired-board/MCP photograph and **BLUE opposite-side FRAM/fitted-cell** view remain unresolved. The already inspected Air/Rev.A comparison cannot supply either identity. No production-wide component claim, repair procedure or hardware test was added, and no shared visual or plain-text output was regenerated.

<a id="16436"></a>
## [16436] Summary fields checked against detailed model categories

On **December 30, 2026**, the existing 34-topic chart/category mapping and structured summaries for all **19 actual products** were read, with priority comparisons against console/native/emulated scope, save timing and paths/formats, storage, memory and software prerequisites. This was a summary-consistency pass, not a new 646-cell primary-source audit. Power comparisons, the concurrent Vi 106A correction and original-I chronology work were left to their existing reviews.

Five summary fields were corrected using evidence already documented in the detailed categories:

- Original OMEGA `save_behavior` now limits direct SD writing and its delay to **native GBA**. The separate stock **kernel 1.10 embedded-emulator** procedure remains **L+R, wait, then power off rather than EXIT**. Other emulator/custom-kernel workflows are not generalized from this instruction. [Model save procedure](../../Models/GBA/2018_EZ-Flash_Omega.md#20626), [inspected manufacturer package, `user manual.html`, IMPORTANT NOTE](http://web.archive.org/web/20260602225245id_/https://www.ezflash.cn/zip/omegakernel20240905.zip).
- Air `firmware` now records the **FW5/K1.06** requirement to FORMAT NOR or completely delete its ROMs before the first rewrite. Pending SRAM-to-SD backup and external save/program copies come **before updating or erasing**; this is not an instruction to erase NOR after every release. [Model installation](../../Models/GBA/2025_EZ-Flash_Air.md#20821), [actual current package, `changelog.txt`](https://www.ezflash.cn/zip/air20260929.zip).
- Air `tools` now separates TheMechanix's documented FW5 prerequisite from **DSSMM Air's experimental status**. Physical installation, boot, saves, plugins and NOR remain unverified for that port. [Author's exact Air release](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0-air), [community qualification](../Community/DSSMM.md#1529).
- BLUE `limitations` now specifies incompatible **original-DE/other-model kernel and updater files**. The previous unspecific “old binaries” wording must not be read as excluding ordinary native GBA software. [Supported systems](../../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20908), [exact updater exclusions](../../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20921).
- 3in1 `save_format` now calls **`SRAM.BIN` a whole-SRAM backup including manager metadata/bank data**, rather than a manager image. The matching sentence in [ExpLoader 16648](../Community/GBA_ExpLoader.md#16648) was clarified too. It is neither one game's export nor the manager executable. [Model formats](../../Models/GBA_NDS/2007_EZ-Flash_3in1.md#21227), [Rudolph's original README, PSRAM X/Y commands](https://github.com/ApacheThunder/GBA-Exploader/blob/99a3df27bf3349a139aa7a1ca7a6cad88bc1b6bf/GBA_ExpLoader/Readme_EN_UTF-16.txt).

The ignored `chart-summary-review-2026-12-30.json` records the review scope, exact prior values, detailed passages and source locators; `chart-summary-applied-2026-12-30.json` records the five field changes. No new component, hardware-test or release fact was added, so no new claim-ledger record was needed. Generated comparisons, indexes, the plain-text edition and shared reports were not changed in this checkpoint.

<a id="16437"></a>
## [16437] Residual topic workflows and helper target qualification

A finite **December 30, 2026** review read the complete FAQ, NES/SMS/GB emulation tutorial, Homebrew page and Junior developer-resource page against the already reviewed model/source evidence. Three scoped topic corrections followed:

- [FAQ 1305](../../FAQ.md#1305) now limits original OMEGA's direct SD writing to native GBA saving and keeps the stock kernel 1.10 embedded-emulator **L+R, wait, power off rather than EXIT** sequence separate. It also names Air's pending save backup. The exact manufacturer `user manual.html` IMPORTANT NOTE in the [inspected 1.10 package](http://web.archive.org/web/20260602225245id_/https://www.ezflash.cn/zip/omegakernel20240905.zip) was reread. The [emulation tutorial 0823](../../Tutorials/Emulating%20NES%20and%20SEGA%20Master%20System.md#0823) already preserved that sequence, including the manual's 2-3-second wording, and needed no correction.
- [Homebrew 0812](../../Docs/Homebrew.md#0812) now branches from removable-card copying to the [fixed-storage I/II/III writer/client workflow](../../Docs/Setup.md#0406), and preserves the [historical EZ4Client generated-save requirement](../../Docs/Setup.md#0404). Current 2.x GBA/Omega clean-file use is not given a new legacy-client preprocessing requirement.
- The same Homebrew section now qualifies LIJI32's **GB Video Player** as a **Game Boy Color** project requiring enough MBC5-capable cartridge storage. The [original README's Hardware support](https://github.com/LIJI32/GBVideoPlayer/blob/master/README.md#hardware-support) reports a test on one original GBC and predicts GBA operation. That is not an independently confirmed GBA result or a native GBA-format player. Only repository text was read; no linked demo, media or release asset was fetched or run.

The [actually cited Parallel index](https://nds.flashcarts.net/card/ezflash-parallel) explicitly retains the Aging Card NTR brick warning regardless of kernel, so the existing Homebrew warning was preserved. This review did not adopt the index's broader unmeasured hardware-cause speculation. The [Junior resource page](../../Docs/EZ_Flash_Jr_Resources/README.md) and current [Junior community profile](../Community/Junior.md) retain the distinction between source-based kernel changes and separate firmware writes, historical SGB Enabler targets and unqualified later firmware. The resource page makes no claim that privately supplied FW7 is a public release. No further concrete contradiction was established in those finite topic checks.

No shared claim ledger, generated comparison/index/text output or shared report was changed. The newly checked helper scope is attributed to its original author, not a physical Junior or GBA test by this guide.

<a id="16438"></a>
## [16438] Historical BLUE and intermediate Air archive identities

Checked **2026-12-30**. Read the existing package ledger, model/history text and previous source-audit records before a bounded original-link pass. The actual June 2 manufacturer HTML exposes `https://www.ezflash.cn/zip/omegade-B-F1K1.zip`; the actual retailer BLUE page exposes the corresponding F2 manufacturer URL. Both original HTTPS requests returned HTTP 403 and both exact CDX queries returned no captures. A bounded manufacturer-download query for June 20–October 5 returned no captures. A separate bounded manufacturer ZIP-directory CDX query for June 1–December 30 returned 16 actual records, including only the already inspected historical Air package among these targets. No new first-party URL or timestamp was guessed from a filename. These are concrete access limits, not evidence that an older package never existed.

The already read Air retailer page contains an actual [intermediate DOWNLOAD href](https://www.ezflashomega.com/downloads/air20260630.zip). Ordinary HTTPS retrieval succeeded. The parent separately followed the original manufacturer's linked [BLUE folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=164349403&fk=304dde) and [Air folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d), then used each visible Browser download / Save manually control. Actual returned local paths supplied all three cloud packages. They were copied unchanged into ignored evidence and independently inspected; user Downloads originals were preserved. The parent retained the actual visible row/download receipt, separate from this agent's complete archive/member hashes. No signed URL was reconstructed, challenge bypassed, TLS validation disabled or executable run.

| Actual acquisition | ZIP bytes | SHA256 |
| --- | --- | --- |
| Manufacturer-linked `ezode-B-F1K1.zip` | 595173 | `85e648e9bcbe615ba8e23bbf8c70a7a452f3a79b97d132a32e7ed4e336361049` |
| Manufacturer-linked `omegade-B-F2K101.zip` | 594120 | `76d05c65d5e1e671136efe8eb0280029bc88907456ca190e490d5db3820f6ce8` |
| Manufacturer-linked `air20260630.zip` | 552908 | `7b742e39396b8e4c31c0a90c4595a3e46afb1d949e38de1944b410354989bd5f` |
| Retailer `air20260630.zip` | 552908 | Same complete archive, independently byte-compared with the manufacturer-linked acquisition |

Both older BLUE ZIPs contain only a 2124252-byte `ezbluekernel.bin`, with no bundled README/changelog. F1's member SHA1 **`beafff0c9b3bbf3ba30276bc5f4a73108d3dd75e`** matches the actual historical English manufacturer listing, although that page links a differently spelled `omegade-B-F1K1.zip`. The English ZIP was not retrieved, so complete archive equality is not asserted. F1's kernel contains exact printable `K:1.00` at zero-based offset 668364; its ZIP member is stamped June 1, 2026 at 14:38:14. F2's member SHA1 is **`b88429c98aa28f7f0d857632c68785286aa82f76`**, with exact `K:1.01` at offset 667776 and member timestamp June 25 at 10:49:38. These are static labels and ZIP metadata without timezone, not executed installed-version tests or proof of exact first publication. Firmware 1/2 associations come from the named packages and original release listing. Wokann's previously inspected **FW1/K1.01** screenshot remains a separate community observation with unresolved exact package provenance. It is not assigned to the retrieved K1.00 member or silently treated as a typo. No accepted-source minimum, downgrade ladder or interrupted-write repair follows from one-member archives.

The two Air acquisitions are **complete-byte-identical**, representing one archive identity rather than two builds. Their three members are the 2123424-byte kernel and original English/Chinese changelogs. The kernel SHA1 **`d8c0b28890958fabc7ef52af281ef919cd5599e6`** differs from the older 1.04/FW3 SHA1 `dd3c9e089d8142193d08b71555ba3cec68cbc03f` printed beside the retailer's intermediate link. The earlier ambiguity is therefore resolved as stale checksum text for this actual linked payload. Literal `K:1.05` occurs at offset 656636; the kernel member timestamp is June 30, 2026 at 10:42:58, without a timezone or exact first-publication implication. No equivalence to the current 1.06/FW5 updater or matching reproduced source build was claimed.

Both intermediate Air changelogs explicitly identify **FW4/K1.05**, describe arbitrary NOR entry deletion/rewrite and compatibility changes, and require **FORMAT or complete NOR ROM deletion before the first rewrite after that upgrade**. Their root-file/R/A instructions provide no explicit source-version minimum. This historical migration requirement is separate from the current FW5/K1.06 note and is not an instruction to erase NOR after every release. Existing save-backup/program-preservation precautions remain necessary before destructive NOR work. No firmware stage, recovery mechanism or hardware result was executed or inferred.

The [package ledger](Claims/modern_packages.json) now has **nine acquisition observations**: five earlier records plus four new observations, representing **three new complete archive identities** because the Air hosts duplicate bytes. Claims **20900-051/052** and **20800-044/045** record the narrow findings; **20800-022** retains its earlier observation date and adds the dated resolution of its previously uninspected intermediate payload. The other 170 previous claim objects were preserved unchanged, including the independent review's source-date and evidence-class corrections. The BLUE dataset and associated history now use source-content commit date rather than claiming an exact first upload. Only the two BLUE/Air main model pages, their associated kernel histories, modern model/firmware data, modern claim/package ledgers and this log were changed. No other family, shared/generated output, community profile, game/media pack, source build or physical cartridge was touched. The ignored source/inspection receipt records exact access methods, copies, member dates, full hashes and the finite archive negatives.


<a id="16439"></a>
## [16439] Independent tool-directory source review

Checked **2026-12-30**. Reviewed all **32 table entries and eight historical/recovery entries** in [Software, tools and utilities](../../Docs/Recommended_Tools.md#1100), using original project documentation, current organization download pages, author posts and preserved original manuals. These checks establish documented platform, purpose and compatibility scope. They do not constitute installation, executable testing, cartridge operation or physical qualification of an available platform build.

The clearest file-handling correction concerns **gbafix**. Its [actual source](https://github.com/devkitPro/gba-tools/blob/master/src/gbafix.c#L171) opens the input read/write and [unconditionally writes its repaired header](https://github.com/devkitPro/gba-tools/blob/master/src/gbafix.c#L275), including when no optional switches are supplied. The tool directory now describes an in-place patcher, rather than an inspection tool. A search of active Docs/Tutorials found one other use in [thumbnail creation](../../Tutorials/Creating_Thumbnails.md#1023); that passage already requires a copy and describes header modification/recalculation, so it needed no semantic change. [F3's original README](https://github.com/AltraMayor/f3/blob/master/README.rst) distinguishes filesystem write/read tests from destructive unmounted-device probing. [Jer-IRL's original README](https://github.com/jer-irl/update_ezflash_cheats) says patch mode modifies the input library in place and warns that its example usage is old. The directory now preserves those practical distinctions.

Platform and distribution corrections were narrow:

- The [SD Association's Linux page](https://www.sdcard.org/downloads/sd-memory-card-formatter-for-linux/) lists a separate 1.0.3 release with x86_64/ARM64 packages and specified hosts; it is not the Windows/Mac 5.0.4 build. Current [FlashGBX](https://github.com/Lesserkuma/FlashGBX#downloads) and [Playback](https://www.epilogue.co/software/playback) package requirements are listed separately from source-install possibilities. Playback's [1.10.0 RTC notes](https://www.epilogue.co/changelog/playback/1.10.0) describe host-clock substitution during playback, not proof of a physical RTC-register restoration round trip.
- [goombasav's author](https://github.com/libertyernie/goombasav) distinguishes Windows GUI/CLI releases from Unix-like CLI source builds and an unsupported old GTK GUI. The previous platform cell listed implementation languages. [QuickHash's author](https://www.quickhash-gui.org/?lang=en) says distribution moved to the original GitHub project in October 2026. The archived [Floating IPS GitHub repository](https://github.com/Sir-Walrus/Flips) explicitly points to the [current original Disroot project](https://git.disroot.org/Sir_Walrus/Flips), whose actual documentation was also read.
- [lukesau's current source documentation](https://github.com/lukesau/ezgb#the-mod) supplies a ready community kernel based on 1.06 and an optional FW6 modification. Its browser IPS patcher belongs to the older 1.04e/1.05e, FW4/5 mod 7.2 line. Neither is silently substituted for current stock 1.07. [nitro2k01's historical beta](https://blog.gg8.se/wordpress/2021/08/19/nitro2k01s-sgb-enabler-for-ez-flash-jr/) is explicitly based on 1.04e and recommends FW4; it is not universal qualification for later branches.

The historical client checks read the original I manual, original EZClient driver guide, original III usage MHT and original IV manual. The [August 29, 2008 manufacturer listing](http://web.archive.org/web/20080829064611id_/http://www.ezflash.cn:80/software.htm) explicitly groups EZClient under I/II, EZ3Manager under III and EZ4Client under IV. That is a dated listing, not a release-day assertion. The cached text's extra carriage returns were accounted for; restoring CRLF reproduces the actual CDX digest. The [original Rudolph post](http://web.archive.org/web/20081222103923id_/http://kotei.blog.so-net.ne.jp:80/2008-12-21) calls 0.58b Plus support unconfirmed and limits NOR use to the first 32 MB. The linked GBAtemp page is now correctly labeled a contemporary news announcement. The modern II Writer's original README still limits its physical test record to the stated AMD-pair 256-Mbit PowerStar on Windows; Linux/macOS packages do not become writer tests.

Finite evidence limits remain explicit. GBATA's credited historical community repost was read, without treating its upload date as its author's release date. Axel-MaV's actual July 2018 Thumbmaker posts describe a WIP; their prose did not establish supported host/runtime requirements, and the attachment was not run. Save File Converter's relevant original README and frontend build scripts were read, while its JavaScript-only current UI was not exercised. The manufacturer's original Omega recovery PDF was recovered through an actual CDX-listed replay and its first page visually inspected for product scope only. An initial comparison used the decoded PDF against the January 2020 CDX entity digest. The later raw-response check in [16442](#16442) resolves this representation difference: the preserved gzip entity matches that exact row, and decoding reproduces the inspected PDF. No unverified revision is assigned from the earlier mismatch. It does not turn an Omega recovery document into a family-wide procedure. No shared claim ledger or generated output was changed in this tool-directory pass.
<a id="16440"></a>
## [16440] Older original OMEGA and original DE publisher archives

Checked **2026-12-30** after reading the existing model/history/package records. Actual current retailer history hrefs identify OMEGA `omegakernel20210711.zip`/`omegakernel20210824.zip` and original DE `omegade%20k1.04-fw6.zip`/`omegade-k1.05-fw7.zip`. The already returned bounded manufacturer ZIP CDX inventory supplies real timestamp/original pairs for all four. Normal HTTP replay retrieved each complete ZIP; no URL or timestamp was guessed from a version number or date. The older filename with a space is preserved as an encoded URL, with a readable decoded filename in the ledger. No current or other-family package record was replaced.

| Actual manufacturer archive | ZIP bytes | SHA256 |
| --- | --- | --- |
| [OMEGA 20210711](http://web.archive.org/web/20231007194311id_/https://www.ezflash.cn/zip/omegakernel20210711.zip) | 574005 | `70a83d45c4c9a2fded0a735a4d7cb14fae084bbd8fe1d5a7260ed3159118dd07` |
| [OMEGA 20210824](http://web.archive.org/web/20210831130436id_/https://www.ezflash.cn/zip/omegakernel20210824.zip) | 573956 | `d02ee4c23a9381af3bc55760f187c181bbdbd9932c466b90f88d6a1f00a78775` |
| [Original DE 1.04](http://web.archive.org/web/20240805151009id_/https://www.ezflash.cn/zip/omegade%20k1.04-fw6.zip) | 1511341 | `7990838848c2c3ed1d866013b1d1e3bb6f10067cf6ef3289775f74657a4e2ab6` |
| [Original DE 1.05](http://web.archive.org/web/20240907060117id_/https://www.ezflash.cn/zip/omegade-k1.05-fw7.zip) | 1514746 | `39c6f274ffed3921520476518821bdf2295dd51721f4d248d6ab762fab33edd7` |

The two older original OMEGA kernels are each 1399380 bytes. The first SHA1 is **`40caf88d67c34ade3c94d4549c6f81b0fa766535`**, with literal `K:1.08` at offset 1360927; the second is **`b3e2362ccd0d77a93f338e505fc113099a93124c`**, with `K:1.09` at the same offset. A fresh bounded exact download-page CDX query returned actual June/July 2021 captures. The [July 15, 2021 original page](http://web.archive.org/web/20210715202452id_/http://www.ezflash.cn/download/) explicitly links the first ZIP as **K1.08/FW8** and publishes its matching member SHA1. The later [September 4, 2024 page](http://web.archive.org/web/20240904165004id_/https://www.ezflash.cn/download/) still lists the second as **K1.09/FW9** with matching SHA1. The separate cumulative-history **K1.08/FW9** combination must not be collapsed into the directly identified K1.08/FW8 payload. This pass did not recover a separate archive for that intermediate same-kernel/different-firmware row.

Both OMEGA archives contain the same original **884-byte English and 840-byte Chinese readmes**. They document the model-specific root `ezkernel.bin`/`R` update and a further firmware stage when installed firmware is lower, followed by reboot, but give no explicit source minimum or universally safe downgrade/interrupted-write recovery. The readmes identify documentation intent, not inspected updater enforcement. The 1.09 archive additionally contains **`1.09 offset.txt`**, a 1523-byte version-specific UI colour/resource-offset reference; its complete identity is retained without applying offsets or treating them as current 1.10 values. No separate release changelog is bundled in either ZIP, so change-history attribution remains with the publisher listings. The first kernel ZIP timestamp is **June 18, 2021**, despite the July 11 filename; the second is August 24. These date bases and captures do not independently establish exact first publication.

Both older original DE kernels are 2562524 bytes. The **1.04** member has SHA1 **`849b3fa8bc4c2d16029b9cd3627727d176982aec`**, literal `K:1.04` at offset 668368 and member timestamp April 22, 2024. The actual [May 2 manufacturer page](http://web.archive.org/web/20240502132810id_/https://www.ezflash.cn/download/) links the space-containing ZIP, matches that checksum and explicitly assigns **FW5 to Rev.A/FW6 to Rev.B**. The **1.05** member has SHA1 **`7243068080de03140f07dbd01ff7520f7713531b`**, literal `K:1.05` at offset 668608 and member timestamp September 2, 2024. Fresh exact CDX results supplied September 4/10 manufacturer pages. Their **1.05** description matches the checksum and explicitly assigns **FW5/Rev.A and FW7/Rev.B**, with K105 on both. Those original-DE revisions remain separate from BLUE. This also bounds availability by a recovered page without inventing an exact first-publication time.

The September 4, 2024 **1.05/FW7** page already lists S98 **`020`-suffix support for Rev.B**. Its repetition beneath the later 1.06 heading is carried-forward firmware history, not proof that 1.06 first introduced it. The DE history table now places that original 1.05-era note with 1.05/FW7 and keeps 1.06's distinct NOR-driver optimization. The recovered complete 1.05 kernel was independently byte-compared with the previously retrieved official repository binary at `3d3083548f4177941b22e9e22b051f75243aad38`: full equality. This corroborates the stale checksum beside the current retailer 1.06 link without changing that link's separately verified actual target.

Each older DE ZIP contains only its kernel and the original **2021 English/Chinese PDF manuals**. Full comparison confirms both PDF members are byte-identical to those in the current 1.06 archive. The previously inspected English manual's pages 10–11 describe the normal kernel-first/prompted-firmware sequence; the old PDFs are not fresh 1.04/1.05 revision-specific migration documents. No separate version-specific readme/changelog is supplied and complete accepted-source, downgrade or interruption-recovery bounds remain unestablished. Withdrawn DE firmware 2 remains a distinct historical warning, without an inferred transition ladder.

The [modern package ledger](Claims/modern_packages.json) now has **13 acquisition observations**, adding four genuinely recovered publisher ZIPs; the global expected observation count is 79, separate from unique byte identities. Claims **20600-036/037** and **20700-044/045** were added, bringing this family ledger to **179**. All prior 175 claim objects remain unchanged, including the earlier independent source-audit corrections. Only the original OMEGA/DE main models and associated histories, modern model/firmware data, modern claim/package ledgers and this log were edited. The current Air/BLUE records and the parent's settled section 16439 were preserved. Ignored receipts retain original hrefs, actual CDX rows, complete manifests, technical text, exact label offsets, manual equality and repository-binary comparisons. No executable, updater, driver, source build, cartridge, game/media pack or artwork was run or installed; no firmware write, physical measurement, disassembly or control-flow/protection implementation analysis occurred.


<a id="16441"></a>
## [16441] Thumbmaker original artifact target metadata

Checked **2026-12-30**. A finite follow-up narrowed the host-target uncertainty left in [16439](#16439). Axel-MaV's actual July 8, 2018 [author post](https://gbatemp.net/threads/creating-your-own-thumbnails-for-the-ez-flash-omega-firmware.510210/), post #4, supplies the visible [original `EZΩ Thumbmaker_WIP.zip` attachment](https://gbatemp.net/attachments/ezo-thumbmaker_wip-zip.134931/). Normal browser acquisition succeeded after static HTML access had returned 403; the earlier failed access remains in the receipt. The downloaded original was preserved unchanged and inspected only as an archive and executable metadata.

The ZIP is **17,951 bytes**, SHA256 `512397d01e18cfc488780ff083b2a342063281d4453bbf959d13f24c3fbc3b30`. It contains `example.bmp` and the **20,992-byte** `EZΩ Thumbmaker.exe`, SHA256 `afc32d26d95de3fa9820cfd46649c1683e981b945106c61dc063118754ffa4c9`, with no README/runtime guide. The bitmap was not extracted or visually inspected. Static PE/CLI metadata identifies Windows GUI subsystem 2, `System.Windows.Forms` and `System.Drawing`, and the declared target string **`.NETFramework,Version=v4.5.2`**. The separate CLR metadata label **`v4.0.30319`** does not mean that the application targets .NET Framework 4.0. File/product version resources read `1.0.0.0`, with generic `projCSharp` descriptions; those internal values are not proof of a publicly announced 1.0 release.

This establishes the original utility's intended Windows WinForms/.NET target. A minimum Windows version, tested current OS/runtime configuration, non-Windows operation, conversion output and cartridge compatibility remain unverified. No assembly was loaded, method disassembled, program installed or executed, and no image resource or thumbnail output was inspected. [Tools 1103](../../Docs/Recommended_Tools.md#1103) and [thumbnail tutorial 1022](../../Tutorials/Creating_Thumbnails.md#1022) now use the narrower target wording. Claim **COM-THUMBMAKER-001** adds this original developer artifact evidence to the [community ledger](Claims/community_and_visuals.json); the other 57 existing claim objects were preserved unchanged. No generated output was refreshed in this pass.

<a id="16442"></a>
## [16442] Current-source access and archive representations

Checked **2026-12-30**. Re-reading the original OMEGA history found an old introductory access statement that no longer reflected the successful manufacturer-browser listing read. Its current metadata now cites that actual listing alongside the retailer and distinguishes failed automatic binary requests from ordinary browser source access. Historical archive inspection and successful cartridge operation remain separate. The Air history's review date now reflects its documented December 30 package follow-up.

A separate reviewer rechecked the four original OMEGA/DE archives added in [16440](#16440), their literal kernel labels, matching manufacturer passages, included-document equality and the complete DE1.05 repository-binary comparison. In checking archive provenance, two download-page CDX digests initially differed from decoded HTML. Retaining the original HTTP response representation resolved the difference: the May 2 and September 4 source entities were gzip-encoded, their preserved compressed bytes match the requested CDX digests, and decoding reproduces the retained HTML. This is a representation distinction rather than unexplained altered source text.

The same bounded check resolves the original OMEGA recovery-PDF note in [16439](#16439): the compressed entity matches the requested January 2020 capture's CDX digest; its decoded bytes match the PDF actually inspected. No new recovery revision, cross-product applicability or safe downgrade path follows. The original raw/decoded fingerprints, response headers and exact capture dates remain in the review receipt; no executable, updater or cartridge was run.

<a id="16443"></a>
## [16443] Repeated original DE K1.03 labels and distinct updater files

Checked **2026-12-30**. This bounded follow-up selected one concrete gap rather than collecting every early archive: original DE history repeats **K1.03** for FW4/FW5 and says the kernel was unchanged while asking existing 1.03 users to apply it again. The actual manufacturer-host ZIP inventory already supplied observed URLs and real capture pairs. Two original ZIPs were retrieved through those normal HTTP replays; no filename, capture timestamp, mirror or firmware path was guessed. Exact maker download-page CDX results supplied the corresponding original release/checksum paragraphs.

| Actual original archive | ZIP bytes and SHA256 | `ezkernelnew.bin` identity |
| --- | --- | --- |
| [omegade1.03.zip](http://web.archive.org/web/20210831130442id_/https://www.ezflash.cn/zip/omegade1.03.zip) | 1411453; `9efe6c3d27eefd228ec2932b18caed1a989c376bf8a8273519f5d52094537c60` | 2000592 bytes; SHA1 `c7fa2414ffef71b97596b36bdf7c15253e8526ef`; literal `K:1.03` at offset 667039 |
| [omegade1.03-fw5.zip](http://web.archive.org/web/20220223045229id_/https://www.ezflash.cn/zip/omegade1.03-fw5.zip) | 1513949; `93af7164bc1c0fa0d08083ac38226523ea5eb111bb7d31fd1e555533b9b458b5` | 2562524 bytes; SHA1 `d6fc838cdb373ce9ae69ecab6cf9c56029be01e9`; literal `K:1.03` at offset 667112 |

The actual [August 31, 2021 maker page](http://web.archive.org/web/20210831130418id_/https://www.ezflash.cn/download/) links the first archive as **K1.03/FW4**, publishing the matching member SHA1. A December 6 capture still shows that pair. The actual [January 23, 2022 maker page](http://web.archive.org/web/20220123014034id_/https://www.ezflash.cn/download/) links the second as **K1.03/FW5**, matches its member SHA1 and explicitly qualifies **both original Rev.A and Rev.B**. It attributes the firmware change to the S71 EEPROM issue and tells users already on K1.03 to apply the kernel again. The earlier FW4 page supplies no equivalent Rev.B qualification; timing and absence are not transformed into either a compatibility guarantee or an unsupported claim.

The maker's “kernel has no change” phrase is retained as release/version wording, not a claim of complete updater-byte equality. Both retrieved files contain literal K1.03, but their complete sizes and bytes differ. Displayed kernel-version text alone cannot identify the full package or installed firmware generation. This comparison inspected no changed region, runtime code equivalence, firmware implementation, cause of size growth or updater enforcement. The kernel member timestamps are August 13, 2021 and January 20, 2022, without a timezone or independently established exact first-publication implication.

Each archive has exactly its kernel and the original 2021 English/Chinese PDF manuals. Complete byte comparisons confirm both PDF members are identical to those in current 1.06. There is no separate version-specific readme/changelog or explicit new source-version minimum; release notes and hardware scope come from the matching manufacturer pages. The generic manual's normal kernel-first/prompted-firmware procedure does not establish every accepted source, a safe downgrade ladder, interrupted-write recovery or hardware efficacy. Historical firmware 2 withdrawal remains separate.

The owned DE history introduction now distinguishes actual December 30 ordinary-browser access to the manufacturer listing from earlier automatic binary-request HTTP 403 failures. Current 1.06 identification rests on the retrieved 939be... payload and matching maker SHA1/repository binary, alongside its literal version and changelog; stale K105 prose and the 1.05-matching retailer checksum remain distinct. Update instructions now complete pending Mode A save backup through the working kernel before externally copying SD files, and direct version inspection to the HELP/question-mark page. These are existing verified workflow details, not new updater compatibility or execution evidence.

Claims **20700-046/047** and two actual archive observations were added. The [modern claim ledger](Claims/modern.json) now has **181** records and [modern package ledger](Claims/modern_packages.json) **15 acquisition observations**; all previous **179 claim objects** and **13 package objects** were preserved unchanged. Only the original-DE main/history pages, modern model/firmware data, modern claim/package ledgers and this section were edited. The freshly released section 16442 and all other earlier log content were preserved, with only the introductory current-count line updated. No generated/shared reports or other model family changed. Ignored receipts retain actual source pages, CDX rows, full manifests/hashes, exact labels and manual comparisons. No executable, updater, driver, source build, game/media pack or physical cartridge was run; no firmware write, changed-region, disassembly or control-flow/protection implementation inspection occurred. The exact already-observed FW6 third-K1.03 lead remains private research after this checkpoint rather than an acquired canonical package here.


<a id="16444"></a>
## [16444] Third original-DE K1.03 updater identity and independent checks

Checked **2026-12-30**. The exact already-returned [manufacturer-host FW6 capture](http://web.archive.org/web/20220327212519id_/https://www.ezflash.cn/zip/omegade%20k1.03-fw6.zip) supplied the third complete original-DE K1.03 updater. The **1,510,157-byte** ZIP has SHA256 `9624607970677eff383b9b742497d1b95f9412efbe105aef00ab1fea9ca36dc5`; its raw HTTP entity reproduces the returned CDX digest. Two independent retrievals of this same exact capture are one artifact identity and one public acquisition record, not two new packages.

Its **2,562,524-byte** `ezkernelnew.bin` has SHA1 **`7c60430b473dc615cb2ed1142496b8063d3ff71a`**, matching the [actual manufacturer revision/checksum text](http://web.archive.org/web/20240304081419id_/https://www.ezflash.cn/download/). Literal `K:1.03` is at offset **667112**. The complete member differs from both earlier FW4/FW5-labelled files despite that shared kernel label. The manufacturer explicitly assigns **FW5 to original Rev.A and FW6 to Rev.B**, and says Rev.A users already on 1.03/FW5 need not download this version. This is scoped publisher guidance, not a universal update/downgrade ladder or BLUE compatibility statement.

The member timestamp is **February 19, 2022, 13:49:32**, without timezone; it is not exact first-publication proof. The only other members are the same original 2021 English/Chinese PDF manuals as current 1.06, independently compared in full. There is no separate release-specific readme/changelog, explicit complete accepted-source matrix or verified interruption-recovery route. No updater, program, source build or hardware was run, no changed region or protection implementation inspected, and no cause of file-size differences inferred.

An independent read-only review also checked claims **20600-036/037** and **20700-044/045** against actual complete ZIPs, maker pages, technical readmes and original repository file metadata. All four claims passed their stated documentary/static-byte scope. The recovered OMEGA 1.08 bytes remain tied to **FW8**, separate from the unresolved 1.08/FW9 identity. The original 1.05 page already records the S98 `020` firmware note. Fresh original GitHub tree metadata reproduces the retained DE1.05 binary's Git blob identity, and its full bytes equal the recovered ZIP member. The earlier FW4/FW5 generation findings were separately corroborated before inspecting FW6. Original gzip HTTP entities and decoded readable pages were recorded separately wherever compression affected digest comparison.

Claim **20700-048** and one [package observation](Claims/modern_packages.json) were added. The [modern claim ledger](Claims/modern.json) now has **182** records and the package ledger **16 acquisition observations**; all prior **181 claim objects** and **15 package objects** were preserved unchanged. Only the original-DE main/history pages, modern model/firmware data, modern claim/package ledgers and this section were changed. Earlier sections 16442/16443 and all other models were preserved, with only the introductory current-count line updated. No generated/shared report was refreshed. Private receipts retain the independent four-claim review, FW4/FW5 review and raw-entity/manual/identity checks.
<a id="16445"></a>
## [16445] Bounded original OMEGA 1.08/FW9 archive search

Checked **2026-12-30**. The [July 15, 2021 manufacturer listing](http://web.archive.org/web/20210715202452id_/http://www.ezflash.cn/download/) positively identifies the recovered `omegakernel20210711.zip` as **K1.08/FW8** with its matching SHA1. The exact target's returned CDX inventory exposes only that captured entity. Its bytes are not assigned to the separate documentary **K1.08/FW9** row.

The [original August 19 announcement](https://gbatemp.net/threads/ez-flash-omega-and-omega-definition-edition-minor-update.592962/), EZ-Flash2 post 1, links only the maker download directory. Post 3 mentions an ancillary `1.08 offset.txt` filename. In the [following discussion](https://gbatemp.net/threads/ez-flash-omega-and-omega-definition-edition-minor-update.592962/page-2), NicotineHunger post 21 reports **FW9/K1.08** on August 23; EZ-Flash2 post 22 confirms the reported save issue on August 24 and says a new kernel is coming. These accessed passages expose no original FW9 ZIP URL or checksum. The written version report is not an inspected screenshot or recovered payload. Web-reader access succeeded while separate ordinary static requests returned HTTP 403.

Completed exact and bounded maker/Chinese-host inventories around August 12–31 expose the August 31 K1.09 target, leaving the announcement interval uncaptured. The observed Chinese root links the persistent CTFile directory; its exact historical root/folder queries and the retailer's July–September page query supplied no missing target. A broad all-subdomain request stalled and was stopped, so it supplies no negative capture finding. **Unknown:** whether the FW9 build reused a filename or had another original target. Settling that requires an original August 19–23 download-page/receipt href and provenance-linked ZIP/checksum. No filename or payload was reconstructed, and no firmware implementation or hardware was examined. No claim, package record, dataset or artifact count changed.


<a id="16446"></a>
## [16446] Cross-history update and access consistency review

Checked **2026-12-30**. All eight active per-model `Kernel_Updates` pages were read in full and compared with current model installation/save sections, family firmware records and actual package observations. Six narrow corrections were applied across five histories. No dataset, claim, package observation, generated output or shared report was changed in this pass.

Air [50802](../../Models/GBA/Kernel_Updates/2025_EZ-Flash_Air.md#50802) and BLUE [50902](../../Models/GBA/Kernel_Updates/2026_EZ-Flash_Omega_Definitive_Edition_B.md#50902) now direct version confirmation to the **HELP/question-mark page**. The actual pinned [Air helper](https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/helpwindow.c#L19) and [BLUE helper](https://github.com/ezflash-team/ezbluekernel/blob/109f1a050d9c35008379ce61ae40d05dc528c614/source/helpwindow.c#L19) draw the current FW/K values from `Show_help_window`; the primary Air FAQ page 5 pixels were also independently viewed. That historical image's FW1/K1.00 label remains historical. The original OMEGA history's documented **System Setting** instruction was left unchanged.

The access statements in Reform [51301](../../Models/GBA/Kernel_Updates/2017_EZ-Flash_Reform.md#51301), IV [51202](../../Models/GBA/Kernel_Updates/2005_EZ-Flash_IV.md#51202) and I/II [51002](../../Models/GBA/Kernel_Updates/2001_EZ-Flash_Advance.md#51002) retain the earlier blocked automated checks, while separately identifying the **December 30 ordinary-browser Legacy-tab read**. The [listing audit](Claims/official_download_listings.json) records that read. A successful listing read does not establish every binary download, and an earlier automatic failure does not erase separately accessed original archives. Earlier source observations and their dates remain in the research/access records.

IV [51203](../../Models/GBA/Kernel_Updates/2005_EZ-Flash_IV.md#51203) now tests an expendable program **prepared for the selected release**, rather than prescribing clean-file handling across historical versions. Supported 2.x clean GBA files and the historical EZ4Client-prepared game/matching-generated-save branch remain distinct. The actual [original 2007 manual](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip), sections 2.1, 2.2 item 6 and 3.3, establishes that generated-save requirement; its separate homebrew/emulator direct-copy exception was not turned into a generic client-patching rule.

The review retained the already correct original-OMEGA native versus embedded-emulator saving distinction, DE/BLUE pending FRAM and Air pending SRAM backups, separate FW4/FW5 Air NOR migrations, original-DE versus BLUE identity, fixed-storage writer/export workflows and unknown universal downgrade/recovery bounds. Source capture, package label, timestamp and exact first publication remain separate observations. No historical utility, updater, driver, source build, firmware write or physical hardware test was performed.

<a id="16447"></a>
## [16447] Original Rev.B hardware-video frame follow-up

Checked **2026-12-30** in the ordinary browser. The already cited [Makho revision comparison](https://www.youtube.com/watch?v=WULtAzBXN7A) contains opened-board footage beyond the power-description text previously used. Auto-generated captions/chapters served only as locators. Paused frames at 13:10 and 13:20 were actually inspected with the offered 2160p60 source decoded at 3840×2160. The printed **`EZODE`** code is readable; complete FPGA/MCP identifiers are not reliably transcribed from the displayed view. No paired opposite-side component register was established.

The original DE model now links that timestamp beside the separately photographed Rev.A pair. The full Rev.B memory-marking gap remains open; no photograph, image count or package observation was added. A second reviewer had no browser surfaces in their own session and inspected no pixels, so this is root-observed only. No video/frame file was downloaded, enhanced or reconstructed.

Auto quality, default view and the original unmuted state were restored while paused before closing the research tab. System volume was unchanged. The author's speculative comparison is not adopted as a production-wide specification.


<a id="16448"></a>
## [16448] Cross-topic setup, storage and save instruction review

Checked **2026-12-30**. [Setup](../../Docs/Setup.md), [directory structure](../../Docs/Directory_Structure.md), [saves](../../Docs/Save.md), [FAQ](../../FAQ.md) and [troubleshooting](../../Troubleshooting/README.md) were read in full against the current family instructions and relevant original source passages. Three narrow shared-page corrections were applied; models, datasets, claims, package/image records, generated outputs and shared reports were not changed.

Setup [0402](../../Docs/Setup.md#0402) and troubleshooting [1221](../../Troubleshooting/README.md#1221) now apply the updater precondition to **any updater launched from the affected installed November 27 FW6 with clusters of 32 KiB or larger**, including an attempt to install public FW7. The original developer's [ROM-loading discussion](https://github.com/lukesau/ezgb/blob/9a64907d4bb87f920e54e891362352f251dde84e/stage0/docs/fw6.md#the-rom-load) explains that updater files pass through the same loading path. The current Junior [installation reference](../../Models/GB/2019_EZ-Flash_Junior.md#21021) already distinguishes that starting condition from the newly public 1.07/FW7 package and the earlier private FW7 build. This correction does not establish a defect in the public FW7 package, private/public byte equivalence, a complete accepted-source-version matrix or a universal repair. No updater was executed.

The original-DE row in save timing [0702](../../Docs/Save.md#0702) now explicitly describes **Mode A**. It retains pending Mode A backup before copying/replacing saves or switching modes, and links the separate [Mode B LINK first-NOR-entry LOAD/SAVE procedure](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20728). The primary [manufacturer FAQ](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf), pages 1, 9 and 13, documents the transition warning, explicit save commands and risk of associating the wrong FRAM data with a selected SD save. The already correct detailed restore branch was retained.

The review retained original OMEGA's during-play native saving and delay separately from its stock 1.10 embedded-emulator procedure; historical IV client-prepared games and matching generated saves separately from supported clean 2.x; dated FW6 cluster limits; pending-save metadata qualifications; Air's version-specific NOR migrations; and I/II/III fixed-storage export workflows. The private receipt retains exact file/source hashes and selected original passages. No software, driver, source build, cartridge update or hardware test was performed.

<a id="16449"></a>
## [16449] Bounded original-reviewer website photo avenue

Checked **2026-12-30**. The original description of [Makho's Rev B addendum](https://www.youtube.com/watch?v=WULtAzBXN7A) links his [first-party website](https://makhowastaken.github.io/). Its actual homepage and [blog index](https://makhowastaken.github.io/blag/) were read for an author-linked board still or gallery. The blog lists Cyberdeck Musings and DIY Steam Machine HTPC; neither supplies an identified EZODE photograph in the examined index. The [complete current website tree](https://api.github.com/repos/makhowastaken/makhowastaken.github.io/git/trees/3458453f34bc6bb54d5bb1437e1e621d256bbb0a?recursive=1) contains **eight entries**, is explicitly not truncated and exposes no image-file paths. The original homepage/blog Markdown bodies were independently retrieved and match their observed Git blob identities.

The actual author-linked [X profile](https://twitter.com/makhowastaken/) was inaccessible through the web reader; no posts or image pixels were inspected there. This bounded website/blog/repository check establishes no new Rev B memory marking or opposite-side pair and does not exclude deleted, unlinked or social-only material. The earlier [video-frame observation](#16447) retains its separate limits. No image, claim or package count changed, and no model, dataset, generated output or report was edited. No video/frame was downloaded, image enhanced, URL guessed or picture rehosted; the private receipt retains the source chain and content hashes.

<a id="16450"></a>
## [16450] Original Air 1.01 payload and bounded 1.02 access follow-up

Checked **2026-12-30**. The retained manufacturer-linked [Air folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d) names `air20250729.zip` and `air20250802.zip`; its display dates are directory metadata. The actual returned CDX row for the former supplied the [July 30, 2025 original publisher replay](http://web.archive.org/web/20250730234527id_/https://www.ezflash.cn/zip/air20250729.zip). Normal HTTP retrieval returned a complete **559,044-byte** ZIP, SHA256 `9802f19d54c4c767850ffde32fd43c470b37d97b6ecef4ddf60be2ffee64f9cb`. Its complete SHA1 matches the indexed payload digest `BC7MPUEBCTPXAKXDYED64ENVTVC55CHN`, independently distinguishing actual bytes from a listed filename.

The archive contains exactly `changelog.txt`, `ezairkernel.bin` and `更新履历.txt`. Both original technical texts explicitly label **Kernel 1.01**. The English changelog specifies the ESV save-type, GBC emulator usability and 256 KB alignment corrections. The Chinese changelog describes emulator compatibility, incorrect ESV generation with addons and automatic padding of nonstandard ROMs; it does not name GBC or a padding size. The **2,123,424-byte** updater has SHA1 `a88b42c35534432f522368c69daf49318429d4d2` and literal `K:1.01` at zero-based offset **655406**. There is no manual/readme, update/migration instruction, explicit firmware pairing or source-version minimum. Its ordinary current/target firmware text contains numeric placeholders, not concrete accepted-version bounds. No enforcement, universal transition or downgrade safety was inspected or inferred.

The updater member timestamp is **2025-07-28 20:34:44**; English and Chinese changelog members are **July 29**. These times lack a timezone. The dated filename, member dates and July 30 capture remain separate from exact first public publication or sale.

For **1.02**, the independently retrieved [August 3 original manufacturer download page](http://web.archive.org/web/20250803202919id_/https://www.ezflash.cn/download/) explicitly labels the release, links `air20250802.zip` and prints updater SHA1 `04ee0f2085fe7ee45d093f5901492f446edad9e0`. Two completed exact archive-index checks, first with status 200 and then without a status filter, returned no rows. One ordinary HTTPS GET of that exact [publisher target](https://www.ezflash.cn/zip/air20250802.zip) returned **403**. Separately, the parent followed normal visible cloud-download controls twice; Save manually timed out, including a documented download-event wait on the second attempt, without a completed local file path. Those UI timeouts are not an origin/security rejection or acquired-payload evidence. No guessed capture/variant, mirror, browser-protection change or further acquisition method was used. The 1.02 checksum therefore remains manufacturer documentation without an inspected member comparison.

One scoped claim, **20800-046**, and one original archive observation were added. All prior **182** claim objects and **16** package observations were preserved; the modern ledgers now contain **183 claims and 17 package observations**. Air now has five package acquisition observations representing four complete archive identities, because the two intermediate 1.05 acquisitions are identical. Main/history and matching model/firmware data were aligned; section 16449 was preserved. No shared/generated report or image record was edited, updater executed, source built, firmware written or hardware tested. Private receipts retain exact source requests, actual capture pairs, response/member hashes, texts and bounded access failures.

<a id="16451"></a>
## [16451] Bounded official Air repository avenue for 1.02

Checked **2026-12-30** through the GitHub connector. The official repository's [visible commit list](https://api.github.com/repos/ezflash-team/ezairkernel/commits?per_page=100) returns two reachable commits. The latest points to the [initial commit](https://github.com/ezflash-team/ezairkernel/commit/3636dfeb28de53ac1d6752c153125fb5ba270102), whose parent list is empty and message explicitly says `init commit` and **Kernel 1.04**. Repository author/committer dates are not earlier package-release dates.

Both recursive trees were returned complete: [54 initial entries](https://api.github.com/repos/ezflash-team/ezairkernel/git/trees/a349b3a202b96a6b463b408005ade8ec3f6492f9?recursive=1) and [53 current entries](https://api.github.com/repos/ezflash-team/ezairkernel/git/trees/647186e109ddb1ef2d354fc32d7fad25a92ed634?recursive=1), each explicitly not truncated. The [known `ezairkernel.bin` path history](https://api.github.com/repos/ezflash-team/ezairkernel/commits?path=ezairkernel.bin&per_page=100) returns no records. Listed refs expose only `main`, with no [matching tag refs](https://api.github.com/repos/ezflash-team/ezairkernel/git/matching-refs/tags/) or [releases](https://api.github.com/repos/ezflash-team/ezairkernel/releases?per_page=100). These responses identify no retained **1.02 whole-kernel artifact** for selection.

No raw binary was retrieved, so comparison with the [original published 1.02 member SHA1](#16450), `04ee0f2085fe7ee45d093f5901492f446edad9e0`, was impossible. Git blob identifiers are not ordinary raw-file hashes. The listed resource `image.bin` and initial `source/deair_FW3.bin` are not presented as a complete 1.02 kernel or used to reconstruct one; firmware/FPGA data and a whole update member remain distinct. Even a future matching repository member would not establish the unretrieved ZIP's complete identity or contents.

This result is bounded to the currently reachable commit chain, complete trees and listed refs/releases. It does not exclude deleted or unreachable material, other original distributions or later evidence. No model, dataset, claim, package observation, count, image, generated output or shared report changed; section 16450 and every earlier log entry were preserved. No source implementation, firmware behavior or protection internals were inspected, and no updater, source build or physical hardware test was run. Private connector receipts retain the actual metadata responses and source URLs.

<a id="16452"></a>
## [16452] Bounded curator-index avenue for Air 1.02

Checked **2026-12-30**. The web reader returned the explicitly linked [Flashcart Archive EZ-Flash index](https://archive.flashcarts.net/EZ-Flash/) with a cached crawl label of “two weeks ago.” That representation lists `old/`, two legacy V/Vi kernel ZIP links and `README.txt`, with no explicit Air or 1.02 link. One separate ordinary HTTPS GET of the exact index returned **403**. The cached listing and direct access failure remain distinct; neither establishes the live directory's complete current contents or absence of Air elsewhere.

No parent/old folder, guessed path or unrelated archive was followed. No curator-provided package, raw kernel, media or game pack was acquired, so no raw SHA1 comparison, publisher-container identity or authenticity claim follows from this avenue. The [existing Air 1.02 history](../../Models/GBA/Kernel_Updates/2025_EZ-Flash_Air.md#50809) retains the separately read original manufacturer listing and checksum without claiming an inspected payload.

Only this log section was appended. Every earlier entry and all model/data/claim/package/image counts remain unchanged. No updater or historical application was executed, browser protections changed or hardware tested. Private receipts retain the exact authorized index, web-reader access basis and separate normal-request limit.


<a id="16453"></a>
## [16453] Modern initial-setup save order and Air software scope

Checked **2026-12-30**. Original DE [20720](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20720) and Air [20820](../../Models/GBA/2025_EZ-Flash_Air.md#20820) now distinguish a new unit without prior progress from an already-used cartridge. For Mode A, finish pending active-memory-to-SD backup, power off, then copy the card externally. A last-used Mode B LINK game instead points to its explicit first-NOR-entry export before continuing. The instructions no longer begin by changing modes and copying a possibly stale SD save. Air update step [20821](../../Models/GBA/2025_EZ-Flash_Air.md#20821) uses the same save-export-first order and preserves original program copies before update or NOR erasure.

The actual original [DE FAQ](http://web.archive.org/web/20260515235048id_/https://www.ezflash.cn/omegade-en.pdf), pages 1, 3 and 9, and [Air FAQ](http://web.archive.org/web/20250721150540id_/https://www.ezflash.cn/air.pdf), pages 1-3, distinguish active FRAM/SRAM from the `SAVER` file, describe backup on kernel re-entry/confirmation, and document the explicit Mode B save commands and wrong-game overwrite risk. This corrects backup freshness; it does not assert that an ordinary update erases retained save memory or supply a universal recovery procedure for a previously incorrect mode transition.

Air required software [20819](../../Models/GBA/2025_EZ-Flash_Air.md#20819) now separates [TheMechanix's documented FW5 prerequisite](https://gbatemp.net/threads/ez-flash-air-kernel-fix.687280/) from [DSSMM Air's experimental release](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0-air). The actual retained original DSSMM release text leaves installation, boot, saves, plugins, NOR timing and the update itself physically unverified; it supplies no installed-FW5 minimum in that release body. The [community profile](../Community/DSSMM.md#1530) retains its separate release/source and stale-setup-document qualifications. No older-firmware compatibility, safe installation or compiled/source equivalence follows from this wording correction.

Only those four model sections and this log entry changed. Existing data and claims already carried the correct distinctions, so no dataset, claim, package/image count, shared/generated page or public report was edited. The private review retains source passage locators and hashes. No new download, browser operation, updater execution, firmware write, source build or hardware test was performed.

<a id="16454"></a>
## [16454] Modern cross-topic reader handoff review

Checked **2026-12-30**. [Gameplay](../../Docs/Gameplay.md), [FAQ](../../FAQ.md), [directory structure](../../Docs/Directory_Structure.md), [batteries](../../Models/Batteries.md), [homebrew](../../Docs/Homebrew.md), [emulation](../../Tutorials/Emulating%20NES%20and%20SEGA%20Master%20System.md), [save editing](../../Tutorials/Editing_Save_Files.md) and [RTC diagnosis](../../Troubleshooting/Real_Time_Clock.md) were read in full for modern GBA reader actions against retained original manuals/source. The review found one narrow source-handoff issue in directory section [0603](../../Docs/Directory_Structure.md#0603); no other action-changing mismatch was established within those branches.

The original [SimpleDE README installation lines](https://github.com/Sterophonick/omega-de-kernel/blob/b3cb2b49b313b4e9bae482057e5366c5bb3a515e/README.md#L27-L30) retain the copied `ezkernel.bin` example. Its retained raw README bytes match the original tree's Git blob identity. The author's separately recovered [Compiling section](http://web.archive.org/web/20250414023729id_/https://atapi.space/site/projects/atlantis/howtoskinsimple#Compiling) distinguishes base Omega `ezkernel.bin` from original-DE `ezkernelnew.bin`. Directory 0603 now retains its correct folder facts and both original repository links, narrows them to layout references, and points to the existing [SimpleDE qualification](../Community/Simple.md#1522) and [source-checked build handoff](../../Tutorials/Creating_Themes.md#1015) before selecting an identified output/filename. The conflicting original text is preserved as source evidence, not treated as permission to rename an arbitrary binary for different hardware.

The review retained the already qualified native-versus-emulated save procedures, stock/custom paths, model-specific Mode B/NOR handling, battery roles, RTC metadata and homebrew targets. No new download, browser operation, build, updater execution or hardware test was performed. Only the storage handoff and this log entry changed; models, data, claims, packages, image counts, generated outputs and public reports were not edited. Private receipts retain exact source passages, paths/hashes and review limits.


<a id="16455"></a>
## [16455] Bounded Spanish contributor-photo avenue

Checked **2026-12-30**. The previously unexamined [ElOtroLado discussion, page 9](https://www.elotrolado.net/hilo_ezflash-omega-nueva-edicion-para-gba-juegos_2276898_s400) was read in full; an ordinary HTTPS request also retrieved its original HTML. [oscx7's May 25, 2022 reply](https://www.elotrolado.net/hilo_ezflash-omega-nueva-edicion-para-gba-juegos_2276898_s400#p1752693503) requests PCB photographs. [luis_del91's May 27 follow-up](https://www.elotrolado.net/hilo_ezflash-omega-nueva-edicion-para-gba-juegos_2276898_s400#p1752699708) reports a seller replacement, without a board photograph or revision identifier. [arlo's October 27 report](https://www.elotrolado.net/hilo_ezflash-omega-nueva-edicion-para-gba-juegos_2276898_s400#p1753210748) expressly describes his short-board cartridge as **not** the Definitive Edition; it cannot identify an original-DE Rev.B sample.

The inspected HTML exposes **46 image tags**, all avatars or emoticons, with no other image tag or direct image link. One embedded video was recorded but not opened, inspected or downloaded. No identified `EZODE`/LX16 board pair or complete memory marking was established. This negative is limited to that page, not other thread pages, deleted media or the forum as a whole. The existing Chinese component report retains its attributed strength; earlier [photo-search](#16420), [video-frame](#16447) and [reviewer-site](#16449) limits remain separate.

Only this log entry was appended. No model, dataset, claim, image, package/count, frontend, PDF, generated output or shared report changed. No relevant image was acquired or rehosted, and no updater or hardware test was performed. Private receipts retain the original HTML, exact post locators and bounded discovery record.

<a id="16456"></a>
## [16456] Japanese original-OMEGA board pair and revision limit

Checked **2026-12-30**. BZL’s [comparison review](https://blog.bzl-web.com/entry/2024/04/12/002944) exposes consecutive original-OMEGA board photographs. Root and an independent reviewer viewed both unchanged 1200-square JPEGs. The battery/socket face shows a tabbed cell with soldered connections; the other face reads `Omega` and faintly `XILINX`. Complete component/cell identifiers and electrical values remain unresolved.

The article explicitly says the author does not own a Definitive Edition. These views therefore do not resolve the original-DE Rev B component gap. Its visible April 12, 2024 local publication date corresponds to April 11 at 15:29:44 UTC in the HTML; neither establishes photo-capture or manufacture time.

Two [source-image entries](../Images/Source_Index.md#image-omega_bzl_2024_battery_side) bring the inventory to **207 records / 203 with inspected source pixels**. They remain original-source links with BZL credit and unknown redistribution rights. The twenty local photographs and photo PDF are unchanged. No quantitative power result, complete BOM, additional technical claim, program execution or physical test was adopted from this review.


<a id="16457"></a>
## [16457] Bounded shell-maker gallery avenue for original Rev.B

Checked **2026-12-30**. A new physical-reference avenue followed Boxy Pixel's [original DE metal-shell product page](https://www.boxypixel.com/products/game-boy-advance-ez-flash-metal-game-cartridge) and actual [assembly-guide index](https://www.boxypixel.com/pages/assembly-guides). All **eight exposed gallery images** were retrieved through exact observed links and visually inspected unchanged. Seven show opaque metal-shell exteriors or edges; the eighth is a source-authored rear-housing diagram labelled “Version B.” None exposes an identifiable EZODE/LX16 PCB, paired opposite face or complete memory marking. The diagram's label does not distinguish original Rev.B from the separate BLUE product and is not adopted as component or fit evidence.

The examined assembly index supplies no EZ-FLASH-specific guide link. Product prose and gallery links were accessed through the web reader; a separate direct HTML request returned HTTP 429 and was not retried. The assembly-index HTML and eight observed image URLs returned HTTP 200 through ordinary HTTPS, with certificate and hostname checks retained.

Boxy Pixel is the publisher; an individual photograph author, publication/capture dates and image-specific reuse permission remain unestablished. CDN query parameters are not photo dates. This result applies to the gallery and index, not deleted, unlinked or other contributor material. Private receipts retain exact URLs, original hashes, dimensions and per-image observations. No image record, model, dataset, technical claim, package observation, licensed local photo or PDF changed. No image enhancement, crop, rehosting, video download, program execution or hardware test was performed.


<a id="16458"></a>
## [16458] Air 1.02 community archive and original maker member match

Checked **2026-12-30**. The [original sam2895 post 20](https://gbatemp.net/threads/ez-flash-air-save-problem.675309/post-10840690), displayed April 3, 2026, exposes an actual [air20250802.zip attachment](https://gbatemp.net/attachments/air20250802-zip.566083/). Its visible browser download completed normally. A separate ordinary HTTPS source-page request returned 403; that failure is distinct from the successful rendered page and attachment download. The earlier [publisher/archive/cloud](#16450), [official repository](#16451) and [curator-index](#16452) observations remain dated findings, followed by this newly inspected community copy.

The intact ZIP is **559,272 bytes**, SHA256 `0f35b39878952638103b450a5ba0a3bccd48e879b36ae4c341a34ea9606c6ce1`. It contains exactly `changelog.txt`, `ezairkernel.bin` and `更新履历.txt`; all three members pass CRC. The **2,123,424-byte kernel** has SHA1 **`04ee0f2085fe7ee45d093f5901492f446edad9e0`**, matching the actual [August 3, 2025 manufacturer listing](http://web.archive.org/web/20250803202919id_/https://www.ezflash.cn/download/) for Kernel 1.02. Its SHA256 is `2cc7ef20b0dc7b33daa8c4a6e506a77508011dd26b0fc69a5752e09233d246bc`, and literal `K:1.02` appears at zero-based offset 655062. Root and an independent reviewer reproduced the fingerprints and read both complete bundled technical changelogs. The independent review also matched the retained manufacturer HTML to its archived payload identity.

Both texts explicitly identify Kernel 1.02 and its rare ADDON-triggered bug fix. They give the ordinary kernel procedure: put `ezairkernel.bin` at the card root, hold R at power-on, follow the A prompt and check the last-page kernel version. Neither separately identifies the low-level firmware, an accepted installed-source minimum, a revision transition ladder or qualified downgrade/recovery combinations. The inherited 1.01 notes are cumulative; their English/Chinese detail remains separately documented in the earlier record.

The match supports the **kernel member identity**, not complete original publisher-ZIP identity. This is a community-supplied archive; the original manufacturer container remains unretrieved. The source post timestamp, August 1 kernel-member timestamp and August 2 changelog-member timestamps do not establish immutable first-upload or first-release timing; ZIP times lack a timezone. No updater was executed, reconstructed or physically tested.

The current [model](../../Models/GBA/2025_EZ-Flash_Air.md#20818), [history](../../Models/GBA/Kernel_Updates/2025_EZ-Flash_Air.md#50809), summary data, firmware directory and research-status gap are updated with that distinction. The package ledger now has **18 modern observations**; the modern claim ledger has **185 records**, including `20800-047`. Counts describe recorded evidence, not unique releases or physical tests. Image inventories and the photo PDF are unchanged.


<a id="16459"></a>
## [16459] OMEGA 1.08/FW9 community-history and source-tag follow-up

Checked **2026-12-30**, after reading the [earlier acquisition/search record](#16445). FAST6191's [actual four-version resource history](https://gbatemp.net/download/ez-flash-omega-kernel.33721/history) ends at **K1.08/FW8**, displayed July 12, 2021. Its [update entry](https://gbatemp.net/download/ez-flash-omega-kernel.33721/updates) reproduces the already matched **40caf88d67c34ade3c94d4549c6f81b0fa766535** kernel checksum. No duplicate firmware was downloaded. A separate [SylverReZ resource](https://gbatemp.net/download/ez-flash-omega-kernel-and-firmware.37718/) identifies K1.09/FW9; its history request was inaccessible and supplies no negative version-list finding.

The current original [repository release collection](https://api.github.com/repos/ez-flash/omega-kernel/releases?per_page=100) is empty. Its current branch/tag metadata exposes master and three tags; the [annotated K1.08 tag](https://api.github.com/repos/ez-flash/omega-kernel/git/tags/b5ffbd0c0d5f0882857b72f4f5a3da1aaf4a54bc) points to c97b620a with tagger timestamp July 9, 2021. The [tag-pinned README](https://github.com/ez-flash/omega-kernel/blob/c97b620aad3743a577ad7e11ac21052f9fa9143f/README.md) and later source README contain generic build directions, not the missing updater's target or checksum. Source/tag dates are not package release dates, and current metadata cannot exclude deleted historical entries. No implementation, bitstream or build was inspected or executed.

In a newly read [Reddit discussion](https://www.reddit.com/r/flashcarts/comments/p99f0f/does_anyone_have_game_freezing_with_ezflash_omega/), wally92510 quotes both K1.08/FW9 and K1.08/FW8 notes, but links only the maker download directory. The main thread was readable; a separate comment permalink was inaccessible. This adds a scoped community quotation, not an original ZIP identity.

The K1.08/FW9 archive target, checksum and complete bytes remain **Unknown**. These bounded sources neither establish filename reuse nor identify a distinct updater. The recovered K1.08/FW8 package keeps its existing attribution. Only this log and a history handoff changed; no dataset, technical claim, package/image count, shared report, generated output or frontend was edited.


<a id="16460"></a>
## [16460] Contemporary revision-identification discussion and photo limit

Checked **2026-12-30** after the [earlier Rev.B photo searches](#16420). The previously unreviewed [Analogue Pocket / original-DE discussion](https://gbatemp.net/threads/analogue-pocket-fw-1-0b-ez-flash-omega-de-new-issue-after-first-boot.607082/) was read through all **14 post bodies**, displayed February 1 through April 16, 2022. In **post 1**, noj86 explicitly identifies his unit as **Rev.A**; **post 10**, displayed February 20, repeats that scope. **Post 11**, Borland on February 21, says the revision is unknown. **Post 12**, noj86 on February 23, links the already inspected manufacturer revision announcement. The manufacturer representative's **post 3**, displayed February 3, concerns Pocket access, without a component photograph or MCP identifier.

No identifiable EZODE/LX16 board pair or complete memory marking is exposed in the examined bodies, and no new image pixels were inspected. The retained manufacturer article already supplies its labelled revision-comparison image, not a new opposite-side pair. Bounded discovery did not identify a separate 2022 manufacturer announcement discussion or distinct Chinese notice URL; this is not a forum-wide absence claim.

Full-thread web-reader access succeeded. A separate ordinary HTTPS request returned **403** and was not retried or bypassed; no raw HTML acquisition is claimed from that request. Private receipts keep those access results separate. Only this log was appended, preserving earlier observations; no model, dataset, claim, package/image count, report, generated output, frontend or PDF changed. No software or hardware test was performed.


<a id="16461"></a>
## [16461] Original DE repository issue/photo avenue

Checked **2026-12-30**, after the earlier [photo-source limits](#16460). The original [omega-de-kernel issue collection](https://api.github.com/repos/ez-flash/omega-de-kernel/issues?state=all&per_page=100&page=1) returned **17 records: 13 issues and 4 pull requests**. All **17 advertised conversation comments** were retrieved through the connected GitHub tool. Original body/comment links were checked for photographs, albums and complete memory-part identifiers without fetching implementation files or diffs.

No identified original EZODE/LX16 board pair or complete MCP marking emerged. [Issue 17](https://github.com/ez-flash/omega-de-kernel/issues/17) links a code ZIP, which was not fetched. [Pull request 13](https://github.com/ez-flash/omega-de-kernel/pull/13) contains a bare media attachment; the author's surrounding prose describes restoring the previously selected folder/file. Its media type and pixels remain **Unverified**: a separate ordinary HTTPS HEAD request returned 403, and no media body was requested or access barrier bypassed. It is not classified as a board photograph.

This bounds one current original-repository issue/comment collection, not deleted, private, unlinked or other-source material. Post timestamps do not identify a physical sample or photograph date. No new image pixels were inspected, reuse permission established or image rehosted. Private receipts retain the original API records, comment results and separate denied request. Only this log was appended; no model, dataset, technical claim, package/image count, report, generated output, frontend or PDF changed. No software or hardware test was performed.

<a id="16462"></a>
## [16462] Curator web-index history and the OMEGA archive gap

Checked **2026-12-30** after the earlier [publisher/archive search](#16445) and [community-resource/source-tag follow-up](#16459). A genuinely new route was the published [Flashcard Archive web-index repository](https://github.com/flashcarts/flashcard-archive-web). Its current EZ-Flash index and actual old-directory link expose V/Vi packages, without an OMEGA target. No firmware file was downloaded, including the already identified K1.08/FW8 archive.

The actual [source-path history query](https://api.github.com/repos/flashcarts/flashcard-archive-web/commits?path=EZ-Flash%2Findex.html&per_page=100) returned **15 revisions**, with committer dates from August 22, 2024 through August 15, 2026. **Thirteen pinned HTML bodies** were read and expose no OMEGA target. Two refs separately returned **GitHub API 404 for that path**: `61674e2a4f04c43157284b90ba809a2984cc13e4` and `672e218de043078c5622f609548561ef7e059578`. Those deleted-path responses are not successful empty indexes. The [oldest accessed source](https://github.com/flashcarts/flashcard-archive-web/blob/5f8eec354399c05ed4fb9d5bf3de13231728c159/EZ-Flash/index.html) and [latest accessed source](https://github.com/flashcarts/flashcard-archive-web/blob/0a65bb99bf4a81372e0a963b668fae8adda035c0/EZ-Flash/index.html) remain curator index observations; their dates are not firmware release dates.

The current and old index texts reproduce the Git blob identities supplied by the directory API. Private receipts retain exact text, refs, hrefs, hashes and the two separate not-found responses. This finite source-path review does not exclude unlisted mirror-backend files, other branches/directories or removed/private material. It supplies no original 1.08/FW9 ZIP target, checksum, container identity or proof of filename reuse. The recovered 1.08/FW8 package keeps its existing attribution.

Only this log was appended. No model, data, technical claim, package/image record, shared report, generated reference or frontend changed. No SDK, game/media pack, historical executable, source build, firmware implementation/protection analysis or hardware operation was requested or performed.


<a id="16463"></a>
## [16463] Early original-OMEGA package bodies and diagnostic context

Checked **2026-12-30** after the earlier missing-1.08/FW9 work. The retained actual original-host archive index exposed previously uninspected 2018–2020 filename targets. Ten ordinary replay acquisitions now cover literal **K1.00 through K1.07**, with nine distinct raw bodies, eight decoded ZIPs and eight distinct kernel members. Root listed every manifest, CRC/hash-checked the named kernels and small bilingual readmes, and read only literal version metadata rather than firmware implementation. An independent reviewer reproduced those hashes, manifests, labels, readmes and counts.

Six received raw bodies reproduce their selected index SHA1 digests. Four do not, and that mismatch remains explicit instead of treating the local SHA256 as proof of indexed original-entity equality. The April-4 filename's two received ZIPs are identical despite one index mismatch. One April-12 raw entity is **GZIP-wrapped ZIP**: decoding its wrapper reproduces the separately acquired ordinary ZIP byte for byte. These are container/replay distinctions, not evidence of additional firmware releases or an explanation for every mismatch. Raw and decoded hashes are separate in the [package ledger](Claims/modern_packages.json).

The [new history table](../../Models/GBA/Kernel_Updates/2018_EZ-Flash_Omega.md#50691) gives eight filename/label/member-size associations and acquisition limits. K1.00/K1.02 readmes are manual pointers; K1.01 has no bundled readme. K1.03–K1.07 include the ordinary root-file/R procedure, a further lower-installed-firmware stage and reboot, without a complete source-version or recovery matrix. K1.07's member SHA1 matches the retained original manufacturer's K1.07/FW7 listing. Kernel literal labels, member timestamps, filename dates, capture dates and actual installed firmware remain distinct. The missing separate **K1.08/FW9** container is still unresolved.

The [narrow historical diagnostic note](../../Models/GBA/Kernel_Updates/2018_EZ-Flash_Omega.md#50692) records a maker-posted FW3 utility separately from current recovery. Its one-member ZIP was statically hashed/CRC-checked; its received raw SHA1 also differs from the selected index digest. The successful first-page source reading is separate from inaccessible direct post permalinks and later pages. No broader outcome, current recommendation or physical execution is inferred.

A fresh archive-index metadata request failed local ordinary certificate validation, and the web reader also could not access that query. Neither failure is an empty index result; no validation exception or fabricated capture was used. The successful payload reads used the original timestamp/URL pairs already returned by the retained index. A distinct user-posted Air modified-kernel resource was also read as documentary context, without acquiring its payload or promoting forum experiments to a stock fix.

No firmware was reconstructed, executed or flashed; no driver, source build, protection/cryptographic implementation, game/media pack or physical hardware was inspected in this pass. Original image assets and current release identities remain unchanged. The separate [writer and hardware follow-up](Community_and_Visual_Research_Log.md#16756) retains photo-search limits rather than filling component gaps from closed-shell views.


<a id="16464"></a>
## [16464] BLUE owner photograph follow-through

Checked **2026-12-30**. Following the actual next-page links after Kirby2's page-11 promise exposed a different owner report: [KKatsby post 225 on page 12](https://gbatemp.net/threads/ds-style-a-nintendo-ds-inspired-custom-kernel-for-ez-flash-omega-omega-de.680565/page-12#post-10867169), displayed June 4, 2026. The owner describes a newer cartridge using `ezbluekernel.bin`. Page-11 tail and all page-12 post bodies were read; the initial text-reader failures for linked pages 13/14 support no absence finding. A later ordinary-browser owner/keyword follow-through reached both pages: the page-13 IMG_5431 photograph is a Thai-localization screen, and page-14 EZODE-B replies concern kernel support. That bounded scan found no promised Kirby2 bare-board follow-up; it is not a complete absence claim across the thread, deleted posts or other owner sources.

The original page opened normally in the browser and exposed two exact attachment links. The first unchanged JPEG, **3444 × 2417**, was saved and independently viewed: its closed frosted shell reveals a clearly readable **EZODE-B** PCB legend, without confident complete FPGA/memory identifiers. SHA256 `81dc0d6147d536cd3150030d0b2a0c00bf623f383fd050ca6e069a2655a3cbe5`, 358,449 bytes. The second original displayed at **3024 × 4032** in the source viewer and shows a GBA SP HELP panel with **Rev.BLUE**. Saving was not confirmed; a separate single ordinary HTTPS request returned 403. No raw-file hash or firm complete FW/K transcription is asserted for that image.

The [two source-image records](../Images/Source_Index.md#image-blue_kkatsby_closed_ezode_b) credit the posting account and keep individual photographer, capture time and reuse rights unestablished. Browser dimensions for the second image remain distinct from a retained-file header check. The images occur in one owner post, without a serial-bound same-unit proof. Neither is an original-DE Rev.B/LX16 board pair or a new component/BOM measurement. Early BLUE owner context does not qualify later custom-kernel releases or all boards.

The source-image inventory gains two references; the 38 permission-recorded originals and photo PDF remain unchanged. No public JPEG is rehosted, manipulated or reconstructed. No source build, firmware/driver execution, hardware write, challenge/TLS bypass, outbound contact, commit, push or deployment was performed.

<a id="16465"></a>
## [16465] Air owner HELP photograph and original-container follow-up

Checked **2026-12-30**. The earlier uninspected `IMG_2285.jpg` lead in [Pasanik's original post 7](https://gbatemp.net/threads/many-problems-with-ez-flash-air.681128/post-10847374) now opens normally in the ordinary browser. Its actual [attachment](https://gbatemp.net/attachments/img_2285-jpg.568825/) is a **HELP-screen photograph**, not a PCB. The unchanged original is **2880 x 2160**, **777,996 bytes**, SHA256 `683351e633148000ae0c4536a1e3fc14db29e80e6598fc7c2851a1615fc8e050`. Both the source viewer and retained JPEG clearly show **FW:3**, **K:1.04** and **Rev.Air**.

This qualifies that owner's April 18, 2026 context more precisely than the initial unversioned "newest kernel" wording. It does not establish the fault's cause, a production-wide defect, fitted parts, same-unit authentication or behavior of the later FW5/K1.06 release. The source-image entry credits the posting account and keeps photographer, capture time and reuse rights unestablished. This is one new source-only reference; the 38 permission-recorded original photographs are unchanged. No photo alteration, program execution or hardware test was performed.

A separate ordinary-browser visit to the actual manufacturer-linked Air history folder again exposed `air20250802.zip`, 546.16 KB, displayed August 2, 2025. Its normal browser transfer progressed to "Save attempted", and the actual `Save manually` link carried that filename. Saving through the documented download control timed out after 20 seconds, without a completed file path. A matching-prefix check of the expected Downloads directory found no file. This is a bounded save failure, not proof that the publisher package is absent or blocked. No signed link or browser blob identifier is republished. The already inspected community copy keeps its verified kernel-member checksum association; whole original publisher-container identity and the 1.02 firmware pairing remain unestablished.

<a id="16466"></a>
## [16466] Original OMEGA manufacturer discontinuation label

Checked **2027-01-01**. The [manufacturer Products page](https://www.ezflash.cn/products/) was read in an ordinary browser and visibly names **EZ-FLASH OMEGA (discontinued)**. This primary dated classification supports changing the original OMEGA catalog availability from Unknown to discontinued. The model's [product history](../../Models/GBA/2018_EZ-Flash_Omega.md#20602) now distinguishes this label from the earlier independent replacement-by-Air report.

The label establishes neither an exact production-end day nor a software-support end, remaining manufacturer/retailer stock or every physical variant's status. Existing original-DE Chinese lifecycle evidence and the Air/BLUE records are preserved. No firmware, fitted-component or compatibility claim changes.

A separate independent text-reader attempt could not access the Products page, and one ordinary exact HTTPS request returned **403**. Those failures remain separately recorded; the primary passage above is the successful ordinary-browser reading, not a claimed static retrieval. No authentication, challenge or TLS barrier was bypassed. One claim, **20600-038**, was appended; earlier claims and log text remain unchanged. No package/image record, asset, generated output, commit or deployment was changed.



<a id="16467"></a>
## [16467] Actual publisher Air 1.02 container recovered

Checked **2027-01-01 UTC**. The ordinary [manufacturer-linked Air folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d) successfully supplied `air20250802.zip` after its normal browser transfer and actual **Save manually** control. The file is **559,272 bytes**, SHA256 `0f35b39878952638103b450a5ba0a3bccd48e879b36ae4c341a34ea9606c6ce1`. A complete byte comparison with the previously retained sam2895 community ZIP is equal; all three members and CRCs match. This resolves the **current publisher/community whole-container identity** question, beyond the earlier matching kernel-member SHA1. It is one additional acquisition observation of an already known ZIP identity, not a new release.

The two bundled changelogs retain Kernel 1.02 and its rare ADDON correction, with the ordinary R/A kernel method. They still provide no explicit low-level firmware pairing or accepted installed-source minimum. Displayed August 2 listing dates and ZIP timestamps do not establish immutable first-release bytes or first publication. Historical failures remain dated observations rather than being rewritten as successful access. No updater, source build or hardware operation was executed.


<a id="16468"></a>
## [16468] Original Air and OMEGA maintenance outcomes with source limits

Checked **2027-01-01 UTC**. Both original Reddit discussions and all eight loaded replies in each were read in the ordinary browser.

In a [May 2026 Air report](https://www.reddit.com/r/EzFlash/comments/1trqtk7/ez_flash_air_not_booting/), Tempo_114 says a crash was followed by a Game Boy logo without the Nintendo logo; alternate cards and an attempted Kernel 1.02 installation did not resolve it. The [same owner later reports that a local shop booted the cartridge on a DS and installed firmware successfully](https://www.reddit.com/r/EzFlash/comments/1trqtk7/comment/ooqis1o/). The exact DS model, starting and final firmware/kernel, installation sequence and save-retention result are unspecified, so this remains an attributed recovery case rather than a qualified update path.

A [different contributor in that thread](https://www.reddit.com/r/EzFlash/comments/1trqtk7/comment/ooptgfs/), Leather_Platypus_430, reports improved launching and saving after several combined actions: battery reseating, contact cleaning and replacing SD root files with a release they remember as FW3/K1.04. The report does not isolate which action helped or establish a durable repair. Preserve SRAM and SD backups before maintenance; this anecdote does not justify deleting the only save copy.

A [January 2022 original-OMEGA owner report](https://www.reddit.com/r/consolerepair/comments/rv26x6/ez_flash_omega/) describes save failures and intermittent `SRAM Error!`. The owner relays an S71 solder-joint diagnosis and refund option from the manufacturer; the original correspondence is not supplied. The [same owner later reports saves working after a friend performed hot-air reflow](https://www.reddit.com/r/consolerepair/comments/rv26x6/comment/hskc7gt/). This is one attributed outcome, without a confirmed joint fault, exact reworked package, process settings, installed software or long-term result. It does not establish a general reflow procedure. The [owner-linked board photographs](../../Hardware/Galleries/ez-flash-omega.md) show three angles of the same component face, with source and image-access limits retained.

UTC DOM timestamps place Tempo_114's successful-host report at **2026-05-30 10:14:27**, the separate multi-action Air reply at **06:34:35** that day, and the original-OMEGA owner's follow-up at **2022-01-14 00:51:27**. The two Air outcomes belong to different authors and are not combined into one procedure. Three actual album image URLs were opened and inspected as served 760-pixel-wide WebP derivatives, with heights 1319, 958 and 936. They show the same face, not a paired opposite-side inventory. Independent direct GETs returned 429; no original byte identity or reuse grant is claimed. No image was added to public Assets, and no physical test or generic comparison cell was resolved.


<a id="16469"></a>
## [16469] Original OMEGA mixed-version report and final announcement-page follow-through

Checked **2027-01-01 UTC**. The original [July 2025 owner report](https://www.reddit.com/r/flashcarts/comments/1mb6skg/) and its two loaded image-only comments were read in the ordinary browser. **Puzzleheaded-Tip-578** posted at **2025-07-28 04:25:53.210 UTC** and describes a secondhand original OMEGA with persistent freezing and clean-boot failures despite installing K1.10/FW9 and trying K1.08. The author describes the latter as containing FW8, says no downgrade prompt appeared, and reports remaining on FW9/K1.08. That is an attributed attempted setup with continuing failures, not an accepted working pair, authenticated updater identity, successful repair or generally supported transition. No supplied package bytes independently establish its embedded firmware.

The two image-only comments, `n5jyyfk` and `n5jyz62`, are dated **04:26:13.977** and **04:26:24.011 UTC** that day. Only served **320 × 426** previews were visible. Links labelled with 3024-pixel dimensions redirected to the comment pages; full original pixels and original-byte identity were not established. No new photograph record or component reading follows from those previews.

The actual Next link in the previously read announcement discussion exposed the [final page of the August 2021 maker thread](https://gbatemp.net/threads/ez-flash-omega-and-omega-definition-edition-minor-update.592962/page-3). All **nine loaded post bodies, 41–49**, were subsequently read in the ordinary browser. EZ-Flash2's **post 44** promises source release after stability, rather than linking the missing archive or proving source-to-payload identity. Teyer's **post 47** reports S71/S98 identification checks as OK, without a completed repair or complete fitted-part inventory. **Post 49** refers to a private message, which was not accessed or inferred. No original K1.08/FW9 ZIP target or checksum appears in those examined bodies; this is a bounded page observation, not a claim about every historical or private source.

The earlier inaccessible text-reader requests and one ordinary **HTTP 403** page-3 GET remain separate failed attempts, not successful static retrievals or evidence of an empty page. Later browser access does not supply a retained archive body. The distinct K1.08/FW9 container remains **Unknown**; installed FW9 alongside an older kernel does not identify a separate published package. No firmware implementation, source build, historical executable, updater, driver or hardware operation was performed. Only this log was appended; no claim, package, image, model/data field or comparison gap was changed.


<a id="16470"></a>
## [16470] Original-DE alternate-console and replacement outcomes

Checked **2027-01-01 UTC**. BG6TNB's original [GBA refurbishment follow-up](https://bg6tnb.github.io/gba-follow-up.html) was retrieved through an ordinary exact HTTPS GET and read alongside the [earlier article](https://bg6tnb.github.io/gba.html) that explicitly names OMEGA Definitive Edition as EZODE. The author's [pinned follow-up source](https://github.com/BG6TNB/BG6TNB.github.io/blob/a0b0635fa19b3f7e81adc4a53429495542f2124c/posts/gba-follow-up.md#L31-L41) reports failures persisting after software/card changes and dealer replacement of the DE, followed by successful operation on a different refurbished GBA. Its front matter gives **2023/08/22**; the earlier article gives **2023/08/10**. These are author-assigned dates, not authenticated exact first-publication or camera times. The retained document texts reproduce their original Git blob identities. Exact cartridge revision, software labels, serial-bound comparison matrix and the underlying console fault remain unspecified. This is an alternate-console troubleshooting outcome, not a DE component repair.

The original [InfiniteAir discussion](https://www.reddit.com/r/Gameboy/comments/1kdx4gu/) and all **17 loaded comments** were read in the ordinary browser. The original post is dated **2025-05-03 16:37:25.234 UTC**. The same author's [May 27 replacement report](https://www.reddit.com/r/Gameboy/comments/1kdx4gu/comment/mulj8tk/), at **22:27:19.847 UTC**, says the replacement works; a [March 6, 2026 confirmation](https://www.reddit.com/r/Gameboy/comments/1kdx4gu/comment/o90tqbn/), at **19:50:56.020 UTC**, reports its continued operation. These are two owner-reported observations, not continuous measured uptime, a failed-part diagnosis or a general repair rate. Other contributors' software and part-replacement experiences remain separate, and the Rev.B/EZODE description is not a pixel-paired LX16 inventory.

One [richb10169 comment image](https://www.reddit.com/r/Gameboy/comments/1kdx4gu/comment/p7bjs5e/), posted **2026-09-02 05:10:57.548 UTC**, was inspected only as the actually served **320 × 282 annotated preview**. It shows an EZODE legend and partial Spartan-6/right-memory context, without complete FPGA/MCP markings, an opposite face or a mapped original-owner unit. A larger link redirected to the comment rather than yielding adopted original pixels. The source annotation/crop was supplied upstream; no image alteration was performed by this guide. Unknown photographer/reuse rights and missing original-byte identity keep it as a source link only. No part-removal instruction or circuit qualification is adopted.

Two **Community Reported** claims and one source-preview record were appended. No package, public local asset, physical test, fitted-component specification or generic comparison cell was changed. The full Rev.B/LX16 paired-board and component questions remain open; only the original-DE page and this log gain the qualified source context.


<a id="16471"></a>
## [16471] Original OMEGA archive-catalog and backend-tree follow-through

Checked **2027-01-01 UTC**. A fresh metadata-only route used the Internet Archive's public item search and the actual [Flashcard Archive backend](https://github.com/flashcarts/flashcard-archive), distinct from the web-index history reviewed earlier. The finite searches returned **3** exact OMEGA/kernel-or-firmware items, **30** EZ-titled software/data items and **8** flashcart/flashcard firmware-or-kernel items. None identifies a distinct stock K1.08/FW9 container. The ambiguous `EZFlashZIP` item's February 2017 public date and uncertain 4shared provenance do not identify an OMEGA release; its payload was not acquired.

The [January 2026 archive item](https://archive.org/details/flashcard-archive_20260105) lists two aggregate ZIPs and links the backend repository as its source. Only item metadata and the actual source page were read; neither mixed archive was downloaded. The pinned [archive-branch tree](https://api.github.com/repos/flashcarts/flashcard-archive/git/trees/fcf2408235ff7a25d62695f4e4a666e9d2b00f64?recursive=1) has **374 entries** with `truncated: false`; its EZ-Flash paths name V/Vi files, without an OMEGA path. Following the actual [main root](https://api.github.com/repos/flashcarts/flashcard-archive/git/trees/50d8dc288f68648f738e869214eb9dd9981ca813) and its exposed tree links reached the [EZ-Flash subtree](https://api.github.com/repos/flashcarts/flashcard-archive/git/trees/aca1ba473df568f878d76f4112ce5e1bf4e84dbd?recursive=1), whose **1,491 entries** are also complete and contain no OMEGA path. The five-entry `common-kernels` top level has no EZ/OMEGA-named entry.

These are bounded filename observations, not proof that the package never existed or is absent from every branch, old snapshot, renamed file or archive collection. A full-main recursive connected-reader request returned `Transport closed`; one ordinary GET then hit the explicit 8 MiB response cap before parsing. Those incomplete attempts are recorded separately from the successful scoped tree requests. The documentary K1.08/FW9 row still lacks a distinct source-exposed container/checksum; the inspected K1.08/FW8 and K1.09/FW9 packages remain separate evidence. No accepted-source transition, new claim/package/image, physical test or comparison-field closure follows. No listed payload, program, driver, updater, source build, firmware implementation or hardware operation was used.


<a id="16472"></a>
## [16472] Version-qualified Air menu improvement and continuing failures

Checked **2027-01-01 UTC**. The original [kobrahCJ Air thread](https://gbatemp.net/threads/ez-flash-air-problem-menu-not-working-on-gba-works-on-nds.675492/) was read in full through the public web reader, then independently in the ordinary source browser: all **six post bodies** were inspected. The owner initially identifies Kernel 1.02 and describes a frozen Mode A menu on a backlit GBA while a DS works. [EZ-Flash2's post 4](https://gbatemp.net/threads/ez-flash-air-problem-menu-not-working-on-gba-works-on-nds.675492/post-10731588) says the new kernel fixes the issue. The [owner's post 5](https://gbatemp.net/threads/ez-flash-air-problem-menu-not-working-on-gba-works-on-nds.675492/post-10731644) confirms restored GBA navigation but continuing NOR-writing/save problems; DS-written entries reportedly run on the GBA. The [September 25 follow-up](https://gbatemp.net/threads/ez-flash-air-problem-menu-not-working-on-gba-works-on-nds.675492/post-10733018) combines the newer kernel with a rechargeable-battery change and reports improvement, with crashes remaining. Neither the unnamed later kernel nor a measured power cause is inferred from this partial result.

Exact browser DOM timestamps distinguish the source display from UTC. Post 1 is **2025-09-22 00:36:03 +0100**, which is **September 21 23:36:03 UTC**. The maker reply is **September 22 08:47:34 UTC**; post 5 is **12:34:04 UTC**, with an automatic merge at **12:36:41 UTC**. Post 6 is **September 25 01:38:17 UTC**. The same-day release calendar does not supply the unnamed later kernel's identity or accepted source-version minimum.

The owner-posted [inline diagnostic image](https://gbatemp.net/attachments/1758544167691-png.529204/) actually loaded and was viewed at natural dimensions **542 x 396** in that source-browser review. It shows an Air firmware-update CRC32 error and B-button return instruction, with **no installed or target version visible**. The owner's statement about a failed FW3 attempt on GBA and updating through a DS is separate prose, not a version read from the picture. A normal exact image GET by the second reviewer returned **403** and stopped; no second pixel review, retained original bytes or SHA256 is claimed. Earlier ordinary thread GET and direct permalink/image-reader failures remain separate from the later successful canonical-page/browser access. No challenge, TLS exception, guessed-size URL or repeated denied request was used.

Two claims and one source-link-only image record were appended. The maker statement is **Officially Documented** at its narrow reply scope; the continuing symptoms and combined maintenance outcome are **Community Reported**. Screenshot redistribution rights remain **Unknown**, so no public local asset was added. No package, fitted-component qualification, update/repair procedure, comparison-field closure or physical test follows. The earlier per-cell proof needs remain intact.


<a id="16473"></a>
## [16473] S71PL ordering-name and package-marking limits

Checked **2027-01-01 UTC**. A focused visual review of printed **pages 14 and 16** in the already retained [Spansion A6 manufacturer datasheet](https://www.datasheetarchive.com/datasheet/S71PL064JA0/Spansion?term=s71pl064ja0&version=1) examined the ordering diagram, the `S71PL064JA0`/`BAW`/`07` row and its package-marking note. The document is labelled **Advance Information**, dated **November 22, 2004**. It separates ordering codes from the printed BGA mark, whose note omits the leading `S` and packing-type designator. Its valid-combination list describes planned configurations; it is not an inventory of actual cartridge production or available replacement parts.

The source PDF remained unchanged, SHA256 `7dd249d42f02eb0742a63b0ccbc5d00432e75281c8122a30e4600dba7d07e9df`. Two readers independently viewed the relevant page renders. This is a newly examined identification subclause in an existing source, not a new document acquisition, photographed unit or nominal-density result. The earlier 64 Mbit/16 Mbit component finding is not counted again, and the no-photo LX16 owner report remains **Community Reported**.

One narrow **Officially Documented** nomenclature claim and a short original-DE model paragraph were appended. No fitted-unit authentication, production-wide BOM, accessible allocation, repair/replacement qualification, generic or physical closure follows. No Catalog/comparison, image/asset, package or other source claim was changed. Only ordinary document rendering and reading were used; no operating/protection implementation, firmware/source build, historical software execution, hardware operation, protected media or outreach occurred.


<a id="16474"></a>
## [16474] Conditional original-DE dealer-replacement response

Checked **2027-01-01 UTC**. The complete [Cencil discussion](https://gbatemp.net/threads/ez-flash-omega-de-visual-glitches-when-running-games-off-sd-card-but-work-fine-from-nor-memory.665552/) supplied all three post bodies and was independently read by two reviewers. The owner describes graphical errors during normal SD loading that were absent when running the same titles from NOR across several hosts/cards. [EZ-Flash2's post 2](https://gbatemp.net/threads/ez-flash-omega-de-visual-glitches-when-running-games-off-sd-card-but-work-fine-from-nor-memory.665552/post-10574271), displayed **January 15, 2025**, conditionally suggests a poor BGA joint and recommends contacting the dealer for a replacement. This is a support-account maintenance response: the forum displays the account role **Official EZ-FLASH Stuff**; employment is not independently verified here.

The [owner's final reply](https://gbatemp.net/threads/ez-flash-omega-de-visual-glitches-when-running-games-off-sd-card-but-work-fine-from-nor-memory.665552/post-10574296) states an intention to obtain a replacement, not a completed exchange or repair. The thread does not establish the failed part, original-DE hardware revision, exact installed version pairs, accepted update transitions or a universal symptom diagnosis. The displayed January 14/15 calendar dates are retained without inferring a timezone or UTC instant; underlying datetime attributes were not inspected. Source-exposed permalinks failed as separate reader requests, while their bodies were available on the complete canonical thread. No later-page or direct-permalink content is claimed.

A related Reddit discovery result was not adopted: its web-reader retrieval failed and one ordinary exact HTTPS request returned an HTML shell, not the discussion. No replacement outcome, same-owner relationship or chronology was inferred from its indexed excerpt. There was no alternate-origin, API, TLS or challenge workaround.

One **Officially Documented** claim at this narrow account-response scope, `DE-CENCIL-DEALER-EXCHANGE-ADVICE-20250115`, is appended, bringing the modern ledger from **201 to 202**. Earlier claim objects and ledger prefix, model contents and all old log bytes are preserved. The DE repair section receives one additive paragraph plus a dated review note and retains **47 categories**. No generic/comparison field, package, image, physical specimen or fitted component is added or closed. No program, driver, updater, protected game/save/media, source implementation, historical execution, hardware operation or outreach was used. The BGA wording is not a repair instruction.


<a id="16475"></a>
## [16475] Original-DE EZODE/LX16 listing photographs with limited companion context

Checked **2027-01-02 UTC**. A fresh [Ruten listing](https://www.ruten.com.tw/item/22648276847477/) exposed two original **800 × 600** photographs through an ordinary source browser after its passive automatic page check cleared, without manual CAPTCHA/login intervention. The seller is `kid7ye` / 黑貓先生. The displayed listing time is **November 28, 2026 08:20:13**, with timezone unverified; this is neither camera time nor authenticated first-publication or stock proof. Earlier exact listing/CDN GETs returned **403** and stopped. Later successful source-browser display and browser-native export of already observed assets are recorded separately; no direct-GET retry, header/TLS workaround or guessed image variant was used.

Two reviewers independently viewed the unchanged original pixels. The [logic face](https://a.rimg.com.tw/c1/0b7/3af/kid7ye/b/75/22648276847477_989.jpg), **67,327 bytes**, SHA256 `19efe658b1a4de188dc55e75e7bf68e0f0f2969f4b4e18916a960e91c7f3d0a6`, clearly reads **EZODE / SPARTAN-6 / XC6SLX16**. This matches the existing manufacturer identification of original-DE Rev.B rather than separate BLUE/EZODE-B. The [companion face](https://a.rimg.com.tw/c1/0b7/3af/kid7ye/b/75/22648276847477_115.jpg), **82,443 bytes**, SHA256 `c1cd34e44c6fc8cd93393f98e03e36b0bd508a1e0a12dbc89ffcbfd44b0aea87`, reads **RAMTRON / FM28V100-TG** and shows the cell/holder, covered wired motor, microSD socket and edge switch. The companion image is parent-DE listing context only: its opposite-side identifier is not visible. Listing grouping does not authenticate a serial-bound same-unit pair.

Tentative U2 readings disagreed among reviewers, so **no U2 family, complete ordering number, suffix or density is adopted**. U4 is unreadable; full FPGA package/speed suffix, fitted-cell type, oscillator specifications, condition and production-wide BOM remain unqualified. These photographs do not authenticate the earlier text-only `S71PL064JA0BAW07` owner report or establish cartridge-accessible allocation, replacement compatibility, a completed repair or tested operation. No physical comparison question is closed.

Both photographs retain the Xianyu logo and watermark **闲鱼号：星际豆包数码达人**, distinct from the listing seller. Photographer identity/account relationships and reuse rights are **Unknown**. Only source-link image records are published; unchanged reference bytes remain private. No watermark removal, crop, rotation, enlargement, enhancement, public local asset, license grant, protected artifact, firmware execution, source build, hardware operation or outreach is involved.

One narrow **Independently Verified** visible-identification claim and two source-link image records are appended, preserving all **202** earlier modern claims, **52** earlier image objects and old serialized contents. Both image records associate only parent model **20700**; revision qualification is carried by the visible logic-face identifier, not independently assigned to the companion face. The DE page receives additive physical-evidence/source/date notes and retains **47 categories**. No Catalog, comparison/data field, package, asset, PDF, generated output, status report or Git operation is changed in this scoped integration. Full same-unit S71/S98 parts and broader batch evidence remain open.


<a id="16476"></a>
## [16476] Deeper Air Kernel Fix prerequisite and save-document review

Checked **2027-01-02 UTC**. The Air model already linked TheMechanix's [Air Kernel Fix discussion](https://gbatemp.net/threads/ez-flash-air-kernel-fix.687280/); this is a deeper original-document review, not a first-discovery claim. All **five canonical post bodies** were read through the public source reader. Author posts `10961990` and `10962030` display **December 5, 2026**; the final lower-firmware request `10962936` displays **December 7**. Source datetime/timezone attributes were not inspected. A separate post-1 permalink rewrote to an older cached canonical view with relative labels, which were not used as dates; three other permalink-reader failures do not supply new bodies or negate the canonical-page read. No later answer is inferred beyond these loaded posts.

The actual linked [repository](https://github.com/The-Mechanix/ezairkernel) was reviewed through original metadata and pinned documents at main commit **`50d4f0c54d0237aeec23cecbfd7ce00885b729e8`**, whose commit time is **December 6, 2026 03:10:23 UTC**. The [README](https://github.com/The-Mechanix/ezairkernel/blob/50d4f0c54d0237aeec23cecbfd7ce00885b729e8/README.md), **7,908 exact UTF8 bytes**, reproduces Git blob `1cea6d64e2b6515b86cc4deac471e509b18e40d9` and SHA256 `20239ae7f1723d9e528b274f8ecc110c2ae56b7814c609375178135044352b38`. The **11,558-byte** [LICENSE](https://github.com/The-Mechanix/ezairkernel/blob/50d4f0c54d0237aeec23cecbfd7ce00885b729e8/LICENSE) reproduces blob `29f81d812f3e768fa89638d1f72920dbfd1413a8` and declares Apache-2.0, without independently licensing every vendor/emulator/media component. Source commit time is not a compiled-release publication or identity guarantee.

The author explicitly requires an Air **already on FW5/K1.06** and says the kernel is tested/working. The inspected discussion supplies no identified console/PCB specimen or reproducible physical matrix, and its lower-FW question has no loaded answer. README lines **13–19** describe save history, checked replacement and retained pending flags; line **43** describes Mode B handling. Line **71** names GBA `.sav`, GB/GBC `.ssv` and NES `.nsv`, with matching-progress import from older `.esv` while retaining originals. These are attributed developer statements, not independently verified runtime behavior, all stock defects, repair, data-loss prevention or a safe transition. Exact custom directories, state/RTC/conversion details and a tested stock-return handoff remain unestablished.

The checked [GitHub releases collection](https://api.github.com/repos/The-Mechanix/ezairkernel/releases?per_page=10) was empty, while the forum displayed an `ezairkernel.zip` attachment. This does not establish that distribution is absent elsewhere. Repository `ezairkernel.bin` directory metadata and the forum's displayed ZIP name/size were not treated as acquired bytes, independent hashes, a named build version or payload/source equivalence. No binary, artwork, cheat, game, save, music/media pack, implementation file or build was obtained or executed; no cartridge was operated or repaired.

Two narrowly scoped **Officially Documented** claims are appended to the community ledger, **82 to 84**. Here that class means the community project's original developer documentation, not official EZ-FLASH approval or independent hardware testing. A concise [profile](../Community/Air_Kernel_Fix.md#17300), kernel-directory/Air-choice links and a minimal replacement of the existing Air software mention preserve the distinct Oxygen/DSSMM and stock histories. All earlier claim objects/serialized prefix, old log bytes and Air's **47 categories** remain intact. No stock/data row, generic or physical comparison closure, image, package, asset, generated output, shared status report or Git operation is included in this scoped change.


<a id="16477"></a>
## [16477] Pinned Air Kernel Fix file identity after the documentary checkpoint

Checked **2027-01-02 UTC**. The [pinned repository directory](https://api.github.com/repos/The-Mechanix/ezairkernel/contents/?ref=50d4f0c54d0237aeec23cecbfd7ce00885b729e8) actually returned an `ezairkernel.bin` entry at commit `50d4f0c54d0237aeec23cecbfd7ce00885b729e8`, with size **2,123,424 bytes**, Git blob `e0bc08af8eb8b2a1cb353724c298e87332ebc1e4` and its exact raw download URL. One ordinary GET of that returned URL retained the file unchanged: SHA1 `fb1496d5138d711e7271d2268f7252500ee15f4b`, SHA256 `d22deaca7a14a00fd181e4ab17b8d2f87565c0adb6cf2c7dd2c9b23716b15ffa`. Recomputing Git's blob-header fingerprint matches the API identifier. These are distinct hash constructions, not a manufacturer signature or proof of a source build.

The direct binary-file connector request rejected non-UTF8 content as a tool capability limit; the pinned directory metadata succeeded. The ordinary returned-URL acquisition used default TLS verification with no custom headers, URL variant or retry. No instruction/disassembly/data parsing, version-string scan, embedded emulator/media extraction, program execution, source build or hardware operation occurred. The file remains private; only its provenance and original source links are recorded.

This identifies one **unofficial Air Kernel Fix committed file**, not an official stock release or a new tested transition. The developer's FW5/K1.06 requirement remains documentary. Source-to-binary functional correspondence, exact emulator/build version, physical installation/saves, repair and rollback remain unverified. The snapshot commit's December 6, 2026 time does not establish binary build, upload or first publication. The earlier metadata-only checkpoint and full-thread/README review retain their original dates and scope; the profile gains a later same-day identity note rather than silently rewriting that history.

The forum shows an `ezairkernel.zip` attachment, but its actual href/bytes were not recovered here. One ordinary exact canonical-thread request for link discovery returned **403** and stopped, without alternate origins, headers or guessed attachment IDs. No equality with the forum ZIP is claimed, and the earlier empty GitHub release collection is not treated as absence of distribution. No archive/member inventory is invented for this raw binary observation.

One raw `community_kernel_binary` acquisition is appended to the modern package ledger, **30 to 31**, and one **Independently Verified** community file-provenance claim brings the community claim ledger from **84 to 85**. Earlier objects and serialized prefixes, all old log bytes and the profile's six anchors remain intact. The profile receives a dated identity follow-up, while the directory narrows its remaining question to forum-ZIP/source correspondence. No stock firmware/data/model row, image/asset, generic/physical comparison closure, implementation finding or public binary rehosting is changed.

<a id="16478"></a>
## [16478] An attributed OMEGA S71 replacement outcome

Checked **2027-01-02 UTC**. Sock_'s [post 81](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/post-10442854) and [post 85](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/post-10442871), displayed June 19, 2024, document a claimed successful S71 replacement after unsuccessful reballing. The original OMEGA maintenance paragraph retains this as an owner-reported outcome, with exact fitted part, revision, software, diagnosis and durability unqualified. No repair procedure, physical-capacity value or model-wide failure conclusion is added.

The ordinary web reader exposed the relevant complete original bodies on [canonical page 5](https://gbatemp.net/threads/basic-repair-guide-of-current-ez-flash-products.601332/page-5); a separate direct GET returned HTTP 403 once and stopped, and the reader's exact post-permalink requests failed separately. Source access is established by the canonical post bodies, not those failed requests. No image or media was acquired, no component or historical program was operated, and exact UTC posting instants remain uninspected. Earlier photo-search examination of this page is preserved; this pass adds the narrower completed-outcome reading, not a new board-pair claim.

<a id="16479"></a>
## [16479] Original-DE support outcome without an identified transition

Checked **2027-01-02 UTC**. In the [original discussion](https://gbatemp.net/threads/ez-flash-definitive-ed-m-l-and-other-eeprom-64k-games-not-saving.604005/), Kirtide's January 19-20, 2022 posts 16-18 describe selective save failures, a manufacturer update direction and reported immediate success. The earlier Shift discussion is separate; its K1.03/FW4 directions do not identify Kirtide's installed or applied version. The mutable latest-download link supplies no immutable historical package or safe transition ladder. Hardware revision, full components and durability remain unestablished.

All 18 original post bodies were read through the ordinary canonical-page web reader; exact post-permalink reader requests failed separately. The coordinating reviewer independently confirmed the relevant original passages. Exact UTC posting instants were not inspected. No attachment, game/save data, image, binary, source implementation or hardware operation was acquired or performed. This adds one attributed support-outcome claim and a troubleshooting note, without stock-version, package, comparison, image or physical-component changes.

<a id="16480"></a>
## [16480] Air owner corrects an earlier FW3/K1.04 test

Checked **2027-01-02 UTC**. [Paluding's original posts 66 and 68](https://gbatemp.net/threads/ez-flash-air-new-960mb-nor-flashcart.673557/page-4), displayed September 22 and 29, 2025, distinguish an earlier mixed result from the same author's later correction. Repeated rewriting and possible contact effects remain confounded; package identity, installed source firmware and durability are unestablished.

Actual canonical-page bodies were read through the ordinary web reader and independently reviewed. Separate permalink-reader failures and a stopped direct **403** request do not contradict that access. The retained reader representation is not raw publisher HTML or image bytes. No firmware execution, protected data, implementation review or hardware operation occurred. One attributed claim and an additive Air troubleshooting note preserve all earlier objects/text; no comparison, stock-version, package or image finding is added.

<a id="16481"></a>
## [16481] Recovered Chinese Air FAQ and documentary limits

Checked **2027-01-02 UTC**, following the earlier listing-only/manual-access observations. The actual **`air-cn.pdf`** row in the [maker-linked Air folder](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d) now supplied the original **341,796-byte**, **seven-page** PDF; SHA256 `bba9bd1a3435aa1d6902ce8ae385cc0a70bcca6a693c7c0d74ed71d8df2e6106`. Its visible title is **EZ-FLASH Air 常见问题解答**, with no stated manual revision or publication date. PDF creation/modification metadata records **July 17, 2025 at 08:07:59 UTC**, separately from the folder's **July 29** listing date; neither establishes first publication or immutable launch bytes.

Page 5 repeats the ordinary root `ezairkernel.bin`/R kernel installation and A-confirmed embedded firmware prompt when the installed firmware is lower. Pages 1/3/7 repeat pending-SRAM, Mode A/Mode B and first NOR save warnings. These agree with the retained English FAQ without adding an explicit source-version minimum, 1.02 firmware pairing, downgrade/recovery matrix or later FW4/FW5 migration qualification. The later inspected release-specific NOR migration notes remain separate. Page 5's FW1/K1.00 HELP screen is illustrative, not an installed-unit or acquired-updater test.

Actual rendered pages 1/3/5/6/7 were reviewed. Page 6's **640×480** board illustration has the same decoded MuPDF image digest `dba169ffd4daef669b4bca1d34ced488` as the retained English page 6: no new specimen, opposite-face pair or fitted-part finding. The ordinary public Browser download required no account/client/purchase/bypass; a sign-in preview was closed. Temporary signed/blob routes are not source identities. No public PDF/image or reuse grant is added.

One **Officially Documented** source-observation claim, **20800-048**, brings the modern ledger from **206 to 207**, preserving earlier records. This closes the limited availability/inspection question for this document, not a physical, firmware-transition or current-comparison question. Technical Data/Catalog, firmware/package/image records and public Assets remain unchanged; the source-registry backlink is separate bookkeeping. No updater was executed and no hardware operation was performed.

<a id="16482"></a>
## [16482] Reported OMEGA save interchange and filename limits

Checked **2027-01-02 UTC**. [akibyon's OMEGA account](https://www.quickcaman.com/?p=8111) displays **March 13, 2021 at 22:23:55 +09:00** (**13:23:55 UTC**). The author reports a same-game RG351P `.srm` save working after renaming it `.sav` and copying it into the root `SAVER` folder, with the reverse transfer also working. This is a reported filename change and outcome, without measured byte identity, encoding, length or conversion. Emulator/core, OMEGA kernel/firmware, exact tested files and durability remain unestablished. Speculative cable and DS dual-slot comments are excluded.

One ordinary exact HTTPS request after an internal reader failure supplied the current **93,864-byte UTF-8** HTML body, SHA256 `55e3e8bed5165625aae5baedafdcf5dac8de75e62454798cd9cac985037d1080`. The displayed timestamp does not authenticate unchanged first-publication bytes. A separately selected featured JPEG supports original-style OMEGA product context, not a PCB/revision or test-unit pairing; it remains private with no reuse grant or source-image ledger addition. No game, save or software data was acquired or executed.

One **Community Reported** claim, **OMEGA-AKIBYON-RG351P-SAVE-INTERCHANGE-20210313**, brings the modern ledger from **207 to 208**, preserving the earlier objects. An additive 20628 owner-context paragraph leaves the format table and existing backup/state cautions intact. Technical Data/Catalog, comparison/audit, firmware, software/package and image records, public Assets and photo PDF remain unchanged; source-registry bookkeeping is separate. No generic, full-format, physical or safe-transition question is marked resolved.
