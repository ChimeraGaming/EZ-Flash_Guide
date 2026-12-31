<a id="1300"></a>
# [1300] Frequently asked questions

[Return to Index](README.md) | [Previous Section](Troubleshooting/README.md) | [Next Section](Docs/Glossary.md)

Applicable models: specified in each answer. Sources and version qualifications are in the linked canonical sections. Reviewed 2026-12-29.

<a id="1301"></a>
## [1301] Which model do I own?

Compare [slot, label, PCB, and software](Models/README.md#0202). Original Omega DE Rev B and the separate blue Omega DE B are different hardware/software targets. The old Advance label is ambiguous and is now a disambiguation page.

<a id="1302"></a>
## [1302] Can I play GB/GBC games natively on a GBA cart?

Junior runs supported GB/GBC games in the console's GB mode. Omega-family GBA carts run them through a GBA-hosted emulator. Micro and DS do not provide original GB mode through their GBA slots. [Native versus emulated](Docs/Gameplay.md#0801).

<a id="1303"></a>
## [1303] Does a Slot-1 DS cart run native GBA games?

It cannot provide a native GBA cartridge interface by itself. On original DS/DS Lite, a supported Slot-2 expansion such as 3-in-1 can supply that interface. DSi and 3DS have no Slot-2. Software emulators are a separate case. [Model comparisons](Docs/Comparisons.md).

<a id="1304"></a>
## [1304] Is FAT32 with 64 KiB clusters always best?

No. Requirements depend on hardware and software. Omega/DE document exFAT for larger cards and 32 KiB FAT32 allocation in their baseline instructions. Parallel's manual also specifies FAT32/32 KiB. Junior's November 27, 2026 FW6 replacement has a documented defect with clusters of 32 KiB or larger and needs its own workaround. [Storage requirements](Docs/Directory_Structure.md#0601).

<a id="1305"></a>
## [1305] Must I return to the menu before power-off?

For **native GBA saves on original Omega**, let the save finish and wait at least 2-3 seconds before reset or power-off; counting to five is conservative. Its **stock kernel 1.10 embedded emulator** has a separate procedure: press `L+R`, wait, then power off rather than choose **EXIT**. Other emulator/custom-kernel procedures can differ. [Original Omega save procedure](Models/GBA/2018_EZ-Flash_Omega.md#20626).

DE/BLUE use FRAM but still need a completed kernel-to-SD backup. Air, Junior, IV/Reform and 3-in-1 have battery-retained pending saves. Finish the applicable backup before exporting or replacing their SD files. [Save timing table](Docs/Save.md#0702), [Air save procedure](Models/GBA/2025_EZ-Flash_Air.md#20826).

<a id="1306"></a>
## [1306] Does original DE Rev B need two saves?

No adequate evidence supports that general rule. Both original DE revisions have documented 1 Mbit FRAM. Complete normal in-game saving and the correct SD backup; double saving is not a revision repair. [Save guide](Docs/Save.md), [correction report](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/9).

<a id="1307"></a>
## [1307] Does every battery only power the clock?

No. Junior, Air, IV/Reform and 3-in-1 have retention roles that differ from FRAM-equipped DE. Some early cells are rechargeable. [Battery roles and replacement](Models/Batteries.md).

<a id="1308"></a>
## [1308] Should I patch every game with EZClient or GBATA?

Only a documented legacy workflow requires it. Current Omega save detection does not require the IV client's SRAM patching. ROM hacks need their specified patch/base version. [Patching](Tutorials/ROM_Dumping_and_Patching.md).

<a id="1309"></a>
## [1309] Can I install a stock Omega DE .skn theme?

The earlier generic .skn instructions were unsupported. Simple/SimpleDE themes are custom kernel builds with exact hardware targets and file layouts. [Themes](Docs/Theme_Files.md), [community projects](Resources/Community/README.md).

<a id="1310"></a>
## [1310] Why does a .bmp thumbnail fail?

The stock loader needs a particular 120×80, 16-bit layout and game-code-derived path. A default 24-bit export is not sufficient, and .bps is a patch format. [Thumbnail format](Tutorials/Creating_Thumbnails.md#1021).

<a id="1311"></a>
## [1311] Why did an imported save get overwritten?

The cartridge may have flushed an older internal pending save after you replaced the SD copy. Finish backup first, preserve both copies, then restore a working copy to the exact basename/path. [Restore procedure](Docs/Save.md#0704).

<a id="1312"></a>
## [1312] Can an emulator save or state be copied directly?

An ordinary battery save may be compatible after checking format/size. A save state usually is not. Goomba containers need a compatible extractor. [Formats and conversion](Docs/Save.md#0706).

<a id="1313"></a>
## [1313] Does a missing Nintendo logo mean the oscillator failed?

It does not identify a component. The original issue ended with a return, not a measured repair. [Detection diagnosis](Troubleshooting/Crystal_Oscillator_Failure_No_Nintendo_Logo_Fix.md).

<a id="1314"></a>
## [1314] Can I trade or use multiplayer?

Native supported games need the correct cable, console mode, versions, and loader behavior. Emulated GB/GBC on GBA is not native GB link support. DS-GBA linkage is a separate direct-mode feature. [Multiplayer](Docs/Gameplay.md#0804).

<a id="1315"></a>
## [1315] Where do unofficial kernels, themes, and tools belong?

The [community projects directory](Resources/Community/README.md) records authors, exact supported models, sources/releases, installation/revert notes, testing limits, and maintenance observations. A community developer is authoritative about their own project, but that does not make its features stock manufacturer features.

<a id="1316"></a>
## [1316] Where are the old documents and unresolved gaps?

Existing URLs remain usable. The [baseline archive](Resources/Archive/README.md) preserves original text and image links; it contains known errors. The [coverage checklist](Resources/Research/Coverage.md) lists research gaps. [Revision history](CHANGELOG.md) records corrections and validation limits.
