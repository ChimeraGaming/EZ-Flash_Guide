<a id="1528"></a>
# [1528] DS Style Merkin's Mix (DSSMM)

[Return to Index](../../README.md#0000) | [Community Directory](README.md) | [Previous Section: DS Style](DS_Style.md) | [Next Section: Junior projects](Junior.md)

Applicable Models: exact model-specific release below. Original source, release metadata and documentation conflicts rechecked 2026-12-30.

[1529 Builds and qualification](#1529) | [1530 Setup and save compatibility](#1530) | [1531 Maintenance and evidence](#1531)

<a id="1529"></a>
## [1529] Exact builds and physical-test limits

Maintainer: **Merkin / voluptuary**. [Original repository](https://github.com/voluptuary/dssmm). The project derives from FrankieT19's DS Style, Sterophonick's SimpleLight and the corresponding EZ-FLASH source. Feature descriptions belong to DSSMM, not automatically to upstream DS Style or stock kernels.

| Exact model | Original v8.5.0 release | File | Author's qualification |
| --- | --- | --- | --- |
| Original Omega DE Rev A/B | [DE release](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0) | `ezkernelnew.bin` | Primary hardware-tested lane; labelled stable by maintainer |
| Original Omega | [Omega release](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0-omega) | `ezkernel.bin` | Experimental; not tested on physical hardware |
| Separate DE B / BLUE | [BLUE release](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0-blue) | `ezbluekernel.bin` | Experimental; updater acceptance and physical operation unverified |
| Air | [Air release](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0-air) | `ezairkernel.bin` | Experimental; software/emulator checks are not physical qualification |

The four release pages were first published on **2026-12-10**, but their currently listed kernel assets were created on **December 23**. A tag's publication day is not the date or identity of every later asset on that page. [Exact asset metadata](../Research/Claims/dssmm_packages.json) records filenames, sizes, creation/update times and GitHub-published fingerprints; these payloads were not downloaded or independently hashed in this pass.

An available Air/BLUE port is not evidence of a safe, tested installation. The source explicitly leaves boot, saves, plugins and NOR timing physically unverified on those builds. Other hardware-family ports in the repository are separate and outside this EZ-FLASH directory's compatibility claims.

<a id="1530"></a>
## [1530] Setup, artwork and save compatibility

Use the exact model's **current release notes** for release status and component versions, and consult the [family-specific setup documentation](https://github.com/voluptuary/dssmm/tree/dssmm/docs/setup) for layout guidance. The December 30 source review found conflicting older text:

- The [OMEGA-family setup page](https://github.com/voluptuary/dssmm/blob/76a0c1366d457ab1fab4ec3e59062850fc386974/docs/setup/omega-family.md) still links 8.4.3.
- The [original-DE lane README](https://github.com/voluptuary/dssmm/blob/76a0c1366d457ab1fab4ec3e59062850fc386974/ezfomegade/README.md) still recommends 8.4.0 and describes MiGoomba. The current 8.5.0 release notes instead identify Satoru 1.20.
- The [Air setup page](https://github.com/voluptuary/dssmm/blob/76a0c1366d457ab1fab4ec3e59062850fc386974/docs/setup/ezflash-air.md) still says no Air release is published and third-party plugins are unsupported. The current [8.5.0 Air release](https://github.com/voluptuary/dssmm/releases/tag/v8.5.0-air) is a published prerelease and documents built-in players and extension plugins, with physical installation, saves, plugin operation and NOR behaviour still unverified.

These stale pages do not establish the composition of the current compiled payload. Keep their older examples separate from current release claims and never combine another model's supporting files. BLUE's community package does not replace its official low-level FPGA update workflow.

DSSMM documents expanded artwork handling, remembered cheat selections and different built-in emulator components. A custom renderer or emulator change can require different save/thumbnail formats. Keep normal saves, `.esv` containers and save states separately. The 8.5.0 notes explicitly warn that older emulator states are not guaranteed compatible.

The [submitted Reddit example](README.md#1517) concerns **Satoru** and links this project. Its comment names the bundled 1.20 and a planned future integration. The release notes inspected on December 29 also identify a modified **Satoru 1.20**, with a December 22 plugin refresh. The pinned [vendored-source provenance](https://github.com/voluptuary/dssmm/blob/76a0c1366d457ab1fab4ec3e59062850fc386974/third_party/satoru/UPSTREAM.md) records that refresh from pogo.gba `f134835a`. The author documents an L+R text menu and L/R display-size shortcuts. This is an attributed integration claim, not byte-level verification of an embedded emulator.

The release notes' old pogo.gba `v1.20` download reference returned HTTP 404 during the link audit. The profile therefore uses the actual vendored provenance rather than recommending that unavailable tag. The fork's separately published newer release does not establish a corresponding update inside the currently listed DSSMM kernel.

[Standalone Satoru](Satoru.md) reached 2.0 on December 28; it is a separate release from the documented DSSMM integration. **December 30 follow-up:** standalone [2.0a](Satoru.md#1581) requires Multi-Patcher 2.0a, while the inspected DSSMM v8.5.0 notes still identify modified **1.20**. The newer standalone release is not evidence that DSSMM's embedded emulator changed. Preserve the exact kernel payload, emulator container format and migration instructions before exchanging saves. The later asset dates explain why December 10's release-page timestamp cannot date its current 1.20 integration.

[DS Style Card Companion](https://github.com/voluptuary/dsscc), also by Merkin, provides matching artwork and supported save-conversion workflows. Its [v2.1.2 release](https://github.com/voluptuary/dsscc/releases/tag/v2.1.2) is dated 2026-12-20; the repository's top README is minimal, so use release notes and its included guide. Preserve original containers and do not assume a converter can repair missing progress.

The December 30 follow-up found the same current release. Its current ZIP is 19,950,317 bytes with a GitHub-published digest; it was not downloaded or independently hashed. The reviewed source at `856437fc` explicitly warns that **RTC data is not preserved between SAV and ESV**. Its Goomba converter limits an individual SRAM record to 32 KiB and builds a 64 KiB archive with a smaller record area. It can omit a recognized 48-byte MBC3 RTC trailer while importing SRAM; this does not transfer the clock metadata. These are source-format limits, not qualification of every Satoru version, mapper, save state or compiled companion payload. Keep complete originals, including RTC-bearing saves, before conversion. [Confirmation and conversion path](https://github.com/voluptuary/dsscc/blob/856437fcf6d7656627d0d2ed5b669d988be9291b/DS%20Style%20Thumbnail%20Scraper.py#L4402-L4407), [format constants and parser](https://github.com/voluptuary/dsscc/blob/856437fcf6d7656627d0d2ed5b669d988be9291b/goomba_save_converter.py).

<a id="1531"></a>
## [1531] Maintenance, revert guidance and evidence

The original README, release notes and per-model guides were read from GitHub on 2026-12-29 and rechecked on December 30. The current branch head remains `76a0c1366d457ab1fab4ec3e59062850fc386974` (December 28); the earlier recorded README blob is `9e3260b6d196e4d123bac245584a819bfc89e98a`. All four current EZ-FLASH kernel asset names, sizes, published digests and December 23 creation times still match the recorded metadata. Source and author release notes support attributed target/status and integration claims; neither a branch head nor an edited release page proves that a compiled payload matches the latest source. The author distinguishes emulator fixtures from physical tests; this guide has not independently repeated either.

For reverting, preserve the working stock package, complete custom save backup, restore copies to the stock paths and install the matching stock kernel by its documented procedure. A previously flashed internal firmware may need its own restoration instructions. Follow [save restoration](../../Docs/Save.md#0704) to avoid pending internal data overwriting an imported save. Do not extend a rollback claim to an unqualified model.

Report port-specific problems to the [DSSMM repository](https://github.com/voluptuary/dssmm/issues), including exact model, build and reproducible symptoms. Preserve upstream credits and component licenses from the project's source. The existence of this derivative does not change original DS Style's explicit exclusion of blue DE B.
