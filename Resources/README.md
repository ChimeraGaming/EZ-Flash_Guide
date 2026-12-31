<a id="1500"></a>
# [1500] Sources and resources

[Return to Index](../README.md) | [Previous Section](../Docs/Glossary.md) | [Next Section](../CHANGELOG.md)

Applicable models: all. Reviewed 2026-12-30. Related: [complete section index](Section_Index.md), [community projects](Community/README.md), [photographs and visual references](Images/README.md), [coverage checklist](Research/Coverage.md), [validation](Research/Validation.md).

<a id="1501"></a>
## [1501] Evidence classifications

| Classification | What it means here |
| --- | --- |
| Officially Documented | Manufacturer documentation, or the original developer documenting their own software. Developer authority over a community project does not make it manufacturer firmware. |
| Independently Verified | Cited independent testing with a described method/result. This guide performed no hardware tests. |
| Community Reported | A user observation without sufficient corroboration to establish a universal cause or defect. |
| Unverified | A claim, release label, compatibility question, or procedure lacks sufficient reliable confirmation. |
| Unknown | The reviewed sources did not establish the information. |
| Not Applicable | The category does not apply to that design, with an explanation where needed. |

“Unsupported” is a capability conclusion, not a synonym for Unknown. “No source located” does not prove a feature never existed. An indexed excerpt can support the text it exposes, but does not mean the complete manual or binary was retrieved. A closed issue is not proof of repair.

Every verification statement retains its method and limits. A static byte comparison, source reading or photograph inspection is distinct from a working-cartridge test. Hardware results are attributed to the person who performed them; this guide's research did not flash, measure or physically test cartridges.

<a id="1502"></a>
## [1502] Manufacturer and original-developer sources

| Resource | Scope / use |
| --- | --- |
| [EZ-FLASH manufacturer downloads](https://www.ezflash.cn/download/) | All seven product tabs read in the ordinary browser on December 30, 2026; automated request failures remain separately recorded. |
| [Chinese manufacturer site](https://cn.ezflash.cn/) / [its linked public download folders](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679) | Chinese and historical package listings; public folder observations are distinct from retrieved package bytes and original release dates. |
| [Current manufacturer source organization](https://github.com/ezflash-team) | Move announced by manufacturer representative EZ-Flash2 on December 14, 2025; seven product repositories found in this audit. |
| [Omega source, current organization](https://github.com/ezflash-team/omega-kernel) / [historical origin](https://github.com/ez-flash/omega-kernel) | Original GBA loader code, build instructions, save-size mapping and thumbnail lookup. |
| [Original DE source, current organization](https://github.com/ezflash-team/omega-de-kernel) / [historical origin](https://github.com/ez-flash/omega-de-kernel) | Original DE code and programming document; distinct from the separate blue DE B repository. |
| [Air source](https://github.com/ezflash-team/ezairkernel) | Official Air kernel and included firmware data; source commit and actual package equivalence are checked separately. |
| [Separate blue DE B source](https://github.com/ezflash-team/ezbluekernel) | Product-specific BLUE source; not original-DE Rev B software. |
| [Junior source](https://github.com/ezflash-team/ezgbkernel) | Official public 1.06 source published in December 2026; does not by itself establish equivalence to every distributed kernel or FPGA update. |
| [III clients](https://github.com/ezflash-team/ez3manage) / [III PDA](https://github.com/ezflash-team/ez3pda) | Current organization preserves forks of the old manufacturer source; unchanged historical files do not establish a new III release. |
| [Original DE manual](https://www.ezflash.cn/omegade-en.pdf) | Full archived 14-page manual retrieved during the deeper audit; FRAM/RTC battery roles, modes, storage, controls and update flow. |
| [Parallel manual](https://www.ezflash.cn/zip/EZP_E.pdf) | DS-mode operation and correct root files. |
| [Air manual](https://www.ezflash.cn/air.pdf) | Full archived 8-page manual retrieved; Air-specific operating modes, storage, retention and update behavior. |
| [Original Omega recovery document](https://www.ezflash.cn/zip/recovery-en.pdf) | Product-specific recovery; not a universal unbrick guide. |
| [Daid Junior research](https://github.com/daid/ezflashjr) | Independent low-level hardware/software research and historical versions. |
| [Lukesau ezgb](https://github.com/lukesau/ezgb) | Current community Junior code, release documentation and reproduced FW6 issues. |
| [nitro2k01 SGB enabler](https://blog.gg8.se/wordpress/2021/08/19/nitro2k01s-sgb-enabler-for-ez-flash-jr/) | Original 2021 article and author's release. |

The manufacturer is `ezflash.cn`. `ezflashomega.com` is treated as a retailer/distributor source and reproduction of download/manual information, not silently relabeled as the manufacturer. Where its release label cannot be corroborated, that limit is explicit. Identified download targets are linked to the original host; archives are not mirrored.

The [manufacturer representative's account-move announcement](https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/) establishes the `ezflash-team` organization's provenance. Earlier findings based only on the old `ez-flash` account's four repositories were incomplete. Existing commit-pinned historical citations remain useful; a moved or newly published repository is not automatically a new binary release. The claim ledgers record exact files, commits, archive captures and comparisons.

<a id="1503"></a>
## [1503] Independent and historical research

Each [model page](../Models/README.md) links the exact reviews, hardware photographs, original announcements, wiki revisions, and technical threads used for that product. Important historical research includes [GBASP's I/II/III history](https://gbasp.ru/ezflashhistory1-en.html), [GBASP I/II usage](https://gbasp.ru/ezflash1-en.html), contemporaneous GBAtemp reviews, preserved original product descriptions, and [IV-family research](https://github.com/pejal-git/ez4-kernel). Historical secondary sources are labeled as such.

[GBATEK](https://problemkaputt.de/gbatek.htm) and [Pan Docs](https://gbdev.io/pandocs/) explain host-console protocols. They do not establish a particular flashcart's chip inventory. [Internet Archive](https://web.archive.org/) is a way to locate dated official material; an archive search URL alone is not a recovered announcement.

Repository [issues and discussions were reviewed](Research/Repository_Review.md#1603). Reports are attributed to their original authors and retain uncertainty. [Community project profiles](Community/README.md) record original repositories, exact target hardware, release observations and testing limits.

<a id="1504"></a>
## [1504] Research records and reproducibility

- [Model coverage](Research/Coverage.md): every required category, remaining evidence flags and research gaps.
- [Photographs and visual references](Images/README.md): inspected hardware views, revision limits, original sources and per-image attribution.
- [Claim-schema audit](Research/evidence_validation.json): required fields, standard classifications, unique IDs, dates and index-only access records; a structure check rather than source or hardware certification.
- [Research status](../RESEARCH_STATUS.md): ongoing audit and the evidence needed to close research gaps.
- [Repository audit](Research/Repository_Review.md): original purpose, history, issues/discussions and corrected claims.
- [Validation report](Research/Validation.md): link, anchor, schema, build and visual checks, with limitations.
- [External link results](Research/External_Links.json): request results and blocked/unknown endpoints, not technical verification scores.
- [Machine validation results](Research/validation.json): structural errors and counts from the local checker.
- [Documentary research report](Research/Completion_Report.md): current scope, corrections and outstanding gaps; not a completion certificate.
- [Original guide archive](Archive/README.md): baseline source and image references, including known errors.
- [Data records](Data/legacy.json): model summaries used by generated charts; companion modern and DS/GB JSON files use the same fields.
- [Recorded package index](../Docs/Firmware_Packages.md): exact source addresses, archive/member distinctions, fingerprints and inspection limits.
- [Official listing audit](Research/Claims/official_download_listings.json): dated English product tabs and Chinese public folders, without temporary download tokens.

Last-reviewed dates refer to the documentation review, not hardware testing, binary validation, or a guarantee that a remote file will remain available. Check current release notes before performing an update.

<a id="1506"></a>
## [1506] Support sites and their scope

Start with the identified model and exact installed versions. Use each source for the information it actually establishes; a forum reply, current web label and inspected package can disagree.

| Site | Useful scope | Qualification |
| --- | --- | --- |
| [English manufacturer](https://www.ezflash.cn/download/) | Official manuals, current product packages and retained legacy releases | All seven download tabs read December 30; distinguish displayed labels from actual member fingerprints. |
| [Chinese manufacturer](https://cn.ezflash.cn/) | Original-language product information and its linked public download folders | Folder metadata is not a first-release date; cloud listings were read separately from package inspection. |
| [Official source organization](https://github.com/ezflash-team) | Product-specific code, documentation and public issue reports | A source commit is not automatically equivalent to a distributed kernel or low-level firmware. |
| [EZFlashOmega retailer](https://www.ezflashomega.com/pages/Downloads.html) | Reproduced setup/manual information and original-host download links | Retailer/distributor rather than manufacturer; its original-DE checksum text is stale beside the current link. |
| [Manufacturer-linked GBAtemp forum](https://gbatemp.net/forums/nintendo-gba.339/) and [representative example](https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/) | The English maker homepage's actual FORUM link opens the Nintendo GBA community forum; original authors and manufacturer representatives also post there | Route verified December 30. Identify the author and exact test; a linked community forum does not make every reply an official instruction or repair qualification. |
| [Preserved Sosuke support discussion](http://web.archive.org/web/20071012222353/http://ezflash.sosuke.com/about13-0-asc-15.html) | Historical EZ-Flash release and support discussion, including earlier III chronology | The exact archived thread/capture establishes its surviving text; a named file is separate from an acquired original payload. This is a historical reference, not a current support promise. |
| [r/EzFlash](https://www.reddit.com/r/EzFlash/) and [r/flashcarts](https://www.reddit.com/r/flashcarts/) | Community projects, photographs and symptom reports | Keep post/comment dates, versions and original image context; similar reports do not prove one cause. |
| [Flashcarts guides](https://www.flashcarts.net/) | Community setup and storage references | The inspected BLUE source-availability assertion is outdated; corroborate release-sensitive claims. |
| [Flashcart archive](https://archive.flashcarts.net/EZ-Flash/) | Preserved historical kernels and file organization | Curator labels do not establish every physical board family or updater prerequisite. |
| [GBASP encyclopedia](https://gbasp.ru/) | Detailed independent historical reviews and hardware/menu photographs | Preserve translation, pictured revision, software version and per-image rights qualifications. |

For an unresolved symptom, record the cartridge/revision, console, kernel and firmware, storage filesystem/allocation size, exact message and steps that reproduce it. Preserve saves and the existing working installation before following update or repair advice. The [model pages](../Models/README.md), [firmware directory](../Docs/Firmware.md), [community profiles](Community/README.md) and [research logs](../RESEARCH_STATUS.md) link the specific sources behind this guide.
