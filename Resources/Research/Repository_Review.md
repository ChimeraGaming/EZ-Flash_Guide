<a id="1602"></a>
# [1602] Repository review

[Return to Index](../../README.md) | [Previous Section](../../CHANGELOG.md) | [Next Section](Coverage.md)

Applicable models: all. Reviewed 2026-12-29.

The baseline is commit `02446fd` (2026-12-22). The project began on 2025-06-06 as a community consolidation of scattered technical documentation. Its useful purpose and attribution are retained. That baseline had no MkDocs configuration, deployment workflow, local image files, or main portfolio source. The separate public website describes itself as a testing site. This revision changes this repository only.

All 46 tracked files, including each Markdown page, the custom license, `.github/Current_URLS.md`, and both issue templates were reviewed across the model and topic audits. Relevant history includes the original 2025-06 documentation, the 2025-07 directory refresh, `38e900c` readability cleanup, and the August 2026 firmware expansions (`f05b7e1`, `b120b66`, `b52ac55`, `fc40da2`, `9bf1366`, `4de9978`, `30eb406`). Filename dates are not treated as release evidence.

<a id="1603"></a>
## [1603] Issues and discussions

The GitHub API returned 14 issue records and one pull request, #10, on the first collection page (no second page was necessary). Every available comment thread was reviewed. Closed status is not proof that a diagnosis or repair was confirmed.

| Record | Finding carried into the guide |
| --- | --- |
| [#2](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/2) | Undetected DE cartridge; no confirmed repair. Remove the unsupported "NAND reset" trick. |
| [#3](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/3) | Original Omega logo failure; owner returned it. Oscillator fault was inferred from photographs, not measured or repaired. |
| [#4](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/4) | Preserve daid's Junior research and nitro2k01's SGB enabler with author credit. |
| [#6](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/6) | Historical refresh announcement. |
| [#7](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/7) | Emulator save allocation exhaustion; distinguish Goomba state storage from SD capacity. |
| [#8](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/8) | Link cable reports require native versus emulated distinction and correct cable. |
| [#9](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/9) | Correct Omega/DE save timing, FRAM, CR1025 battery, false double-save rule, and theme claims. Corroborate with manuals/source. |
| [#10](https://github.com/ChimeraGaming/EZ-Flash_Guide/pull/10) | File sorting contribution; retain FATSort attribution and precautions. |
| [#11](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/11) | Native GB/GBC versus GBA emulation explanation. Opinions about product quality are not technical evidence. |
| [#12](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/12) | White screens differed between consoles; no established cause. Filename punctuation is not a proven general defect. |
| [#13](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/13) | Jagoomba palette persistence report; identify emulator/version before blaming cart hardware. |
| [#14](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/14) | Conditional cheat conversion remains unresolved. A master code does not make every conversion valid. |
| [#15](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/15) | DE B linkage report later attributed by its author to damaged FRAM; no universal R4 incompatibility conclusion. |
| [#16](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/16) | DE B oscillator type/orientation never established. Do not prescribe 24.545 MHz or 50 MHz replacements from this report. |
| [#17](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/17) | DE-family sleep report using K1.02/FW3; original DE versus DE B identification is ambiguous. Community report, not a universal fault. |

The public discussion listing was retrieved directly after the search service failed. Both listed discussions were read: [#1 welcome](https://github.com/ChimeraGaming/EZ-Flash_Guide/discussions/1) and [#5 GB/GBC thumbnail help](https://github.com/ChimeraGaming/EZ-Flash_Guide/discussions/5). The latter records wrapper/header experiments and one reported successful GB example, not universal raw GB/GBC thumbnail support. No messages or issue comments were posted.

<a id="1604"></a>
## [1604] Corrections and preservation

| Existing claim | Correction |
| --- | --- |
| MIT badge and unrestricted remix permission | The repository has a custom restrictive license. Removed contradictory README licensing text; license unchanged. |
| Eleven models | Count actual separately documented products, list variants, and exclude compatibility landing pages. |
| Air runs DS games; Parallel is dual-slot | Air is GBA Slot-2; Parallel is DS Slot-1. |
| All cards need FAT32/64 KB clusters | Formatting depends on model and kernel; Omega-family exFAT is documented, Junior FW6 has a separate cluster bug. |
| Original Omega flushes only at reboot | It writes during play; allow the documented delay before power-off. |
| DE Rev B must save twice | Unsupported. FRAM capacity does not establish a revision-specific double-save rule. |
| Junior battery only runs RTC | It also retains pending save data. |
| `.skn`/`THEMES` is stock Omega DE functionality | Custom kernels are distinct software; stock instructions cannot borrow their file layouts. |
| Any missing logo proves oscillator failure | Symptoms do not identify a component. No successful repair was documented in the cited issue. |
| BMP thumbnail is 24-bit; FAQ says `.bps` | Stock loader uses a specific 16-bit BMP layout; `.bps` is a patch format. |

Old URLs remain in place. Original files are in the [baseline archive](../Archive/README.md); technical claims removed from active instructions remain available for historical review. Existing remotely hosted image references are preserved without asserting ownership or confirmed component identification.

Sources: linked issue threads, local Git history, [public guide](https://chimeragaming.github.io/ez-flash/), [source repository](https://github.com/ChimeraGaming/EZ-Flash_Guide). Related: [evidence rules](../README.md), [coverage](Coverage.md).
