<a id="17000"></a>
# [17000] EZ-Flash II USB Flasher by YoshKoz

[Community directory](README.md#1515) | [EZ-Flash II](../../Models/GBA/2003_EZ-Flash_II.md) | [Other project: II Writer](EZFlash_II_Writer.md)

Applicable hardware: the project's documented AN2131-based USB writer and GBA cartridge configurations. Reviewed 2026-12-30. This unofficial Rust application is separate from tinaut1986's II Writer, its open writer firmware and its custom GBA menu.

[17001 Identity](#17001) | [17002 Hardware and test scope](#17002) | [17003 Files and backups](#17003) | [17004 Recovery limits](#17004) | [17005 Sources](#17005)

<a id="17001"></a>
## [17001] Project and release identity

| Field | Checked record |
| --- | --- |
| Original source | [YoshKoz/ez-flash-ii-usb-flasher](https://github.com/YoshKoz/ez-flash-ii-usb-flasher) |
| Latest observed release | [v0.2.1](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/releases/tag/v0.2.1), published 2026-09-28 at 12:30:28 UTC |
| Release source | Tag resolves to commit `ce7e3a7a893cc5b3b1f3d1af2772b567b482de2f`; the reviewed main branch's README has the same blob as this tag |
| Application | Command-line and desktop GUI tools for cartridge information, ROM/save backup and writes |
| Offered binaries | Windows x86-64, Linux x86-64 and macOS x86-64; the reviewed release has no native Apple Silicon asset |
| Writer firmware | Loads vendor firmware into writer RAM; this differs from the open writer firmware supplied by tinaut1986's project |
| Licensing | Project code declares GPL-3.0. The README identifies the firmware as vendor material; the code license alone does not establish a separate manufacturer firmware grant |

The repository uses **EZ-Writer II** in its project name for an EZ-Flash II workflow. That terminology does not identify the physical **EZ-Writer2** assigned to III in the manufacturer's three-type FAQ. USB IDs and case color are also insufficient to assign an exact physical writer generation.

<a id="17002"></a>
## [17002] What has actually been qualified

| Function or target | Evidence and limit |
| --- | --- |
| GBA cartridge ROM/save backup | Developer-documented functionality. v0.1.2 notes fix mirrored or truncated output; v0.2.0 records a further larger-read correction. An old successful-looking dump is not validated by its filename or size alone |
| ROM writing | v0.2.0 reports physical write/verification at 256 KB, 512 KB, about 1.45 MB and 16 MB, using the author's size labels. The README documents a 32 MB address limit but gives narrower physical examples; these are author reports, not an all-capacity or all-chip test matrix |
| GB/GBC software on GBA | Goomba emulation. The developer reports one GB title booting on an original GBA; a separate GBC title was byte-verified but not boot-tested |
| Goomba save extraction | Added in v0.2.1; that release explicitly says it had **not been tested against a real Goomba save**. Format fixtures do not establish a successful physical extraction |
| Original Writer I on macOS | [Issue 2](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/issues/2) reports an AN2131SC unit remaining at its initial USB identity after firmware upload. The author's response proposes possible causes and further tests; no successful follow-up was present in the inspected thread |
| Other writer generations, chip families and larger capacities | No complete physical qualification established here. Do not transfer tinaut1986's AMD-pair PowerStar test to this different project |
| Physical GB/GBC cartridges | The project excludes their dumping with this GBA-bus writer. Emulating a GB program on GBA does not add a GB cartridge interface |

The current README and older release notes describe different test scopes. Retain the exact source/version when citing an author test. No executable, driver or cartridge was tested for this guide.

<a id="17003"></a>
## [17003] Required files and backup behavior

Use the original release page and its matching instructions. The reviewed release offers application files and separate writer firmware/support files; its Goomba executable is an additional emulator component. Keep the required files together as documented. This guide links the originals and does not rehost them.

The [README](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/blob/v0.2.1/README.md) specifies WinUSB for both the initial `0547:2131` and active `0548:1005` device identities. Binding a driver is a host configuration change, not proof that a particular writer board can finish loading or transfer cartridge data. Offered Linux/macOS builds do not establish successful operation on every host or writer revision.

The documented default ROM backup compares repeated reads and keeps an incomplete output under a temporary filename until its checks finish. Optional faster modes omit some confirmation. Preserve the original ROM and save externally before modifying a cartridge. A repeated identical read is a consistency check, not independent verification of every cartridge address or save type.

Version 0.2.1's Goomba extraction refuses a container whose recorded save may be stale and retains the live region separately. That behavior is documented and fixture-tested; successful extraction and restoration of a real cartridge save remain unestablished in the release notes.

<a id="17004"></a>
## [17004] Recovery and rollback limits

The project's [safety document](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/blob/v0.2.1/SAFETY.md) continues to classify ROM writes as experimental. Its general cartridge-recovery and bootloader claims lack an identified complete board/test matrix. They are not used here as a universal recovery procedure.

Disconnecting clears RAM-loaded writer firmware. It does **not** undo cartridge erasure, ROM writes or save writes. Restoring the cartridge requires an appropriate retained backup and a working, supported transfer path. The original-Writer-I macOS report remains unresolved; an author's suggested diagnostic is not a demonstrated fix.

Retain the working historical client/driver setup where available, record the exact writer and cartridge, and preserve the existing compilation and saves before considering a replacement. For tinaut1986's separate snapshot/full-backup system, read [that project's profile](EZFlash_II_Writer.md#16604); its recovery features do not belong to USB Flasher.

<a id="17005"></a>
## [17005] Sources and remaining gaps

Primary records checked: [v0.2.1 README](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/blob/v0.2.1/README.md), [v0.2.0 release](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/releases/tag/v0.2.0), [v0.2.1 release](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/releases/tag/v0.2.1), [safety document](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/blob/v0.2.1/SAFETY.md) and [original Writer I report with author reply](https://github.com/YoshKoz/ez-flash-ii-usb-flasher/issues/2). Release metadata, tag target, README blob identity and platform asset names were inspected through the GitHub connector. No binaries or vendor firmware were downloaded.

Open questions include exact writer-board identities, physical chip/capacity/platform coverage, real Goomba save extraction and restoration, and independently repeated recovery. The inspected repository tree contains no hardware photographs, so its software naming does not resolve the missing Writer2/Writer3 portraits.
