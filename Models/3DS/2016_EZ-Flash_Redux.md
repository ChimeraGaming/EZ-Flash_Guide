<a id="22300"></a>
# [22300] EZ-FLASH Redux

<!-- banner:start -->
```text
+--------------------------------------------------------------+
|                       E Z - F L A S H                        |
|                                                              |
|             ____    ____   ____    _   _  __  __             |
|            |  _ \  | ___| |  _ \  | | | | \ \/ /             |
|            | |_) | | |_   | | | | | | | |  >  <              |
|            |  _ <  | |__  | |_| | | |_| | / /\ \             |
|            |_| \_\ |____| |____/   \___/  /_/\_\             |
|                                                              |
|                        EZ-FLASH REDUX                        |
|                   MODEL REFERENCE [22300]                    |
+--------------------------------------------------------------+
```
<!-- banner:end -->

[Return to Index](../../README.md#0000) | [Model Directory](../README.md) | [Related: historical software](../../Docs/Firmware.md)

Applicable model: Redux 3DS cartridge. Historical identification and advertised hardware; research remains open. Reviewed 2026-12-29.

- [22301 Overview](#22301)
- [22302 Product History](#22302)
- [22303 Release Date](#22303)
- [22304 Hardware Revisions](#22304)
- [22305 Cartridge Identification](#22305)
- [22306 PCB Identification](#22306)
- [22307 Supported Consoles](#22307)
- [22308 Supported Game Systems](#22308)
- [22309 Technical Specifications](#22309)
- [22310 Hardware Components](#22310)
- [22311 Memory Specifications](#22311)
- [22312 Storage Compatibility](#22312)
- [22313 Battery Information](#22313)
- [22314 Power Consumption](#22314)
- [22315 Real-Time Clock](#22315)
- [22316 Firmware History](#22316)
- [22317 Kernel History](#22317)
- [22318 Official Downloads](#22318)
- [22319 Required Software](#22319)
- [22320 Initial Setup](#22320)
- [22321 Firmware Installation](#22321)
- [22322 Firmware Recovery](#22322)
- [22323 Directory Structure](#22323)
- [22324 Installing Games](#22324)
- [22325 Launching Games](#22325)
- [22326 Save Management](#22326)
- [22327 Save File Formats](#22327)
- [22328 Save Backup and Restoration](#22328)
- [22329 Cheat Support](#22329)
- [22330 Theme Support](#22330)
- [22331 Thumbnail Support](#22331)
- [22332 Save State Support](#22332)
- [22333 Soft Reset Support](#22333)
- [22334 Sleep Mode Support](#22334)
- [22335 Rumble Support](#22335)
- [22336 Link and Multiplayer Compatibility](#22336)
- [22337 Emulation Support](#22337)
- [22338 Homebrew Compatibility](#22338)
- [22339 Additional Features](#22339)
- [22340 Known Issues](#22340)
- [22341 Limitations](#22341)
- [22342 Troubleshooting](#22342)
- [22343 Hardware Repairs](#22343)
- [22344 Frequently Asked Questions](#22344)
- [22345 Related Guides](#22345)
- [22346 Sources](#22346)
- [22347 Last Verified Date](#22347)

<a id="22301"></a>
## [22301] Overview

Redux is EZ-FLASH's historical 3DS-format product. It is distinct from the DS-mode V/Vi/Parallel family, the GBA Omega family and the GB/GBC Junior. This entry documents identity, physical design, advertised storage and chronology. It does not provide console-security bypass or launcher-installation procedures.

<a id="22302"></a>
## [22302] Product History

The actual archived [manufacturer product page](http://web.archive.org/web/20161108230353id_/http://www.ezflash.cn:80/product/ez-flash-redux/) identifies Redux and its original photographs. The [manufacturer download archive](http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/) later retains it under LEGACY. The identified independent reviews were published in March 2017 and March 2020; they document reviewed samples rather than an exact first retail day. Continued listing does not prove continued support.

<a id="22303"></a>
## [22303] Release Date

**Officially Documented:** the recovered product page's `article:published_time` is `2016-11-02T06:53:36+00:00`; its modification metadata is November 7 and the actual archive capture is November 8. These establish the manufacturer's dated public page, while the first retail shipment day remains **Unverified**. The capture was returned by CDX and its HTML was read; it is not a guessed replay URL.

<a id="22304"></a>
## [22304] Hardware Revisions

**Unknown:** no reliable full production-revision register was recovered. Standard/Express labels in other EZ-FLASH families cannot be applied to Redux. Record printed board IDs and component markings from the actual unit before describing it as a revision.

<a id="22305"></a>
## [22305] Cartridge Identification

Look for the full **EZ-FLASH Redux** product name, 3DS cartridge shape and side-inserted microSD slot. The manufacturer's product page provides original exterior views. A side slot is an identification aid, not proof of authenticity or installed software. Do not identify a DS-mode Vi as Redux merely because both fit a 3DS slot.

Tcm0's [2020 hardware review](https://www.beyondconsoles.tk/2020/03/ez-flash-redux-review-ezflashcn.html), section 3, describes a non-spring side card slot and contacts without plastic dividers. Its inspected rear photograph shows the side opening, gold contacts and blue PCB edge; it cannot establish the slot's internal spring mechanism or every production revision. The [visual-source records](../../Resources/Research/Claims/redux_image_candidates.json) distinguish these observations from reported behavior.

<a id="22306"></a>
## [22306] PCB Identification

**Unknown:** a complete authenticated pair of PCB images with legible silkscreen and chips was not established by this review. The archived product photographs are exterior references. No Omega, Junior or Parallel PCB image is substituted as a Redux board.

The physical sections of the 2017 Hackinformer and 2020 Beyond Consoles reviews were also checked, including seven actual exterior/packaging images. They did not establish an internal component view or measured cartridge dimensions. A visible blue contact-edge board is insufficient to assign a complete PCB revision or chip inventory.

<a id="22307"></a>
## [22307] Supported Consoles

The 2016 manufacturer page advertises the 3DS family across regions, subject to historical console-software limits. Later descriptions distinguish host software from the environment shown after launch. This is not a claim of support on every current 3DS/2DS system. Redux is not a cartridge for GBA, GB/GBC or the DS Lite's Slot-2.

<a id="22308"></a>
## [22308] Supported Game Systems

The product was marketed for **3DS software** in its historical supported environment. Do not infer native GBA, GB/GBC or DS operation from another EZ-FLASH product's capabilities. The complete program-compatibility matrix remains Unverified.

<a id="22309"></a>
## [22309] Technical Specifications

**Officially Documented, advertised:** side-inserted microSD, SDHC/SDXC through 128 GB, FAT32/exFAT, multi-program selection and upgradable software. These are from the actual archived manufacturer feature list. Internal programmable-logic, NOR, PSRAM, save-memory and clock specifications remain Unknown.

<a id="22310"></a>
## [22310] Hardware Components

No authoritative Redux BOM, schematic or component substitution list was recovered. Exterior photographs do not establish the chip hidden under a shell. A modern retailer's generic flashcart description is insufficient evidence for a specific FPGA or memory part.

<a id="22311"></a>
## [22311] Memory Specifications

**Unknown:** no verified Redux-specific PSRAM/NOR/SRAM/FRAM inventory or accessible-memory map was found. Card capacity is removable storage capacity, not internal RAM. In particular, the Omega/DE 512 Mbit NOR values and 3in1 Plus 64 MiB values do not apply by brand association.

<a id="22312"></a>
## [22312] Storage Compatibility

The archived manufacturer page explicitly advertises **SDHC/SDXC, up to 128 GB, FAT32 and exFAT**. The microSD enters from the cartridge's side. This establishes a historical specification, not a tested matrix of brands, allocation units or counterfeit-card behavior. Keep console SD and cartridge microSD clearly distinguished.

<a id="22313"></a>
## [22313] Battery Information

**Unknown:** no verified internal battery inventory or retention-cell replacement specification was established. Do not apply the I/II rechargeable-cell guidance, Junior CR1220 guidance or original-DE CR1025 holder instructions to Redux. Preserve external data before opening any collector unit.

<a id="22314"></a>
## [22314] Power Consumption

**Unknown:** no controlled cartridge-only current measurements with console model, supply voltage and operating state were located. A statement about a different EZ-FLASH product or whole-console battery life cannot supply this value.

<a id="22315"></a>
## [22315] Real-Time Clock

A dedicated Redux cartridge RTC is **Unknown**. The host 3DS clock and game time-dependent behavior are not evidence of an onboard cartridge RTC. No GBA RTC patch or coin-cell procedure is prescribed for this product.

<a id="22316"></a>
## [22316] Firmware History

The manufacturer advertised upgradability, but a complete low-level firmware/revision history was not recovered. The preserved Launcher 1.0 listing is not enough to call it the final firmware or to infer safe downgrade paths. [Software directory](../../Docs/Firmware.md).

<a id="22317"></a>
## [22317] Kernel History

The actual archived download page labels **Launcher 1.0** under Redux in its LEGACY section. Here, launcher refers to historical console-side software, not an Omega-style GBA menu binary. The original release day and complete update history remain Unverified; archive capture date is recorded separately.

<a id="22318"></a>
## [22318] Official Downloads

Use the [manufacturer's download directory](https://www.ezflash.cn/download/) and the [actual archived listing](http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/) as provenance references. This hardware-history review did not retrieve or execute the launcher payload. No mirrored binary or claimed universal replacement is supplied.

<a id="22319"></a>
## [22319] Required Software

Historical operation depended on product-specific console software and host-version prerequisites. Those operational security-bypass procedures are outside this entry. For documentation and preservation, an ordinary reader can copy the existing console SD and cartridge microSD without modifying their contents.

<a id="22320"></a>
## [22320] Initial Setup

For an existing collector unit, photograph the exterior, record console/software versions and preserve both removable cards before making changes. Keep a working historical setup intact during identification. This reference does not provide operational launcher setup or assert compatibility with a newly updated console.

<a id="22321"></a>
## [22321] Firmware Installation

Installation procedures were not evaluated or validated in this hardware-history review. The product's upgradability claim is not evidence that an arbitrary update, renamed binary or another EZ-FLASH model's updater is appropriate. Preserve the existing setup and its provenance.

<a id="22322"></a>
## [22322] Firmware Recovery

**Unverified:** no authenticated universal recovery or downgrade procedure was established. Instructions for Omega recovery, Junior updates or Vi hardware IDs are not Redux recovery instructions. A kernel filename copied from a different family cannot repair an unidentified Redux.

<a id="22323"></a>
## [22323] Directory Structure

There are two storage contexts: the console's SD and the cartridge's microSD. Exact per-version file layout was not validated here. Back up both as separate, labeled copies; do not transplant an Omega `SAVER/IMGS/CHEAT` tree or assume the two cards are interchangeable.

<a id="22324"></a>
## [22324] Installing Games

Operational game installation is not covered in this historical hardware entry. The advertised multi-program feature does not establish compatibility with every file, region or host version. Keep user-owned source files and existing card contents separate from any experimental working copy.

<a id="22325"></a>
## [22325] Launching Games

The manufacturer advertised multi-program selection, but current operation and title compatibility were not independently tested by this guide. A preserved menu photograph or a review's success on one historical console is not a universal launch guarantee.

<a id="22326"></a>
## [22326] Save Management

Later product descriptions/reviews claim direct microSD saving. The exact active-save implementation, flush timing and per-version backup behavior were not independently established. Finish visible saving, power off normally and preserve both cards before copying or replacing any data; do not import Omega's two-to-three-second minimum as a Redux specification.

<a id="22327"></a>
## [22327] Save File Formats

**Unknown:** no verified Redux-specific raw-save layout, size rule or cross-tool conversion procedure was established. Copying a file extension does not make another flashcart's save format compatible. Preserve original bytes, related files and console/card context.

<a id="22328"></a>
## [22328] Save Backup and Restoration

Make dated full copies of both the console SD and cartridge microSD, recording which copy came from which device. Compare copied bytes or hashes and keep originals intact. Restoration/interchangeability between different consoles, launcher versions or save containers remains Unverified; this guide does not prescribe conversion or decryption.

<a id="22329"></a>
## [22329] Cheat Support

No sufficiently verified stock cheat engine or accepted code format was established. A later independent review reports a lack of notable cheat features, but that is not a complete software inventory. GBA `.cht`, DS `usrcheat.dat` and another 3DS product's code format are not automatically interchangeable.

<a id="22330"></a>
## [22330] Theme Support

**Unknown:** no verified user theme format or stock theme-installation workflow was recovered. Similar branding and a game-selection interface do not make Omega, DS Style or Simple themes compatible.

<a id="22331"></a>
## [22331] Thumbnail Support

**Unknown:** no verified user-supplied thumbnail directory or pixel format was established. Stock Omega's header-code bitmap lookup is specific to that software and is not Redux documentation.

<a id="22332"></a>
## [22332] Save State Support

No verified Redux stock save-state implementation was established. Ordinary in-game saves and whole-system backups are different concepts. Do not infer save states from a DS loader's RTS feature or a GBA emulator's state menu.

<a id="22333"></a>
## [22333] Soft Reset Support

A cartridge-specific soft-reset workflow was not independently qualified. Host HOME-menu behavior, relaunch and a flashcart's reset patch are separate mechanisms. No V/Vi, Parallel or Omega button combination is prescribed here.

<a id="22334"></a>
## [22334] Sleep Mode Support

The 3DS host has its own lid/sleep behavior, but Redux-specific compatibility across games and historical software versions was not tested by this guide. The Parallel suspend defect and GBA addon sleep feature are different cases.

<a id="22335"></a>
## [22335] Rumble Support

No built-in Redux rumble hardware or verified rumble feature was established. The 3in1 expansion and original Omega DE motor are separate products; their capabilities do not transfer to Redux.

<a id="22336"></a>
## [22336] Link and Multiplayer Compatibility

No complete title-by-title local or online multiplayer matrix was recovered. Historical host/software restrictions matter, and availability of a game list does not establish network compatibility. Redux has no GB/GBA cable interface; native cable advice for Junior or GBA carts is Not Applicable.

<a id="22337"></a>
## [22337] Emulation Support

A built-in emulator inventory was not established. Generic homebrew compatibility is not proof that every emulator or guest system runs. Satoru is a GBA program and is not a Redux kernel or native 3DS build.

<a id="22338"></a>
## [22338] Homebrew Compatibility

The manufacturer advertised homebrew compatibility. The [2020 independent review](https://www.beyondconsoles.tk/2020/03/ez-flash-redux-review-ezflashcn.html) reports mixed program-level results rather than universal success. Its observations belong to that setup and date; this guide did not repeat them.

<a id="22339"></a>
## [22339] Additional Features

The distinctive side-loading card slot and historical multi-program selection are documented product features. Redux is not a DS Slot-2 RAM expansion, GBA game pack or rumble pack. Console-software bypass features are not developed or explained by this hardware reference.

<a id="22340"></a>
## [22340] Known Issues

Historical sources give different host-version headlines, and publication, review and retail dates are often conflated. The [March 2017 review](https://hackinformer.com/review-ez-flash-redux-3ds/) and [2020 review](https://www.beyondconsoles.tk/2020/03/ez-flash-redux-review-ezflashcn.html) are dated independent observations. Later support should not be inferred from a retained legacy download link.

<a id="22341"></a>
## [22341] Limitations

Major evidence gaps remain: complete PCB/BOM and revision inventory, physical save architecture, measured current, exact first sale, complete software chronology, recovery and present-day compatibility. This is a historical identification reference, not a current purchase or installation recommendation.

<a id="22342"></a>
## [22342] Troubleshooting

Start with non-destructive identification: confirm the full model, inspect card contacts and seating with power off, preserve both cards and record the existing host/software state. A change of console software can be a compatibility change; do not diagnose it as a battery fault without evidence. Security-bypass troubleshooting is outside this entry.

<a id="22343"></a>
## [22343] Hardware Repairs

No authoritative Redux schematic, validated replacement BOM or component-level repair procedure was located. Keep close photographs of the actual unit and avoid substituting a visually similar part from another model. [General hardware diagnosis](../../Troubleshooting/README.md#1202) applies only to its non-destructive observations.

<a id="22344"></a>
## [22344] Frequently Asked Questions

**Is Redux a Vi or Parallel revision?** No; it is the separately named historical 3DS product. **Does the archive date prove release day?** No; publication, capture and sale are different events. **Can I use Omega firmware?** No documented compatibility supports that substitution. **Is every current 3DS supported?** That was not established.

<a id="22345"></a>
## [22345] Related Guides

[Model directory](../README.md), [comparison charts](../../Docs/Comparisons.md), [Redux exterior and packaging references](../../Resources/Images/Source_Index.md#16800), [evidence definitions](../../Resources/README.md#1501), [research status](../../RESEARCH_STATUS.md). The four original manufacturer photographs show the front, back and packaging; they expose no PCB or complete component inventory. GBA/DS workflows elsewhere retain their own exact-model scope.

<a id="22346"></a>
## [22346] Sources

Primary: [actual manufacturer product capture, November 8, 2016](http://web.archive.org/web/20161108230353id_/http://www.ezflash.cn:80/product/ez-flash-redux/) and [actual manufacturer download capture, June 2, 2026](http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/). Secondary: [GBAtemp historical product wiki](https://wiki.gbatemp.net/wiki/EZ-Flash_Redux), [March 2017 independent review](https://hackinformer.com/review-ez-flash-redux-3ds/) and [March 2020 independent review](https://www.beyondconsoles.tk/2020/03/ez-flash-redux-review-ezflashcn.html). [Claim records](../../Resources/Research/Claims/community_and_visuals.json) distinguish inspected evidence and remaining limits.

The review publishers' metadata identifies Hackinformer on March 6, 2017 and Tcm0 on March 29, 2020; Beyond Consoles also records a later October 2025 update. These are article dates, not cartridge manufacture or first-sale dates. Their [eleven manufacturer/review image records](../../Resources/Research/Claims/redux_image_candidates.json) retain authorship where known, dimensions, fingerprints and access limits. Unknown image rights keep the photographs as source links.

<a id="22347"></a>
## [22347] Last Verified Date

**2026-12-29.** Actual archived product HTML, publication metadata, four manufacturer exterior views and seven review hardware/reference images were inspected. The review pass covered physical identification and packaging; it did not analyze operational security-bypass material. This is documentary verification, not physical cartridge testing, launcher validation or a completion claim.
