<a id="40970"></a>
# [40970] Hardware inventory and classification audit

[Hardware catalog](README.md) | [Revision entries](Revisions/README.md) | [Accessory entries](Accessories/README.md) | [Research gaps](Research_Gaps.md)

Inventory checkpoint: **2026-12-30**. The catalog distinguishes parent products, hardware and PCB distinctions, capacity options, observed component substitutions, marketed bundles and accessories. It is a documented inventory with open questions, not a complete manufacturer production register.

Contents:

- [40971] [What is counted](#40971)
- [40972] [Nineteen parent products](#40972)
- [40973] [Typed entries and revision limits](#40973)
- [40974] [Additional accessories](#40974)
- [40975] [Photograph provenance and reuse](#40975)
- [40976] [Dates and platform relationships](#40976)
- [40977] [Candidates and unresolved identities](#40977)
- [40978] [Reproducing the checks](#40978)
- [40979] [What the audit does not establish](#40979)

<a id="40971"></a>
## [40971] What is counted

The four [family catalog inputs](Data.md) describe **19 parent products**, including the **3in1 expansion accessory**, plus **nine additional accessory entries**. The 19 should not be called 19 standalone storage cartridges. The 42 child entries are typed classifications, not 42 electrically distinct revisions.

| Recorded set | Checkpoint count | Meaning |
| --- | --- | --- |
| Parent products | 19 | Eighteen cartridge families and one separately cataloged 3in1 expansion |
| Typed child entries | 42 | Overlapping hardware, PCB, capacity, component and marketed distinctions |
| Additional accessories | 9 | Three USB writers, three EZPASS identities and three shell/cover groups |
| Original source-image records | 218 | Existing photograph, screenshot, manual-figure and unresolved-image records |
| Local original-photo records | 38 | Original 20 plus 18 permission-recorded catalog additions |
| Consolidated image-registry entries | 256 | Source records plus local records; some describe the same photograph |
| Package acquisition observations | 99 | Three historical package/documentation ledgers; neither unique releases nor installable kernels |

The [central database](../Resources/Data/hardware.json) preserves the existing technical family summaries. A child can be both a capacity option and a known hardware presentation; those classifications can refer to one physical unit. Counts must not be added together as a production total.

<a id="40972"></a>
## [40972] Nineteen parent products

The year column retains the source's date scope. Detailed pages distinguish announcement, publication, reported receipt, archive bound and actual first sale.

| Parent reference | Date scope | Product relationship and platform limits |
| --- | --- | --- |
| [EZ-Flash I](../Models/GBA/2002_EZ-Flash_I.md) | 2002 availability evidence | Fixed-storage GBA cartridge and external USB writer; DS/DS Lite GBA mode is a host relationship |
| [EZ-Flash II](../Models/GBA/2003_EZ-Flash_II.md) | 2003 announcement | GBA family; PowerStar remains within II, with documented hardware distinctions |
| [EZ-Flash III](../Models/GBA/2005_EZ-Flash_III.md) | 2004 announcement | GBA cartridge with NAND library and USB writer; historical DS loading is conditional |
| [EZ-Flash IV](../Models/GBA/2005_EZ-Flash_IV.md) | 2006 announcement | Full-size miniSD and later native-microSD hardware; separate from short Lite products |
| [IV Lite](../Models/GBA/2006_EZ-Flash_IV_Lite.md) | June 2006; attributed receipt bound | Standard short DS Lite-sized design; electrical GBA operation does not prove other-shell fit |
| [IV Lite Compact](../Models/GBA/2006_EZ-Flash_IV_Lite_Compact.md) | August 2006 announcement | DS-oriented Slot-2 product; documented stock loader rejects ordinary GBA games |
| [IV Lite Deluxe](../Models/GBA/2006_EZ-Flash_IV_Lite_Deluxe.md) | August 2006 announcement | Larger execution/NOR capacities; five-color bundle is a sales distinction |
| [EZ-Flash V](../Models/GBA_NDS/2006_EZ-Flash_V.md) | December 2006 announcement | DS Slot-1; NYE and Bundle Edition do not make it a native GBA cartridge |
| [3in1 Expansion Pack](../Models/GBA_NDS/2007_EZ-Flash_3in1.md) | February 2007 announcement | Parent product classified as an accessory; separate Slot-1 manager and physical fit matter |
| [EZ-Flash V Plus](../Models/GBA_NDS/2008_EZ-Flash_V_Plus.md) | Early June 2008 maker account | DS Slot-1/SDHC product; package editions are not three demonstrated PCBs |
| [EZ-Flash Vi](../Models/GBA_NDS/2009_EZ-Flash_Vi.md) | Listed by December 2008 | DS software; later-host operation depends on the documented hardware/firmware environment |
| [Redux](../Models/3DS/2016_EZ-Flash_Redux.md) | November 2016 product publication | Historical 3DS-format identity; software-dependent compatibility remains conditional |
| [Reform](../Models/GBA/2017_EZ-Flash_Reform.md) | October 2017 announcement | Separate smaller GBA design with interchangeable shell height and socketed cell |
| [Omega](../Models/GBA/2018_EZ-Flash_Omega.md) | March 2018 product publication | GBA product; alternate covers/colors do not identify hardware revisions |
| [Junior](../Models/GB/2019_EZ-Flash_Junior.md) | December 2019 announcement | Native GB/GBC; GBA/SP use backward-compatible GB/GBC mode, not native GBA software |
| [Original Omega DE](../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md) | January 2021 publication/announcement | Original Rev.A/LX9 and Rev.B/LX16; operating Mode A/B is a different distinction |
| [Air](../Models/GBA/2025_EZ-Flash_Air.md) | July 2025 product publication | Separate GBA product; optional shell colors do not establish an Air B model |
| [Omega DE B / BLUE](../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md) | May 2026 product publication | Separate EZODE-B product/updater; not original-DE Rev.B or an arbitrary blue PCB |
| [Parallel](../Models/All_DS/2023_EZ-Flash_Parallel.md) | 2024 reported availability | Native DS software; DSi/3DS hosts do not turn it into native DSi/3DS software |

The retained III, IV, Vi and Parallel filenames are stable public paths, not independent release-date evidence.

<a id="40973"></a>
## [40973] Typed entries and revision limits

| Type in the catalog | Entries | Qualification |
| --- | --- | --- |
| Hardware revision | 12 | Includes source-documented hardware distinctions and compatibility IDs with explicit mapping limits |
| PCB revision/designation | 5 | A photographed/reported code is not a complete fitted-parts or manufacturing chronology |
| Capacity variant | 12 | Memory capacity can overlap another hardware entry; bits, bytes and execution versus library memory remain distinct |
| Marketed variant | 9 | Packaging, edition or bundle distinctions do not automatically change electronics |
| Component variant | 4 | Junior memory substitutions are source/sample-specific, not a complete factory revision count |

Examples of useful separate entries include I Classic/Transparent software targets, the maker-described first/second PowerStar reverse-chip layouts, full-size IV miniSD/microSD, original-DE LX9/LX16, and revision-aware 3in1/Vi distinctions. A single visible board code, shell color or firmware version alone does not justify another electrical generation.

The database leaves `complete_revision_count` null. Zero separately cataloged child entries does not establish that a product had only one revision. Capacity, firmware and operating-mode numbers must not be relabeled as PCB revision numbers.

<a id="40974"></a>
## [40974] Additional accessories

| Accessory group | Entries | Evidence and scope |
| --- | --- | --- |
| [EZ-Writer, EZ-Writer2, EZ-Writer3](Accessories/README.md) | 3 | Physical USB writer identities; matching drivers/modes and cartridge targets remain qualified |
| [EZPASS, EZPASS2, EZPASS3](Accessories/README.md) | 3 | Historical physical identities; bundle and standalone appearances remain distinct |
| [Omega height covers, Omega colored covers, Air optional colored shells](Accessories/README.md) | 3 | Grouped cover/accessory examples; not a complete official color/SKU or cross-model fit register |

The USB EZ-Writer2 for III is not the early II-only EZ2Writer PC application. The writer's “3 in 1” driver terminology is unrelated to the later 3in1 expansion. A third-party Flash Advance parallel-port linker in a comparison photograph is not another EZ-Writer revision. Original USB A-B cabling or an ordinary storage adapter does not establish a separately named EZ-Flash product.

<a id="40975"></a>
## [40975] Photograph provenance and reuse

The 18 catalog additions were independently viewed for the visible subject and caption limits. Together with the original 20, the 38 local records retain original files, source URLs, dimensions, hashes, attribution and publisher conditions. Most are **GBASP-published community/reference photographs**. The BLUE front is a manufacturer-origin product image distributed with the Flashcarts Wiki's published CC BY-NC-SA 4.0 work; its wiki publishing channel is not classified as manufacturer publication. Individual photographer identity remains Unknown where the source does not establish it.

GBASP's stated condition permits noncommercial photograph use with an active link to the source page. The [Flashcarts Wiki disclosure](https://www.flashcarts.net/license.html) licenses its work under CC BY-NC-SA 4.0; its BLUE asset has no separately stated image exclusion. These recorded conditions do not transfer this guide's text license to the photographs or independently establish a complete chain of title. Manufacturer/manual/reviewer imagery without a recorded applicable grant remains source-linked. [Image credits and registry](Image_Credits.md).

All 28 parent-product and additional-accessory cards now have a selected image. Comparison compositions remain comparisons: the Reform picture also contains two IV cartridges, and the V Plus, Vi and Redux card details come from identified collection photographs. The EZPASS2 unit is identified by its owner as PassMe2-class; its generic front label alone does not establish every adapter's version. Writer2 and Writer3 share a clearly marked **III-kit writer family-context photograph; exact type unverified**. Its underside/type marking is absent, so the photograph is not represented as two exact-generation specimens. A proven 768 Mbit II board photograph and an independently type-labelled Writer3 portrait remain unresolved.

The separately requested **local reference preview** replaces the two shared card views with distinct, unchanged source photographs: **LEG-IMG-DSDB-1242**, attributed by the DSDatabase reviewer to Writer II, and **LEG-IMG-OPIUM-WRITER**, a III-era writer-family view from Opium’s GBAtemp review. The former lacks readable factory type/underside proof; the latter does not identify Writer3. Both keep unknown reuse permission and source credits visible. These two local preview copies are outside the 38 permission-recorded originals and do not create additional licensed assets or confirmed hardware generations. The normal canonical build keeps its permission-recorded defaults. [Follow-up scope](../Resources/Research/Community_and_Visual_Research_Log.md#16755).

Navigation thumbnail files retain the full aspect ratio. Explicitly labelled browser detail views focus on a selected product in a collection photograph, while galleries and enlargement retain the full unchanged original. Thumbnail hashes/dimensions are separate from original-file identities. The existing [20-photo companion](../Resources/Images/Photo_Companion.md) remains a separate artifact rather than silently acquiring the catalog additions.

<a id="40976"></a>
## [40976] Dates and platform relationships

An announcement, displayed page date, metadata publication, archive capture and owner receipt establish different bounds. The timeline retains those labels. A month-start key explicitly used for sorting, such as V Plus's June 2008 key, is not an authenticated first-sale day. Unknown accessory dates remain Unknown rather than inheriting a parent launch day.

Native software and compatible hosts are separate fields. Junior's GBA/SP use is backward compatibility. GBA cartridges in DS/DS Lite use Slot-2 GBA mode unless a separately documented historical DS configuration applies. Parallel and Vi on later consoles remain conditional DS-mode relationships. Compact's connector shape does not restore ordinary stock GBA support. A 3in1 already holding a NOR game has different requirements from a complete storage cartridge with its own file browser.

Historical status does not establish an official discontinuation. The catalog's “Officially discontinued” filter needs a manufacturer statement; a currently listed download does not prove manufacturing, dealer stock or a production schedule. [Compatibility data](../Resources/Data/compatibility.json).

<a id="40977"></a>
## [40977] Candidates and unresolved identities

- **EZ-Mugen:** GBASP's [history, EZ-Mugen section](https://gbasp.ru/ezflashhistory2-en.html), describes an IV Lite-to-full-size-GBA adapter prototype. This is a secondary historical lead. An original maker announcement, identified prototype specimen, exact date and independently documented production status remain needed before adding a confirmed retail product or accessory. It is outside the counted inventory.
- **Advance and EZF-Advance:** the [preserved disambiguation page](../Models/GBA/2001_EZ-Flash_Advance.md) separates ambiguous listings from original I/II and the separate EZF-Advance lineage. Similar names do not establish a common manufacturer, writer or firmware.
- **Capacity leads:** advertised II 768 Mbit, retrospective III 512 Mbit and the reported unreleased 64 Mbit I design lack equivalent identified retail-board evidence. Packaging options do not establish fitted SRAM.
- **Incomplete boards:** Deluxe's specific 8 Mbit SRAM announcement conflicts with the shared manual's 4 Mbit wording; original-DE Rev.B's full paired component view remains incomplete; 3in1 codes and Vi hardware IDs lack complete per-unit memory/PCB maps.
- **Unmapped production changes:** complete I/II writer/board matrices, later full-size microSD IV chronology, Junior holder/component pairings, and all Lite-family modern-kernel transitions remain open. An observed substitution is not a universal BOM.
- **Unverified new labels:** retailer Air revision-B wording, arbitrary case colors, clones and modified owner boards do not establish additional official parent products.

The [model research-gap directory](Research_Gaps.md) and [ongoing research status](../RESEARCH_STATUS.md#1636) retain source-level limits and attempted avenues. These candidates are not declarations that hardware never existed or survives nowhere else.

<a id="40978"></a>
## [40978] Reproducing the checks

Run the independent [hardware catalog validator](../scripts/validate_hardware_catalog.py) after reviewed inputs and generated outputs settle:

```text
python scripts/validate_hardware_catalog.py
```

It writes a dated `Resources/Research/hardware_validation.json` only when invoked. `--output` selects a separate report path; `--source-only` checks inputs without claiming generated pages passed. No network requests, historical program execution, firmware writes or image edits occur.

The validator checks input coverage and enums, stable identifiers and relationships, canonical-summary preservation, generated projections, local source locators/paths, original SHA256 identities, explicit permission metadata, thumbnail sizes/hashes/aspect ratios and the generated documentation destinations. Its default thumbnail budget is 512 KiB per file and is configurable; this is a navigation budget, not an original-photo restriction.

Pillow is optional. Standard-library PNG/JPEG/GIF/WebP headers provide actual dimensions without trusting filename extensions. When Pillow is available it additionally checks decoding, frame counts and preserved ICC profile bytes. These are optional catalog checks, separate from the normal documentation build; no supported dependency-version range is inferred from one local run.

<a id="40979"></a>
## [40979] What the audit does not establish

An identifier, populated field, matching file hash or reachable source does not establish electrical behavior, historical first sale, universal compatibility or a valid recovery path. A hash identifies bytes; it is not a file-safety certificate. A recorded grant is not a legal ownership determination.

The automated checks cannot recognize hardware from pixels, prove every caption, verify remote source passages or certify browser filtering, accessibility, layout, printing or deployment. Those need separately recorded source, photograph and rendered reviews. No new physical cartridge, update, repair, current measurement or compatibility test was performed for this catalog.

[Catalog data and maintenance](Data.md) | [Original source-image references](../Resources/Images/Source_Index.md) | [Return to hardware catalog](README.md)
