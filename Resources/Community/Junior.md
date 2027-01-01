<a id="1532"></a>
# [1532] Junior community software and hardware research

[Return to Index](../../README.md#0000) | [Community Directory](README.md) | [Previous Section: DSSMM](DSSMM.md) | [Next Section: Tools and legacy projects](Tools_and_Legacy.md)

Applicable Models: EZ-Flash Junior, with the kernel/firmware versions stated for each project. Baseline reviewed 2026-12-30; ezgb release and documentation follow-up 2027-01-01.

[1533 ezgb](#1533) | [1534 SGB Enabler](#1534) | [1535 daid research and evidence](#1535)

<a id="1533"></a>
## [1533] ezgb by lukesau

| Field | Record |
| --- | --- |
| Original source | [lukesau/ezgb](https://github.com/lukesau/ezgb) |
| Current reviewed release | [Kernel 1.06 mod 1.4](https://github.com/lukesau/ezgb/releases/tag/k1.06-mod-1.4), published 2026-12-30 at 17:13:29 UTC; no new firmware |
| Prior reviewed release | [Kernel 1.06 mod 1.3 / optional FW6 mod 1.2](https://github.com/lukesau/ezgb/releases/tag/k1.06-mod-1.3), dated 2026-12-16; retained as separate history |
| Base | Current mod uses the manufacturer's shared 1.06 kernel source; older FW4/FW5 research and modifications have separate history |
| Kernel installation | Keep old `ezgb.dat`; the current release's `ezgb-k1.06-mod-1.4.dat` is copied to root as `ezgb.dat`, following its hardware/firmware instructions |
| Optional firmware | The 1.4 release contains no updater. Separate `Update-fw6-mod-1.2.gb` remains in the [1.3 release](https://github.com/lukesau/ezgb/releases/tag/k1.06-mod-1.3); replacing the menu file does not undo firmware changes |
| Features documented | Menu/navigation changes, themes, save-management/RTC helpers and optional fast-launch/bootloader functionality |
| Historical branch | [mod-7.2](https://github.com/lukesau/ezgb/releases/tag/mod-7.2) retains older 1.04e/1.05e IPS workflows; maintainer says these receive no further updates |

The [stock FW6 cluster investigation](https://github.com/lukesau/ezgb/issues/18) and current release distinguish a kernel workaround from a flashed fix. Some old technical pages predate the 1.06-based releases; do not use a cached patches-only description as current installation guidance. Firmware writes remain a separate, potentially hardware-recovery-requiring operation. Start with [the exact release instructions](https://github.com/lukesau/ezgb/releases/tag/k1.06-mod-1.4), not a generic claim that every change is reversible by copying one file.

The manufacturer published [official 1.06 source](https://github.com/ezflash-team/ezgbkernel) on December 15, 2026. That is distinct from the developer's earlier privately supplied source and from the optional community firmware. The source repository's bundled English kernel differs in bytes from the manufacturer's November 27 public download, so the shared 1.06 label does not establish binary identity. The reproduced cluster defect is specifically tied to the November 27 replacement FW6 and clusters of 32 KiB or larger.

**New official pair, separate baseline:** on December 30, 2026 the [manufacturer page](https://www.ezflash.cn/download/) publicly listed [K1.07e/FW7](https://www.ezflash.cn/zip/juniorkernel20261230.zip). Its actual ZIP contains `ezgb.dat` and `Update_FW7_20261225.gb`, without a migration readme. The current community release above remains based on 1.06; compatibility with the new official pair, arbitrary kernel/firmware mixing and repair of the specific large-cluster FW6 fault have not been independently qualified. The public December 25-named updater is also separate from the privately supplied December 16 FW7 research build. The manufacturer-linked Chinese folders also expose a separate 1.07c kernel and public FW7 archive. Their updater member matches the English public updater, while the Chinese and English kernels differ in bytes and size. The official repository recheck still identified 1.06e/c source, not matching 1.07 source. Preserve the exact installed pair and release instructions; new public availability is not a mod-compatibility test.

**Dated 1.3 history, kernel workaround versus firmware fix:** the December 16 release says kernel mod 1.3 retains the loading workaround, while FW6 mods 1.1 and 1.2 fix the underlying reported defect. On FW6 mod 1.0, fast launch loads through firmware and is outside the kernel workaround. Installing only a new menu must not be described as repairing every path. The release's navigation timings were measured in **SameBoy emulating a DMG with immediate card responses**, not on a physical cartridge; they are not real-card loading benchmarks. [December 16 release and method](https://github.com/lukesau/ezgb/releases/tag/k1.06-mod-1.3).

**December 30 kernel 1.06 mod 1.4:** the developer documents an improvement to first-file creation on some FAT32 cards, covering settings and new save files that could appear to freeze. In [issue 23](https://github.com/lukesau/ezgb/issues/23#issuecomment-8207897813), syboxez reports approximately 15–25-minute waits with a Micro Center 32 GB card and later reports improvement with the author's second test kernel. That is an attributed test-build outcome, not an independently measured result for the released 1.4 bytes or every card. The release's 52.1-to-2.1-second initial-file comparison is an **emulator** benchmark, not a cartridge benchmark. The issue does not identify a fitted RAM suffix or establish a hardware repair.

The same release adds RTC drift calibration through `/EZGB.CFG`: `RTCCAL=10,14` means adding 14 seconds over ten days, while a negative seconds value compensates a fast clock. A later TIME SET may offer calibration after at least a week; the first has no earlier reference. The [author explicitly says this calibration has only been tested in an emulator](https://github.com/lukesau/ezgb/issues/15#issuecomment-8228655653). No real-cartridge drift improvement is claimed here.

The [actual 1.4 README](https://github.com/lukesau/ezgb/releases/download/k1.06-mod-1.4/README.txt), sections 2–3, reports limited tests on two cartridges originally sold with FW4/FW5 and subsequently using FW6, with stock FW6 or community firmware, plus FW5 with the project's firmware mod 2.1. It explicitly leaves **stock FW4 and stock FW5 untested** for this larger kernel. These are author-reported configurations, not an accepted-source minimum, safe firmware transition or every-board matrix. Keep the previous kernel file; the HELP label for this release is `K1.06 MOD 1.4`. Neither the README nor the release qualifies the separate public manufacturer K1.07/FW7 pair. The optional FW6 mod 1.2 remains separate and unchanged.

**Game Boy Player reports:** [k-u-r-u-p-t's December 3 report](https://github.com/lukesau/ezgb/issues/16#issuecomment-7367517166) describes GBP and GBI working with stock FW6/K1.06e. Their [December 11 follow-up](https://github.com/lukesau/ezgb/issues/16#issuecomment-7608484463) reports kernel mod 1.0 and firmware mod 1.0 working. Separately, [ncc74656m on December 29](https://gbatemp.net/threads/custom-ez-flash-jr-kernel.684123/post-10976157) reports a GameCube test with FW5/K1.05e-0918 mod 7.2. These are attributed user results, not this guide's tests or proof for every board and boot-software version. Those older reports do not qualify the later public manufacturer K1.07e/FW7 pair.

The report's eight original screenshots were inspected unchanged. Their visible HELP, mod and splash labels are linked in the [interface reference gallery](../Images/GB_DS.md#1595), with contributor credit and limits. A pictured menu or game frame does not establish save persistence or full-game compatibility.

The [release asset record](../Research/Claims/junior_community_packages.json) preserves the earlier 1.3 observation and appends a separate 1.4 metadata follow-up. Kernel, updater and manifest bytes were not acquired or executed; their GitHub-published digests are not independently computed payload hashes. Only the 1.4 plain-text README was separately retrieved: 3,797 bytes, SHA256 `c8a0160da7315badcb577d950c5c4578f3a939d1514078fa8d97010adcf3ed62`, matching that text asset's published digest. This does not verify the kernel or an archive.

<a id="1534"></a>
## [1534] nitro2k01's historical SGB Enabler

Original author/source: [nitro2k01, 2021-08-19 release article](https://blog.gg8.se/wordpress/2021/08/19/nitro2k01s-sgb-enabler-for-ez-flash-jr/).

This beta modifies Junior kernel 1.04e to resend the startup communication needed by Super Game Boy. It is a kernel-file change, not an FPGA firmware update; the original article recommends FW4 and documents restoring stock `ezgb.dat`. It also notes longer handheld boot time and using the cartridge reset/power cycle rather than relying on the SNES reset button.

The author tested a region-modified PAL SNES in PAL/NTSC modes and requested further NTSC/SGB2 feedback. Later users reported US/JP SGB and SGB2 success. Keep these test scopes distinct; do not convert them into an unconditional all-clones/all-revisions guarantee. See the [preserved Junior resource guide](../../Docs/EZ_Flash_Jr_Resources/README.md) for additional context.

<a id="1535"></a>
## [1535] daid/ezflashjr research, provenance and rollback

[daid/ezflashjr](https://github.com/daid/ezflashjr) records board photographs, protocol/register research, stage1 data and historical release information. Its [protocol document](https://github.com/daid/ezflashjr/blob/master/doc/Protocol.md) explicitly cautions that some details need more verification. Contributions include nitro2k01 and later researchers. A 2026-11-16 observed commit extends normal-ROM access documentation; the repository is not simply an abandoned binary collection.

Use it to identify hardware and understand evidence, not as a universal repair or downgrade prescription. No program must be installed to read the documents. Firmware archive provenance and compatibility must be established independently before running any historical updater.

Before any kernel change, complete pending save backup and retain the full card. Restore the old menu and its expected layout to undo a menu-only change. Optional firmware replacement needs its own documented procedure and cannot be described as risk-free. All project claims above are attributed to original authors or explicitly identified user reports; this guide performed no physical Junior tests.
