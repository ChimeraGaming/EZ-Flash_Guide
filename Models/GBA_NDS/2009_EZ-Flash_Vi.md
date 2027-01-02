<a id="21500"></a>
# [21500] EZ-FLASH Vi

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|                       __     __  ___                         |
|                       \ \   / / |_ _|                        |
|                        \ \ / /   | |                         |
|                         \ V /    | |                         |
|                          \_\    |___|                        |
|                                                              |
|                         EZ-FLASH VI                          |
|                   MODEL REFERENCE [21500]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

Applicable models: EZ-FLASH Vi; revisions are distinguished below.

[Return to Index](../../README.md) | [Model Directory](../README.md) | [Previous Section](2008_EZ-Flash_V_Plus.md) | [Next Section](../README.md)

Evidence terms are used literally: **Officially Documented** identifies manufacturer material; **Independently Verified** identifies documented independent testing with its scope stated; **Community Reported** is a report with limited confirmation; **Unverified** needs stronger evidence; **Unknown** means the reviewed sources did not settle the point; **Not Applicable** explains a category that does not apply. No hardware testing was performed for this guide.

Page contents:

- [21501] [Overview](#21501)
- [21502] [Product History](#21502)
- [21503] [Release Date](#21503)
- [21504] [Hardware Revisions](#21504)
- [21505] [Cartridge Identification](#21505)
- [21506] [PCB Identification](#21506)
- [21507] [Supported Consoles](#21507)
- [21508] [Supported Game Systems](#21508)
- [21509] [Technical Specifications](#21509)
- [21510] [Hardware Components](#21510)
- [21511] [Memory Specifications](#21511)
- [21512] [Storage Compatibility](#21512)
- [21513] [Battery Information](#21513)
- [21514] [Power Consumption](#21514)
- [21515] [Real-Time Clock](#21515)
- [21516] [Firmware History](#21516)
- [21517] [Kernel History](#21517)
- [21518] [Official Downloads](#21518)
- [21519] [Required Software](#21519)
- [21520] [Initial Setup](#21520)
- [21521] [Firmware Installation](#21521)
- [21522] [Firmware Recovery](#21522)
- [21523] [Directory Structure](#21523)
- [21524] [Installing Games](#21524)
- [21525] [Launching Games](#21525)
- [21526] [Save Management](#21526)
- [21527] [Save File Formats](#21527)
- [21528] [Save Backup and Restoration](#21528)
- [21529] [Cheat Support](#21529)
- [21530] [Theme Support](#21530)
- [21531] [Thumbnail Support](#21531)
- [21532] [Save State Support](#21532)
- [21533] [Soft Reset Support](#21533)
- [21534] [Sleep Mode Support](#21534)
- [21535] [Rumble Support](#21535)
- [21536] [Link and Multiplayer Compatibility](#21536)
- [21537] [Emulation Support](#21537)
- [21538] [Homebrew Compatibility](#21538)
- [21539] [Additional Features](#21539)
- [21540] [Known Issues](#21540)
- [21541] [Limitations](#21541)
- [21542] [Troubleshooting](#21542)
- [21543] [Hardware Repairs](#21543)
- [21544] [Frequently Asked Questions](#21544)
- [21545] [Related Guides](#21545)
- [21546] [Sources](#21546)
- [21547] [Last Verified Date](#21547)

<a id="21501"></a>
## [21501] Overview

EZ-FLASH Vi is a Nintendo DS Slot-1 flash cartridge. It loads DS-mode software from microSD. GBA memory, rumble and expansion RAM come from a separate compatible Slot-2 device, usually the 3in1, rather than the Slot-1 card itself. [Platform reference][V10], [operation][V12].

<a id="21502"></a>
## [21502] Product History

Vi followed V Plus with DSi-era boot compatibility. It retained the family interface while introducing hardware-specific updaters and later kernel branches. Numerical hardware IDs H705/H805 and the installed pre-/post-v101 firmware generation are separate compatibility checks; the historical “old Vi” label does not identify a third hardware family. [Contemporary review][V10], [later version display][V11], [historical compatibility index][V13].

<a id="21503"></a>
## [21503] Release Date

**Officially Documented:** the manufacturer lists Vi among current products in an actual **December 31, 2008** capture. Its December 5 English product capture does not yet list Vi; this difference dates the observed page change, not the product's first sale. The February 25, 2009 news capture already contains the Vi release notice and Standard/Express packages. **Unknown:** the exact announcement and first-sale days. A January 28, 2009 independent review provides a separate contemporary observation. The stable `2009_` filename is retained for existing links and does not override the earlier manufacturer listing. [December product listing][V32], [February release notice][V33], [January review][V35].

<a id="21504"></a>
## [21504] Hardware Revisions

Record numerical hardware **705/805** separately from installed firmware. Original support history assigns **v14 to 705** and **v15 to 805**; **v101 unifies both**. The authentic v101 bundle requires source firmware **v12 or later** and changes the expected kernel filename. The directory's label “Vi old” does not establish a third PCB family or make 705/805 alone sufficient to choose card files. [Early branch history][V37], [original v101 bundle][V36], [original v101 support notice][V38], [later directory][V45].

The photographed `EZ5081` PCB remains unpaired with a HELP hardware number. Shell color and promotional packaging must not fill that missing mapping.

<a id="21505"></a>
## [21505] Cartridge Identification

Identify the actual printed product name and Slot-1 connector. Record the menu hardware/firmware/kernel fields if available. A bundle with a GBA-shaped expansion contains two devices with separate requirements. Shell color, a DS menu game icon, and seller shorthand such as EZ5 are insufficient to select an updater. [Illustrated operation][V10], [family documentation][V12].

[mamosuke's original owner photographs][V53] show a white-label Vi, its reverse/side microSD opening, and a labelled V / V Plus / Vi comparison. The article carries a **January 10, 2009 metadata label**, also retained in an [actual August 22, 2019 capture][V54]. This dated owner report supplies exterior context, without an earlier 2009 availability bound, a numerical hardware ID or an internal component inventory; the earlier manufacturer listing and unknown first-sale day remain as stated above.

<a id="21506"></a>
## [21506] PCB Identification

Record the HELP hardware/firmware display, such as **H[805] F[101]**, separately from PCB silkscreen. Actual full-resolution photographs credited to **yuye** in FAST6191's review visibly show **`EZ5081`** and **`2009/04`** on one board. The code's final glyph is `1`. Neither photograph pairs that board with a displayed H705/H805 number; camera filenames containing `7056` or `7057` are not hardware-ID evidence. [Original review and photograph credits][V34], [inspected reference catalog](../../Resources/Research/Claims/ds_gb_images.json).

Tux's separate July 2010 review names components, but **H805/F101 appears in a conditional setup instruction**, rather than a readable HELP measurement paired with that PCB. Its original board photographs were not recovered in this pass. Keep the text report separate from yuye's photographed PCB; neither establishes a universal mapping between board code, shell/label, numerical hardware ID and installed firmware. [Original review wording][V11].

A separate review by **mercluke** is labelled **January 26, 2009** in an actual **February 6, 2009** archived body. Its linked photograph currently serves a watermarked view of an uncovered blue board printed **`EZ507` / `2008.12`** between the shell halves. Two reviewers independently read those identifiers. The large Groupsy/Photobucket watermark obscures complete component text; no opposite PCB face or numerical H705/H805 HELP screen is paired with it. The current served JPEG is not authenticated as byte-identical to a 2009 image. The printed identifiers do not establish a manufacture date, memory density or new typed revision. [Original review capture][V55], [current watermarked photograph][V56].

At first inspection, no such pairing had been established from the inspected photograph and review text. Four separately linked GUI photographs and the third Cart Design thumbnail had not been inspected; their contents, including HELP identifiers, were unknown. The January 1 follow-up below records what those exact URLs actually returned.

**January 1, 2027 follow-up:** the exact current **160x120 thumbnail** shows a Vi-labelled shell half, a tiny blue board with a microSD socket, and the other shell half. Two reviewers inspected it unchanged. Complete component/silkscreen text and HELP identifiers are unreadable; this adds review-linked socket-facing context, not a clear independently matched same-unit opposing-face pair. [Exact thumbnail][V57].

The separate `000_0022.jpg` photograph shows a watermarked **DSi system-menu EZ-Flash Vi icon**, not a HELP page. The three exact `s244` GUI hrefs returned **HTTP 200 HTML rather than image pixels**; their picture contents remain unknown. No H705/H805 or physical-part mapping follows. [DSi menu photograph][V58].

The malformed enclosing larger-image href was not corrected or requested. [Five-request scope and outcomes](../../Resources/Research/DS_GB_Research_Log.md#16559).

<a id="21507"></a>
## [21507] Supported Consoles

DS and DS Lite are the original baseline. DSi and 3DS-family boot compatibility depends on the exact card hardware/internal firmware and console version. An old claim of support on one console version does not establish support on all later versions. Games still run in DS mode, not DSi/3DS native mode. [2009 test context][V10], [2010 test context][V11].

<a id="21508"></a>
## [21508] Supported Game Systems

Native DS `.nds` programs in DS mode. GBA execution requires a separate Slot-2 memory cartridge on DS/DS Lite, or a separately compatible software interpreter with its own limits. `.3ds` images and DSi-exclusive operation are not supported native formats. GB/GBC/NES are emulator tasks. [Platform scope][V4], [expansion operation][V12].

<a id="21509"></a>
## [21509] Technical Specifications

| Item | Status |
| --- | --- |
| Host interface | Nintendo DS Slot-1 |
| Main game storage | Removable microSD |
| Native game format | `.nds` |
| GBA expansion memory | Separate Slot-2 cartridge required |
| Logic/boot-memory capacities | Unknown across all production boards |

Do not copy 3in1's NOR/PSRAM figures into this card's specifications. [Product operation][V12].

<a id="21510"></a>
## [21510] Hardware Components

On yuye's photographed `EZ5081` / `2009/04` board, **`XILINX`**, **`SPARTAN`** and **`XC3S50A`** are readable. The adjacent memory marking's **`S8TP`** line is readable, but its complete first line and the FPGA's remaining suffix/lot lines are unresolved. The other side exposes the microSD socket and smaller components whose complete markings cannot be read reliably. These are photograph observations of one unit, without electrical testing. [Original PCB photographs][V34], [literal inspection notes](../../Resources/Research/Claims/ds_gb_images.json).

The separate July 2010 review text names `XC3S50A` and Renesas `M6MGB641S8TP`. That attribution is a reviewer report rather than a fresh visual transcription of its inaccessible photograph. It must not supply the unreadable first line of yuye's different sample. Internal boot/working storage remains distinct from DS games/saves on microSD and from a separate 3in1 expansion. [Reported component identification][V11].

<a id="21511"></a>
## [21511] Memory Specifications

**Not Applicable:** user GBA PSRAM/NOR capacity for the Slot-1 card. **Unknown:** complete internal logic/boot-memory sizes across revisions. DS game saves and game storage must be distinguished from boot memory, and from separate 3in1 save SRAM. [Platform reference][V4], [expansion operation][V12].

<a id="21512"></a>
## [21512] Storage Compatibility

SDHC support is established; 4-32 GB FAT32 is the conservative historical SDHC range. Larger reformatted cards are not verified by the historical product specification, and exFAT is not established. Back up the complete card before formatting. [Vi historical feature documentation][V12].

<a id="21513"></a>
## [21513] Battery Information

**Not Applicable to routine Slot-1 save maintenance:** no user coin cell is required for the ordinary DS save-file workflow documented here. The DS console supplies its own system clock. A separate 3in1 battery retains that expansion's pending GBA save and must be managed separately. [DS save-method discussion][V8], [expansion save behavior][V12].

<a id="21514"></a>
## [21514] Power Consumption

**Community Reported:** FAST6191's written review reports approximately **20 mA more than retail**, including during sleep. It does not specify the current-test console/revision, supply, measurement point/instrument, fixed workload, display settings or repetitions. This is a reported difference, not 20 mA total cartridge consumption or a comparable model ranking. [Original power paragraph][V34].

<a id="21515"></a>
## [21515] Real-Time Clock

**Not Applicable as an added cartridge RTC.** DS programs use console time facilities. A separate 3in1 does not add native RTC for GBA games. A battery on another cartridge in the bundle does not establish RTC inside the Slot-1 card. [Expansion hardware reference](https://wiki.gbatemp.net/wiki/EZ-Flash_3_in_1).

<a id="21516"></a>
## [21516] Firmware History

| Version or tool | Documented scope and prerequisite |
| --- | --- |
| v5 / v9 | Actual original updater payloads recovered; no bundled readmes, so their complete supported source-version maps remain unresolved |
| v12 | Original support/hosting documentation serves 705/805 and warns against downgrade across the changed bootstrap |
| v14 / v15 | Original support thread assigns v14 to H705 and v15 to H805; these are hardware-specific pre-v101 releases, not universal Vi updaters |
| v101 | Authentic bundle requires **v12 or later**, unifies 705/805 and changes the kernel name to `ez5isys.bin` |
| v103 | Bundled 3.0OB6 changelog requires **v101 first** |
| v104 / v105 | Original readmes require **v101 minimum**; v104 notes a fixed CRC-error case from v103 |
| 106A | Write-loop fix; exact root filename **`EZ5F106A.nds`** required. Separate readme omits a source minimum; authenticated bundled UI asks for **v101 first**. Enforcement and accepted-version bounds were not inspected |
| Unbricker 1.01 | Recognition fix over 1.0; older recovery documentation names target 107 |
| v108 / v108a | v101 minimum; v107 and specified v108 white-screen cases are directed to Unbricker 2.0 |
| Unbricker 2.0 | Opening changes name target 108; inherited walkthrough still says 107 and must not be read as the new target |

These are historical compatibility records, not a requirement to install every intermediate updater. Exact updater/member fingerprints and original readme locators are in the [package ledger](../../Resources/Research/Claims/ds_gb_packages.json). [v101][V36], [early history][V37], [v103 bundle][V44], [v104][V39], [v105][V40], [106A][V41], [Unbricker 1.01][V42], [Unbricker 2.0][V43], [108a][V28].

<a id="21517"></a>
## [21517] Kernel History

The official 2009 page lists **1.90OB11** for V/V Plus/Vi and explicitly states **1.86H does not support Vi**. After the v101 firmware transition, both 705 and 805 expect **`ez5isys.bin`**; retaining only `ez5sys.bin` can produce an apparently failed boot. The authentic transition bundle includes both kernel filenames and the updater, while later 3.0OB6 bundles the same v101 updater under a slightly different filename. [Primary2009 listing][V24], [original transition bundle][V36], [later bundle][V44].

The recovered 2016 and June 2026 directories list old-firmware Vi **2.0RC20** and the 3.0 branch **3.0OB8**. Actual packages confirm root **`ez5sys.bin`** for 2.0RC20 versus **`ez5isys.bin`** for 3.0OB8, with `EZ5Shell/`. The 3.0OB8 URLs with and without a space yielded identical RAR bytes. Member dates remain package metadata, not automatically first-publication days. [Manufacturer directory][V45], [older package][V26], [newer package][V27].

The actual [1.90OB11 archive][V52] has **226 members**, with root **`ez5sys.bin` plus `moonshl/`**, rather than `EZ5Shell/`. It contains no `ez5upldr.bin` or bundled readme/changelog. The kernel ZIP timestamp is **April 1, 2009, 14:08:30**, timezone unspecified; neither that timestamp nor the July 31, 2011 archive capture establishes first publication. No installed-source firmware minimum or recovery path is supplied.

Its `moonshl/Lang/English.ini` help labels **R+X** as GBA saver backup, **R+Y** as saver loading and **R+A** as running the 3in1 card. These are version-specific shipped labels, not a hardware test, memory-bank map or universal later-kernel controls. [Package and ordinary help text][V52].


A manufacturer-hosted support post by **听风** (displayed supermoderator), dated **August 20, 2010**, assigns **V/V Plus/old-firmware Vi** to **2.0RC17**, and **Vi firmware[101]** to **3.0OB2**. The actual September 6 capture retains those branch labels and publisher links; at the earlier notice-only review, those two payloads had not yet been inspected. This is historical installed-firmware context, without a new Vi hardware class or a safe transition/recovery guarantee. [Original support announcement][V59].

**Later January 1, 2027 package follow-up:** the actual RC17 RAR4 contains **52 entries: 45 files and 7 directories**, with root `ez5sys.bin` (481,856 bytes), `RC17logs.txt` and `EZ5Shell/`. The kernel contains the literal `2.0 RC17`. The log includes RC17/RC16/RC15 sections and has an August 23, 2010 member date, later than the August 20 notice; neither member nor January 2015 capture dates authenticate first publication. No `.nds` updater file or separate prerequisite README is listed. [Inspected RC17 archive][V60].

The separate OB2 RAR4 has **60 entries: 53 files and 7 directories**, root `ez5isys.bin` (469,056 bytes), `changelog.txt` and `EZ5Shell/`; its kernel literal is `3.0 OB2`. Bundled notes report reset/combined-RTS freezes, truncated big-icon names and a startup-animation setting hang. These are historical OB2 warnings, not reproduced hardware results or later-kernel guarantees. [Inspected OB2 archive][V61].

A later January 1, 2027 static follow-up recovered the original-host **RC16.rar**: **51 entries (44 files/seven directories)**, root `ez5sys.bin` (479,296 bytes), `RC16logs.txt` and `EZ5Shell/`. The kernel contains **2.0 RC16**. The cumulative notes report fixes for **some soft-reset issues** and retain RC15 history; this is not a universal reset result. April 30, 2010 member dates and the February 2012 capture do not establish first publication or a safe update path. [Inspected RC16 archive][V62].

The actual **space-named 3.0 OB4.rar** has **60 entries (53 files/seven directories)**, root `ez5isys.bin` (472,640 bytes), `logs.txt` and `EZ5Shell/`. Its kernel contains **3.0 OB4**. The log lists title fixes; it does not establish that earlier OB2 issues are resolved. The encoded-space publisher URL is preserved. December 24, 2010 member dates and the October 2014 capture are not first-release proof. No `.nds` updater file or separate prerequisite README is listed. Accepted source-version and transition safety remain unestablished. [Inspected space-named OB4 archive][V63].

The inspected **2.0RC18.rar** contains **51 entries (44 files/seven directories)**, root `ez5sys.bin` (487,488 bytes) and `EZ5Shell/`. The kernel contains **2.0 RC18**; the manifest lists no changelog or separate prerequisite README. Its November 4, 2010 kernel member date and January 2015 capture do not establish first publication or a safe update path. [Inspected RC18 archive][V64].

The inspected **3.0OB7.rar** has **60 entries (53 files/seven directories)**, root `ez5isys.bin` (485,952 bytes), `changelogs.txt` and `EZ5Shell/`; the kernel contains **3.0 OB7**. The bundled notes report a seven-character missing-text fix in big-icon mode and ARGV/homebrew-boot changes. Their tentative recovery-tool support wording does not establish a completed recovery or procedure. October 26, 2011 member dates and the January 2015 capture are not first-release proof. No `.nds` updater file or separate prerequisite README is listed. Accepted source-version and transition safety remain unestablished. [Inspected OB7 archive][V65].

The inspected **2.0RC6_9-18.rar** contains **34 entries (28 files/six directories)**, root `ez5sys.bin` (460,864 bytes) and `EZ5Shell/`. Its kernel contains **2.0 RC6**; no changelog is listed. September 18, 2009 kernel member metadata and the January 2015 capture do not establish first publication or a safe update path. [Inspected RC6 archive][V66].

The inspected **190ob10.zip** contains **226 entries (214 files/12 directories)**, root `ez5sys.bin` (776,256 bytes) and `moonshl/`, rather than the later `EZ5Shell/` tree. Its kernel contains literal **1.90 beta 10**. The bundled English help identifies its own older **EZ5 Plus/kernel 1.72** adaptation and describes `SAVE` and `GBASAVE` backup locations; this is carried-forward documentation, not a beta10 or Vi-specific runtime test. March 18, 2009 kernel metadata and the February 2021 capture are not first-release proof. Neither archive lists a `.nds` updater or dedicated prerequisite README. Accepted source-version and transition safety remain unestablished. [Inspected beta10 archive][V67].

<a id="21518"></a>
## [21518] Official Downloads

The current [manufacturer directory](https://www.ezflash.cn/download/) remains the starting point. Its actual **June 2, 2026 archived capture** retains 2.0RC20 for V/V Plus/Vi old and 3.0OB8, v108a and Unbricker 2.0 for the Vi 705/805 section. The earlier 2016 page's IV 1.77 label points to a DS archive, so exact link and payload identity must be checked. A newer archive capture is not a new firmware release. [2026 directory][V45], [2016 mislabel][V25].

Actual original v5, v9, v15, v101, v104, v105, 106A and recovery packages were retrieved and inspected without execution. The v101 7z archive contains **`ez5i_firmwreUP_V101.nds`**; 3.0OB6 contains identical v101 bytes as **`ez5firmwreUP_V101.nds`** and also its v103 updater. Preserve the spelling supplied by each package; 106A has its own documented filename dependency. The 2.0RC20 URL ends `.rar` but holds ZIP, whereas 3.0OB8 and 108a are genuine RAR payloads. Installed 7-Zip decoded the previously unsupported RAR members and supplied fingerprints. [v101][V36], [3.0OB6][V44], [106A][V41], [package ledger](../../Resources/Research/Claims/ds_gb_packages.json).

The manufacturer-linked Chinese public **Legacy V/Vi** folder contained one visible file, **`2.0RC20.rar`**, in the December 30 audit. Its displayed January 18, 2021 date is cloud metadata rather than an original release date. This folder-only observation does not replace the English directory's separate Vi 3.0/updater listings, and the cloud payload was not downloaded or compared. [Observed legacy folder][V49], [listing/access receipt](../../Resources/Research/Claims/official_download_listings.json).

<a id="21519"></a>
## [21519] Required Software

A card reader, compatible FAT32 microSD and a complete matching kernel package are required. The recovered old branch uses `ez5sys.bin`; newer 3.0OB8 uses `ez5isys.bin`, with its complete `EZ5Shell/` resources. A 3in1 manager is separate. YSMenu compatibility remains unverified for this model. [Official branch assignment][V25], [older package][V26], [newer package][V27].

<a id="21520"></a>
## [21520] Initial Setup

1. Record hardware ID, internal firmware and kernel before changes; back up the full card and pending expansion save.
2. Use a console already able to boot the cartridge. A host block is not solved simply by renaming files.
3. For firmware before v101, use the documented old branch with root `ez5sys.bin`. After the authenticated v101 transition on 705/805, the recovered 3.0OB8 package uses **`ez5isys.bin`**.
4. Extract the entire matched `EZ5Shell/` as well. Keep old files in the computer backup, not a mixture in root.
5. Add one `.nds` test, safely eject, boot and verify an in-game save/reload.

Moving internal firmware to a new branch is a separate procedure with exact prerequisites; it is not part of routine card setup. [Official branch listing][V25], [actual package contents][V26], [3.0OB8][V27], [contemporary name/firmware explanation][V30].

<a id="21521"></a>
## [21521] Firmware Installation

For a kernel-only change, back up and replace the matched root binary/support directory. **2.0RC20 uses `ez5sys.bin`; 3.0OB8 uses `ez5isys.bin`.** Renaming one to the other does not convert a build. [Original packages][V26], [V27].

For any proposed internal update, record current H/F/kernel fields and consult that exact package's prerequisites. The original v101 documentation requires **source firmware v12 or later**; v103, v104, v105 and v108 document **v101** as their baseline. The separate 106A readme omits a source minimum and requires unmodified root filename **`EZ5F106A.nds`**. Its authenticated updater contains bundled UI text asking for **firmware v101 first**. This is a static text observation, not an inspected enforcement check, a complete accepted-source-version map or evidence that a transition is safe. Do not infer that every intermediate version is required or that an omitted readme prerequisite allows every earlier version. [v101][V36], [v103][V44], [v104][V39], [v105][V40], [106A][V41], [v108/108a][V28].

The recovered 2011 support thread distinguishes windirt's original **v106** notice from a later, explicitly marked **moderator 106A edit**. The latter says an already-updated v106 user need not apply 106A. Its first-page success/failure reports mostly concern v106 and do not establish a safe 106A route. The contemporary FileTrip 106A page repeats the filename/root warnings but labels its screenshots as inherited from v101; those screenshots are not prerequisite evidence. [Original support page and moderator edit][V50], [FileTrip description][V51].

Historical v12 and later support documentation warn against **firmware downgrade** across changed bootstrap generations. A claimed downgrade guard is not proof every old updater fails safely. Keep stable power and an external save/card backup; no firmware was executed for this guide. [Original support notice][V38], [v12 hosting description][V46].

<a id="21522"></a>
## [21522] Firmware Recovery

First distinguish **missing/mismatched kernel files** from failure to detect the cartridge. After v101, missing `ez5isys.bin` can produce a black screen; one contemporary user reported success after supplying the new kernel, while another reports a card that remained undetected after an apparent successful v14-to 101 update. These are different reported failure states, without an independently diagnosed common cause. [Original filename change][V36], [reported kernel correction][V47], [separate reported detection failure][V48].

The manufacturer-distributed Unbricker readmes scope their host to **DS/DSLite**, excluding DSi/3DS, and describe Vi-specific recovery. Version 1.01 addresses recognition and names target 107. Version 2.0's opening changes update that target to 108 and add a higher-version warning, but retain stale 107 walkthrough text. Its bundled EZ5i-host note says 3.0OB7 final; the later manufacturer directory explicitly requires **3.0OB8**. Preserve that later prerequisite and the exact hardware/source readme. These records establish documented scope, not universal recovery success or downgrade support; no operational recovery walkthrough is supplied here. Do not use the original-V `ez5upldr.bin`. [Original 1.01][V42], [original 2.0][V43], [later manufacturer warning][V45].

<a id="21523"></a>
## [21523] Directory Structure

Recovered **3.0OB8** layout for the newer firmware branch:

```text
/
  ez5isys.bin
  EZ5Shell/
    ...complete supplied resources...
  NDS/
    Example.nds
  SAVE/
    ...generated DS saves...
  GBASAVE/
    ...separate integrated expansion saves...
```

The root name is verified from the actual manufacturer 3.0OB8 archive. Older 2.0RC20 uses `ez5sys.bin`. The `/SAVE/` DS path is confirmed in a 2009 transfer discussion and `/GBASAVE/` in the version-scoped family guide; an exhaustive 3.0OB8 path/configuration test was not performed. Check generated files before importing a valuable save rather than assume all older paths stayed identical. [Actual 3.0OB8 manifest][V27], [older manifest][V26], [2009 DS save confirmation](https://gbatemp.net/threads/ezflash-vi-saves-wont-load.147873/), [integrated path][V3].

<a id="21524"></a>
## [21524] Installing Games

Copy uncompressed `.nds` files into ordinary folders outside kernel support directories. Clean-ROM loading is documented; older hybrid patching paths are separate optional workflows. Preserve clean originals, and do not combine an unknown prepatch with another loader patch while diagnosing compatibility. [Platform and loading modes][V4], [operation][V12].

<a id="21525"></a>
## [21525] Launching Games

Launch the card from the DS menu and select the game through the kernel browser. If a title fails, disable cheats/reset/other addons and compare a known-good unmodified dump. On a DSi/3DS, a card failing before its menu is a host boot-compatibility problem, distinct from a game failing after selection. [Operation][V12], [game tests][V10].

<a id="21526"></a>
## [21526] Save Management

With the documented later kernels, DS saves are written to the microSD file during gameplay; finish the game's save operation before reset/power-off. This is separate from 3in1 SRAM backup on return to the manager. Do not assume that a 3in1 save has reached SD because a DS save has. [Contemporary direct-saving description][V8], [expansion backup behavior][V12].

<a id="21527"></a>
## [21527] Save File Formats

Ordinary DS backups use raw `.sav` payloads, with required size depending on the game and installed kernel. Preserve the files generated by that kernel rather than imposing one fixed length.

**Predecessor V/V Plus examples, not Vi-version evidence:** the V Plus 1.84 review describes commonly padded 512 KB saves. The original V/V Plus 1.86 cumulative history records an **8 MByte save** for one title, roughly 1.5 minutes for first creation, and allocation units larger than 8192 bytes for that case. These historical examples do not establish Vi-specific formatting, creation-time or save-size limits, and do not imply that Vi lacks larger saves. [V Plus review][V8], [predecessor V/V Plus history][V23].

Real-time-save files and GBA expansion-manager files are separate formats. Preserve originals before stripping headers, padding or changing names.

<a id="21528"></a>
## [21528] Save Backup and Restoration

Finish the game save, power off after activity completes and copy every generated save file plus settings into a dated backup. For an early loader with pending save data, complete its documented backup first; for 3in1, run the manager's SRAM backup separately. To restore, retain the current file elsewhere, copy the matching game/revision save using the installed kernel's expected name/location, and test a recognizable checkpoint. No universal save path across all historical versions was verified, so use the files actually generated by that kernel. [Version-specific operation][V12].

<a id="21529"></a>
## [21529] Cheat Support

Cheats are documented; a contemporary Vi discussion places `USRCHEAT.DAT` in `EZ5Shell/`. Older kernels can use different database formats/locations. Match the installed release and game identifier, keep an untouched save backup, and test one code at a time. Do not copy Omega `.cht` instructions here. [Vi path confirmation][V15].

<a id="21530"></a>
## [21530] Theme Support

Skinnable menus are documented, but assets depend on the kernel branch. The historical MoonShell-derived interface uses images/configuration files under its own support tree, not GBA `.skn` themes. Back up the complete working support folder before installing a skin and restore it if navigation fails. [Interface documentation][V12].

<a id="21531"></a>
## [21531] Thumbnail Support

The menu can display DS header icons and themed graphics. **Unknown:** a generally documented per-game box-art thumbnail format spanning all family kernels. The Omega thumbnail database is not a native V-family feature. Do not rename an image to match a ROM and promise automatic support. [Interface scope][V3], [Vi interface][V12].

<a id="21532"></a>
## [21532] Save State Support

Real-time save is documented for later Vi software, but title/addon compatibility varies and it is not a replacement for ordinary in-game saves. Back up both kinds and record hardware/kernel versions. Do not claim that an emulator state format can be imported. [Later feature review][V11], [Vi documentation][V12].

<a id="21533"></a>
## [21533] Soft Reset Support

Soft reset is documented as a loader/patch feature, with title and kernel limitations. Use the combination shown by the installed kernel; disable it for a clean compatibility test. DS soft reset does not imply that the same combination returns a GBA game from 3in1 to the DS browser. [Reset functionality][V12].

<a id="21534"></a>
## [21534] Sleep Mode Support

DS sleep remains game/kernel dependent; no complete revision-controlled test matrix was recovered. A lid-sleep claim from one tested title is not a universal guarantee. GBA mode does not inherit the same DS behavior. Save before long idle periods until the exact setup is known to resume reliably. [Compatibility-test scope][V10].

<a id="21535"></a>
## [21535] Rumble Support

**Unsupported as internal Slot-1 hardware.** A separately connected 3in1 provides programmable DS rumble on DS/DS Lite when software initializes it. DSi and 3DS-family systems have no Slot-2, so Vi compatibility there does not carry expansion rumble across. [Expansion documentation][V12].

<a id="21536"></a>
## [21536] Link and Multiplayer Compatibility

Multicard wireless and Download Play support vary by game, clean/addon mode and kernel. A full current matrix is **Unknown**. DS-to-GBA interaction requires a compatible separate Slot-2 cartridge and appropriate save preparation on DS/DS Lite. Save backups are essential before one-time transfers. [Historical compatibility reports][V10], [expansion functions][V12].

<a id="21537"></a>
## [21537] Emulation Support

GB/GBC, NES and other systems require separate DS homebrew emulators. Their compatibility and save paths belong to those applications. Native GBA loading uses a separate 3in1/other Slot-2 device; software emulation/interpreters are another workflow with different limits. No general claim of perfect SNES/GBA emulation is supported. [Homebrew/expansion documentation][V12].

<a id="21538"></a>
## [21538] Homebrew Compatibility

DS homebrew is supported subject to storage/DLDI and kernel compatibility. Earlier software can require DLDI patching while later kernels document automatic handling. Test the exact homebrew build and avoid assuming another Slot-1 card's driver works. Published reviews cover samples of software rather than every homebrew title. [Operation][V12], [tests][V10].

<a id="21539"></a>
## [21539] Additional Features

MoonShell-related media/text functions and separate 3in1 integration were part of the historical software ecosystem. Their presence depends on the installed package. Optional media plugins are not required to make a DS game save. Keep plugin versions/readmes with the kernel if retaining a historical setup. [Interface and plugin structure][V12].

<a id="21540"></a>
## [21540] Known Issues

Hardware/updater mismatch, console-version boot blocks and addon/game incompatibility are distinct issues. H705/H805 alone does not select the kernel/updater path: installed pre-/post-v101 firmware and each updater's documented source-version prerequisite also matter. Historical reviews also found homebrew-specific failures; they do not prove all cards are defective. [Early tests][V10], [later tests][V11], [branch index][V13].

<a id="21541"></a>
## [21541] Limitations

No native GBA or 3DS games, no Slot-2 on DSi/3DS, and no universal DSi/3DS firmware compatibility. Software choice depends on numerical hardware H705/H805 and the installed pre-/post-v101 firmware generation; historical “old/new Vi” labels must not be read as a third PCB family. Unverified YSMenu support should not be presented as a fallback. [Branch index][V13], [historical operation][V12].

<a id="21542"></a>
## [21542] Troubleshooting

First identify cartridge/hardware and kernel; back up all saves. If no kernel opens, verify card technology, filesystem, root files and complete companion folder on a spare card. If only one game fails, compare a clean file with addons disabled. For missing saves, inspect generated filenames and pending 3in1 backup before converting anything. If the console cannot detect the cartridge, compare contacts and another supported host. Internal reflashing is a later, model-specific step. [Version-specific operation][V12].

<a id="21543"></a>
## [21543] Hardware Repairs

Inspect dry contacts, shell fit and the microSD connector with power off. No universal component-replacement or hardware unbrick recipe was verified for EZ-FLASH Vi. Retain full PCB photographs and an original internal backup if a qualified repairer needs it. A separate 3in1 battery repair must not be applied to the Slot-1 board. [Hardware/operation context][V10].

<a id="21544"></a>
## [21544] Frequently Asked Questions

**Can any Vi use 3.0OB8?** The recovered branch uses `ez5isys.bin` on H705/H805 after the v101 firmware transition. Hardware ID alone is insufficient; record the installed firmware and retain the exact updater prerequisites before any internal change.

**Does DSi support mean DSi-mode games?** No.

**Can I use the original V loader updater?** No, the original-V guide excludes Vi.

[Historical branch labels][V13], [v101 transition][V36], [warning][V3].

<a id="21545"></a>
## [21545] Related Guides

[Visual reference photographs](../../Resources/Images/GB_DS.md#1593).

[V-family identification directory](2007_2010_EZ-Flash_V_Vi.md), [3in1 expansion](2007_EZ-Flash_3in1.md), [setup](../../Docs/Setup.md), [save management](../../Docs/Save.md), [homebrew](../../Docs/Homebrew.md), [troubleshooting](../../Troubleshooting/README.md).

<a id="21546"></a>
## [21546] Sources

- [Actual RC16 archive][V62] and [exact encoded-space OB4 archive][V63]: static versions and narrowly scoped bundled notes
- [Actual original-host RC17 archive][V60] and [OB2 archive][V61]: verified static manifests, root filename/version split and version-scoped bundled notes
- [Original manufacturer-hosted August 20, 2010 RC17/F101 kernel-branch announcement][V59]: forum-staff attribution and actual September 6 capture; earlier notice-only review; package evidence recorded separately
- [Exact review-linked socket-facing thumbnail][V57] and [current DSi system-menu photograph][V58]: limited pixels, no numerical HELP pairing; three separate GUI URLs returned HTML rather than images
- [Mercluke original review, source-labelled January 26 and actually captured February 6, 2009][V55], with its [current watermarked EZ507 photograph][V56]: unmapped board identifiers, not H705/H805 or historical image-byte identity
- [GameGaz dated owner article and exterior photographs][V53], with its [actual 2019 capture][V54]
- [Actual 1.90OB11 package, manifest and shipped English help][V52]
- [Official V launch, December 11, 2006][V16], [original kernel/save workflow][V17] and [1.61 update instructions][V18]
- [Official New Year Edition announcement, December 21, 2007][V19]
- [Official V Plus product/release description][V20], [Express/Standard/Bundle packages][V21] and [hardware/features article][V22]
- [Official 1.86 direct-save/version history][V23], [1.90OB11/Vi and 1.86H exclusion][V24], [v101/3.0OB1 listing][V31]
- [Recovered 2016 directory][V25], [June 2026 directory][V45] and original packages [2.0RC20][V26], [3.0OB8][V27], [v108a][V28]
- [Original v101 bundle][V36], [early hardware-specific support history][V37], [v101 support notice][V38], [v104][V39], [v105][V40], [106A][V41], [Unbricker 1.01][V42], [Unbricker 2.0][V43] and [3.0OB6/v103 bundle][V44]
- [Manufacturer Vi listing by December 31, 2008][V32], [February 2009 release notice][V33], [later March capture][V29] and [January 2009 independent review][V35]
- [Original v106 support notice and separate moderator 106A edit][V50], plus [contemporary FileTrip 106A description][V51]
- [Actual yuye PCB photographs in FAST6191's review][V34], [separate component text report][V11] and [contemporary transition support][V30]
- [Preserved version-scoped V guide][V3], [Vi guide][V12], [community archive/bootloader warning][V6], [GBASP V operation review][V7] and [historical index][V13]

- [Actual RC18 archive][V64] and [actual OB7 archive][V65]: static literal versions, complete manifests and narrowly attributed ordinary documentation
- [Actual RC6 archive][V66] and [actual beta10 archive][V67]: static literal versions, complete manifests and older-scoped English help
Archived primary pages and package manifests supersede unsupported generic filename/update assumptions. A package member timestamp is not automatically its first release date. The preserved V guide explicitly covers 1.60-1.90OB11, so later save paths remain version-scoped. No cartridge was tested for this guide. See the [claim ledger](../../Resources/Research/Claims/ds_gb.json) and [research log](../../Resources/Research/DS_GB_Research_Log.md). Credits: EZ-FLASH, Moonlight, FAST6191, ccosmos, GBASP and the cited original reviewers/wiki contributors.

<a id="21547"></a>
## [21547] Last Verified Date

2027-01-01 for the GameGaz source/date qualification and exterior photographs. The actual 1.90OB11 package, launch chronology, literal PCB photographs and renewed original updater/readme inspection were checked December 30, 2026; earlier package checks retain their December 29 dates in the ledger. No cartridge testing. Original announcements, historical official directory pages and the 2.0RC20/3.0OB8/v108a manifests/readmes were recovered directly. Remaining gaps: a complete PCB/component register, payloads/readmes for every pre-v12 transition, 106A enforcement and complete accepted-source-version bounds, exhaustive downgrade/recovery bounds, precisely verified save paths across every release, and standardized power/game/link/sleep tests.

January 1, 2027 follow-up: the actual original mercluke review body, current watermarked source photograph and literal EZ507 / 2008.12 reading were checked separately; no numerical hardware-ID, manufacture-date or memory mapping is established.

January 1, 2027 additional follow-up: all five previously uninspected exact links were requested once; two actual images were independently viewed, while three HTML responses leave the underlying picture contents unknown. This does not establish a same-unit numerical hardware-ID/PCB pairing.

January 1, 2027 source follow-up: the historical RC17/OB2 support announcement was read and its capture verified. At that notice-only stage, the archive links were documented without acquiring their payloads. The later package follow-up records those inspections separately; earlier package and hardware checks retain their own dates.

Later January 1, 2027 follow-up statically inspected the RC17/OB2 archives and selected text/version metadata. Prior notice-only observations remain dated history; no historical software or cartridge was executed.

Later January 1, 2027 static follow-up checked the original RC16/space-named OB4 archives, selected original text and literal versions; no runtime or hardware qualification.

Further January 1, 2027 static inspection checked the original RC18 and OB7 archives, selected ordinary text and literal versions; no runtime or hardware qualification.

January 2, 2027 static inspection checked the original RC6/beta10 archives, selected ordinary English documentation and literal versions; no runtime or hardware qualification.

[V1]: https://gbatemp.net/threads/new-ds-flash-kit-ez-flash-v.40536/ "Original 2006 EZ V announcement quoting the team"
[V2]: https://gbatemp.net/threads/ez-flash-v-new-year-edition.69827/ "EZ V New Year Edition contemporary announcement"
[V3]: https://wiki.bibanon.org/EZ_Flash/V "Archived EZ V 1.60-1.90 operation documentation"
[V4]: https://wiki.gbatemp.net/wiki/EZ-Flash_V "GBAtemp EZ V platform reference"
[V5]: https://gbatemp.net/threads/please-tell-me-about-the-ez-flash-v-in-its-current-state.81093/ "Contemporary discussion of New Year board and direct-SD saving"
[V6]: https://archive.flashcarts.net/EZ-Flash/ "Historical kernel index and original V bootloader warning"
[V7]: https://gbasp.ru/ezflashv-en.html "Illustrated EZ V operation review"
[V8]: https://gbatemp.net/threads/ez-flash-v-plus.95238/ "Contemporary V Plus independent hardware review"
[V9]: https://dsdatabase.org/ezvplus.html "Contemporary V Plus review"
[V10]: https://gbatemp.net/threads/my-ez-flash-vi-card-review.175237/ "August 2009 Vi review and version context"
[V11]: https://gbatemp.net/threads/ez-flash-vi-review.243172/ "July 2010 Vi review with hardware/firmware display"
[V12]: https://wiki.bibanon.org/EZ_Flash/VI "Archived Vi-specific operation documentation"
[V13]: https://wiki.gbatemp.net/wiki/Ultimate_Flashcart_Download_Index "Historical kernel compatibility index"
[V14]: https://gbatemp.net/threads/3-in-1-ez-flash-vi-lite.140489/ "Contemporary 3in1 and Vi use by March 2009"
[V15]: https://gbatemp.net/threads/help-with-ez-flash-vi-and-cheat-files.238625/ "Vi cheat database placement discussion"

[V16]: http://web.archive.org/web/20070111133956/http://www.ezflash.cn:80/en/article.asp?id=42 "Official original V announcement"
[V17]: http://web.archive.org/web/20070111133615/http://www.ezflash.cn:80/en/article.asp?id=43 "Official original V kernel and save instructions"
[V18]: http://web.archive.org/web/20071023171102/http://www.ezflash.cn:80/en/article.asp?id=46 "Official 1.61 loader upgrade instructions"
[V19]: http://web.archive.org/web/20071223194741/http://www.ezflash.cn:80/en/article.asp?id=47 "Official New Year Edition announcement"
[V20]: http://web.archive.org/web/20080828040711/http://www.ezflash.cn:80/products.htm "Official V Plus and original V product descriptions"
[V21]: http://web.archive.org/web/20080828041642/http://www.ezflash.cn:80/news.htm "Official V Plus Express packaging announcement"
[V22]: http://web.archive.org/web/20080903105805/http://www.ezflash.cn:80/news1.htm "Official V Plus hardware/features announcement"
[V23]: http://web.archive.org/web/20080829064611/http://www.ezflash.cn:80/software.htm "Official 1.86 and historical direct-save changelog"
[V24]: http://web.archive.org/web/20091001050641/http://www.ezflash.cn:80/software.htm "Official Vi compatible 1.90OB11 and incompatible 1.86H listing"
[V25]: http://web.archive.org/web/20161106144955/http://www.ezflash.cn:80/download/ "Recovered official final-branch and update listing"
[V26]: http://web.archive.org/web/20110605040235/http://www.ezflash.cn/zip/2.0RC20.rar "Actual official 2.0RC20 package, ZIP despite filename"
[V27]: http://web.archive.org/web/20180213234647/http://www.ezflash.cn/zip/3.0OB8.rar "Actual official 3.0OB8 package"
[V28]: http://web.archive.org/web/20120708032815/http://www.ezflash.cn/zip/V108a.rar "Actual official v108a update and changelog"
[V29]: http://web.archive.org/web/20090330122739/http://www.ezflash.cn:80/news.htm "Official Vi launch article and package variants"
[V30]: https://gueux-forum.net/topic/258357-ezflash5i-firmware-106/page/6/ "Contemporary Vi firmware/kernel transition support"
[V31]: http://web.archive.org/web/20100722094305/http://www.ezflash.cn:80/software.htm "Official Vi 705/805 v101 and 3.0OB1 listing"

[V32]: http://web.archive.org/web/20081231024537/http://www.ezflash.cn:80/products.htm "Manufacturer lists Vi among current products by December 31, 2008"
[V33]: http://web.archive.org/web/20090225194543/http://www.ezflash.cn:80/news.htm "Actual February 25, 2009 capture of the Vi release notice"
[V34]: https://gbatemp.net/threads/ez5i-long-term-review.239947/ "FAST6191 July 2010 review with PCB photographs credited to yuye"
[V35]: http://web.archive.org/web/20180916080805/https://gbatemp.net/threads/ez-flash-5i-vi-review.132159/ "Actual archived mercluke review thread started January 28, 2009"

[V36]: http://web.archive.org/web/20111210020135/http://www.ezflash.cn/zip/EZVi_kernelV3_OB1_Firmware_V101.7z "Original v101 bundle and logs.txt"
[V37]: http://web.archive.org/web/20100312202253/http://ezflash.sosuke.com:80/viewtopic.php?f=16&t=13991 "Original early hardware-specific firmware history"
[V38]: http://web.archive.org/web/20110208172458/http://www.sosuke.com:80/ezflash/viewtopic.php?f=16&t=13991 "Original v101 support notice and source minimum"
[V39]: http://web.archive.org/web/20110605040246/http://www.ezflash.cn/zip/ez5firmwreUP_V104.rar "Actual original V104 readme and updater"
[V40]: http://web.archive.org/web/20111117203801/http://www.ezflash.cn/zip/ez5firmwreUP_V105.rar "Actual original V105 readme and updater"
[V41]: http://web.archive.org/web/20111117202757/http://www.ezflash.cn/zip/EZ5F106A.rar "Actual 106A filename dependency and write-loop fix"
[V42]: http://web.archive.org/web/20150114003418/http://www.ezflash.cn/zip/ez5iunbricker1.01.rar "Actual Unbricker 1.01 readme"
[V43]: http://web.archive.org/web/20120708014132/http://www.ezflash.cn/zip/ez5iunbricker2.0.rar "Actual Unbricker 2.0 readme and retained stale text"
[V44]: http://web.archive.org/web/20110605040222/http://www.ezflash.cn/zip/3.0%20OB6.rar "Actual 3.0OB6 bundle with V101 and V103"
[V45]: http://web.archive.org/web/20260602225210/https://www.ezflash.cn/download/ "Actual June 2, 2026 manufacturer directory"
[V46]: http://web.archive.org/web/20091028044315/http://filetrip.net/f6069-EZ5i-firmware-update-12.html "Original v12 hosting description and downgrade warning"
[V47]: https://www.elotrolado.net/hilo_actualizado-ez5i-firmware-update-101-en-ez-flash-vi-sos_1449553 "Original user-reported kernel correction"
[V48]: https://gbatemp.net/threads/what-happened-to-mine-flash-card.243879/ "Separate user-reported detection failure after v101"

[V49]: https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=42098148&fk=55bdea "Manufacturer-linked Chinese public legacy V/Vi folder, observed December 30"

[V50]: http://web.archive.org/web/20111118140517id_/http://ezflash.sosuke.com/viewtopic.php?f=16&t=17377 "Original v106 support notice with a separately marked moderator 106A edit"
[V51]: http://web.archive.org/web/20110904075826id_/http://filetrip.net/f25924-EZ5i-firmware-update-106A.html "Actual 2011 FileTrip 106A description; inherited screenshots are not minimum-version evidence"

[V52]: http://web.archive.org/web/20110731093715id_/http://www.ezflash.cn/zip/ez5190ob11.zip "Actual original-host 1.90OB11 ZIP, historical moonshl layout and shipped English help"

[V53]: https://gamegaz.com/20090110651/amp/ "Original mamosuke Vi owner article, exterior photographs and current January 10, 2009 metadata label"
[V54]: http://web.archive.org/web/20190822000847id_/https://gamegaz.com/20090110651/ "Actual August 22, 2019 canonical-article capture retaining the historical date label"

[V55]: http://web.archive.org/web/20090206173039id_/http://merc.chuckstudios.com:80/reviews/ez5i.htm "Actual February 6, 2009 original mercluke review capture, retaining January 26 source label; received digest matches CDX"
[V56]: http://i244.photobucket.com/albums/gg27/mercluke/000_0027.jpg "Current served Groupsy/Photobucket-watermarked Vi board photograph; EZ507 and 2008.12 visibly read; no H705/H805 mapping"

[V57]: http://i244.photobucket.com/albums/gg27/mercluke/th_000_0028.jpg "Exact current 160x120 review-linked socket-facing thumbnail; no readable full parts or numerical hardware ID"
[V58]: http://i244.photobucket.com/albums/gg27/mercluke/000_0022.jpg "Current watermarked DSi menu photograph showing EZ-Flash Vi icon and website; not HELP"

[V59]: http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&extra=page%3D1 "Original manufacturer-hosted support post by 听风 (supermoderator), August 20, 2010 at 09:16; actual September 6 capture; RC17 versus Vi firmware[101] OB2 branches"

[V60]: http://web.archive.org/web/20150114041334id_/http://www.ezflash.cn/zip/2.0RC17.rar "Actual original-host RC17 RAR4; static manifest, root kernel and cumulative notes inspected"
[V61]: http://web.archive.org/web/20150114041352id_/http://www.ezflash.cn/zip/3.0OB2.rar "Actual original-host OB2 RAR4; static manifest and version-specific bundled known issues"

[V62]: http://web.archive.org/web/20120205223717id_/http://www.ezflash.cn/zip/RC16.rar "Actual original-host RC16 RAR4, static member/version inspection and scoped soft-reset notes"
[V63]: http://web.archive.org/web/20141006040241id_/http://www.ezflash.cn/zip/3.0%20OB4.rar "Actual encoded-space original-host OB4 RAR4; static member/version/log scope only"

[V64]: http://web.archive.org/web/20150114041041id_/http://www.ezflash.cn/zip/2.0RC18.rar "Actual original-host RC18 RAR4; static kernel literal and ordinary manifest scope"
[V65]: http://web.archive.org/web/20150114003413id_/http://www.ezflash.cn/zip/3.0OB7.rar "Actual original-host OB7 RAR4; static version and attributed big-icon/homebrew notes"

[V66]: http://web.archive.org/web/20150114131334id_/http://www.ezflash.cn/zip/2.0RC6_9-18.rar "Actual original-host RC6 RAR4; static kernel literal and full manifest"
[V67]: http://web.archive.org/web/20210227044929id_/http://www.ezflash.cn/zip/190ob10.zip "Actual original-host beta10 ZIP; static kernel literal and older-scoped English help"
