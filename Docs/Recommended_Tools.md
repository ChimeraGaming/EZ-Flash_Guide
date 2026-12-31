<a id="1100"></a>
# [1100] Software, tools and utilities

[Return to Index](../README.md) | [Previous Section](Theme_Files.md) | [Next Section](../Troubleshooting/README.md)

Applicable models: see compatibility below. Sources are original developers or organizations unless explicitly historical or an authorized rehost. Source review: 2026-12-30. Download availability is recorded in the [link report](../Resources/Research/External_Links.json). Documentation and package listings establish the stated scope; no tool was installed, executed or tested against cartridge hardware in this review.

<a id="1101"></a>
## [1101] Formatting, checking, and organization

| Tool and original source | Platform | Purpose and compatibility | Limits |
| --- | --- | --- | --- |
| [SD Memory Card Formatter](https://www.sdcard.org/downloads/formatter/) | Windows/macOS; separate [Linux x86_64/ARM64 builds](https://www.sdcard.org/downloads/sd-memory-card-formatter-for-linux/) | Restore SD-standard card formatting | Erases data; SDXC defaults may not match the cart's required FAT32 format. Windows/Mac and Linux have separate versions and host requirements. |
| [Ridgecrop guiformat, authorized rehost](https://nintendohomebrew.com/guiformat) | Windows | FAT32 formatting, including cards beyond older Windows GUI limits | Select the correct drive and model-specific cluster size. |
| [F3](https://github.com/AltraMayor/f3) | Linux; macOS/Windows-Cygwin for `f3write`/`f3read` | Check actual flash capacity and data integrity | Back up first. File tests fill free filesystem space; `f3probe` operates on an unmounted device and its documented destructive mode overwrites data. Extra tools have different platform requirements. |
| [FATSort](https://fatsort.sourceforge.io/) | Linux/Unix-like systems | Reorder FAT directory entries for loaders lacking alphabetical sorting | Backup, unmount, and select the correct volume. |
| OS copy and file properties | Windows/macOS/Linux | Card backups, filenames, sizes, free space | A copied SD file may be stale until the cart completes pending backup. |
| [QuickHash, Ted Smith](https://github.com/tedsmith/quickhash) | Listed Windows/macOS/Linux packages | Compare copied files and dumps with supported hashes | The [author's October 2026 notice](https://www.quickhash-gui.org/?lang=en) moves distribution to GitHub. Matching hashes establish identical bytes, not correct gameplay or hardware compatibility. |

<a id="1102"></a>
## [1102] Dumps, patches, headers, and saves

| Tool and original source | Platform | Purpose and compatibility | Limits |
| --- | --- | --- | --- |
| [FlashGBX, Lesserkuma](https://github.com/lesserkuma/FlashGBX) | Current packages: Windows 10/11 x64, macOS 15+, Linux x86-64/arm64 | GB/GBC/GBA ROM/save/RTC backup with listed readers | Hardware compatibility list controls support; read/write/erase are distinct operations. Source-install requirements differ from packaged builds. |
| [GBxCart RW, insideGadgets](https://shop.insidegadgets.com/product/gbxcart-rw/) | Windows/macOS/Linux via supported software | Physical cartridge reader; backup/restore | Not an EZ-Flash kernel updater; check reader and cart revisions. The maker documents some features requiring a newer reader board. |
| [Epilogue Playback](https://www.epilogue.co/software/playback) | Windows 10+ x64, macOS 12+, listed Linux builds | GB Operator software for supported original carts | [Version 1.10.0 RTC notes](https://www.epilogue.co/changelog/playback/1.10.0) describe host-clock substitution during playback. That feature alone does not qualify physical RTC-register backup/restoration. |
| [No-Intro DAT-o-MATIC](https://datomatic.no-intro.org/) | Web metadata resource | Identify catalogued dumps and distinguish region/revision entries using recorded metadata | The public site reached a Terms and Conditions screen on 2026-12-29; no DAT was downloaded in this pass. Its [official navigation guide](https://wiki.no-intro.org/index.php?title=DAT-o-MATIC_Guide) explains dump-status records. A metadata match does not establish cartridge compatibility. |
| [Floating IPS](https://git.disroot.org/Sir_Walrus/Flips) | Windows/GTK GUI and CLI; other Unix source builds vary | IPS/BPS patch application and creation | The [archived GitHub repository](https://github.com/Sir-Walrus/Flips) points to this current original location. Does not convert arbitrary cheat-device operations. |
| [RomPatcher.js](https://github.com/marcrobledo/RomPatcher.js) | Modern browser; Node workflows documented | Listed patch formats, including IPS/UPS/BPS | Requires the exact base revision; do not dismiss checksum mismatch. |
| [devkitPro gba-tools / gbafix](https://github.com/devkitPro/gba-tools) | devkitPro-supported hosts / source | Patch GBA header fields and optionally pad development executables | Modifies the input in place, including when no optional switches are supplied; it is not a read-only header viewer. Work on copies; game-code changes affect lookup and checksums. See the [actual write path](https://github.com/devkitPro/gba-tools/blob/master/src/gbafix.c#L275). |
| [GBATA by CoolHJ](https://gbatemp.net/download/gbata-gba-tool-advance-0-7a.223/) | Historical Windows utility | Header inspection and legacy save patching | Historical community-hosted release, not a modern default Omega patch step. |
| [mGBA](https://mgba.io/downloads.html) | Windows/macOS/Linux and listed ports | Emulator testing and battery-save export | Save states are not cartridge saves; RTC metadata needs separate care. |
| [PKHeX](https://github.com/kwsch/PKHeX) | Windows/.NET; source instructions | Edit supported Pokémon save formats | Hacks and altered structures may be unsupported. |
| [Save File Converter](https://github.com/euan-forrester/save-file-converter) | Browser; source available | Listed save containers and raw save formats | Use only relevant format conversions; cannot recover missing data. Source availability is distinct from a tested local build. |
| [Goomba Save Manager / goombasav](https://github.com/libertyernie/goombasav) | Windows GUI/CLI; Unix-like CLI source builds | Extract/replace GB SRAM inside Goomba containers | Match container/emulator format; preserve the entire original container. The author's old GTK GUI is no longer supported. |
| [EZ4Patcher, HiddenRambler](../Resources/Community/EZ4Patcher.md) | Historical Windows/x86 utility | Alternative EZ4 save-patching interface | Requires original `EZ4Patch.dll`; use a new empty output directory because published source can overwrite existing saves. See [output limits](../Resources/Community/EZ4Patcher.md#16623). |

<a id="1103"></a>
## [1103] Cheats, graphics, and emulators

| Tool and original source | Platform | Purpose and compatibility | Limits |
| --- | --- | --- | --- |
| [update_ezflash_cheats, Jer-IRL](https://github.com/jer-irl/update_ezflash_cheats) | Python 3; author tested on Ubuntu | Convert supported Libretro GBA cheats to EZ-Flash library format | Patch mode modifies the input library in place; use a copy. The README flags old usage examples. Does not prove all conditional or ROM-patch codes work. |
| [EZ Omega Thumbmaker, Axel-MaV](https://gbatemp.net/threads/creating-your-own-thumbnails-for-the-ez-flash-omega-firmware.510210/) | Windows WinForms; declared .NET Framework 4.5.2 target | Stock 120×80 thumbnail conversion | The [original WIP attachment](https://gbatemp.net/attachments/ezo-thumbmaker_wip-zip.134931/) was inspected statically. Target metadata does not establish tested Windows/runtime compatibility. See exact format and the 19,256-byte read versus 19,254-byte consumed layout in [1021](../Tutorials/Creating_Thumbnails.md#1021). |
| [GIMP](https://www.gimp.org/downloads/) | Windows/macOS/Linux | Edit your own thumbnail/theme artwork | Default export is not necessarily the stock Omega pixel layout. |
| [SimpleLight](https://github.com/Sterophonick/SimpleLight) / [SimpleDE](https://github.com/Sterophonick/omega-de-kernel) | GBA runtime; developer toolchain on computer | Custom kernels, themed graphics, plugins, documented save backups | Separate hardware targets; no automatic Air/DE B support. |
| [Torii, Erik Båvenstrand](../Resources/Community/Torii.md) | Original DE custom kernel; host artwork tools | Named save slots, backups and converted artwork in its own layout | Author-tested on original DE Rev B/LX16/FW7; Rev A hold-off notice and explicit blue DE B exclusion. |
| [Jagoomba Color](https://github.com/EvilJagaGenius/jagoombacolor) | GBA runtime; host builder/source | GB/GBC emulation in supported wrappers/kernels | Mapper and link limitations; container save format. |
| [Satoru / Multi-Patcher, Excalica](../Resources/Community/Satoru.md) | GBA runtime; Windows/Linux/macOS builder | Current community GB/GBC emulator, separate Omega/DE builds, save import/export | Match emulator/patcher versions; read migration and game-specific save timing. DSSMM integration has its own embedded version. |
| [SMSAdvance](https://www.smspower.org/forums/7813-SMSAdvance) | GBA runtime; host builder/source | Master System/Game Gear emulation | Supported ROM types only; not native Sega hardware. |
| [S8GBA, fluBBa](https://github.com/FluBBaOfWard/S8GBA) | GBA runtime; Windows injector or author's HTML builder | Current source project for supported Sega 8-bit emulation | Separate from historical SMSAdvance; see the author's compatibility and save notes. |
| [Maxmod](https://maxmod.org/) | GBA/DS homebrew development library | Audio programming in a developer's own GBA/DS software | Separate from kernel artwork conversion; not a stock theme-file format or a cartridge music-player feature. |
| [METEO, Inside-Cap/AIR Pocket Project](http://web.archive.org/web/20030217120530/http://www.inside-cap.com:80/bsf/meteo.htm) | Historical Windows tool; DirectX 8.1+ | Convert compatible AVI/MPEG1 video into a `.gba` COMET-player image | [Original manual and usage terms](http://web.archive.org/web/20030226162125/http://www.inside-cap.com:80/bsf/meteo_manual.htm); output must fit available program memory. Current Windows compatibility is untested. English Avi-2-GBA translation credited to Mike Haggar in [GameBrew](https://www.gamebrew.org/wiki/Meteo_Avi-2-GBA). |
| [nitro2k01 SGB enabler](https://blog.gg8.se/wordpress/2021/08/19/nitro2k01s-sgb-enabler-for-ez-flash-jr/) | Historical Junior kernel 1.04e modification | Beta Super Game Boy startup improvement | The author recommends FW4 and does not require FW5; DMG/GBC startup is slower. These historical requirements do not establish compatibility with every later stock/community branch. |
| [lukesau ezgb](https://github.com/lukesau/ezgb) | Junior runtime; ready kernel file and source | Community kernel based on 1.06, optional FW6 modification, save tools | Current source-built mods supply a direct `.dat`; the [browser IPS patcher](https://github.com/lukesau/ezgb#older-kernels-and-firmware) belongs to the legacy 1.04e/1.05e and FW4/5 mod 7.2 line. Reversible kernel-file changes and firmware writes are distinct. This is separate from current stock 1.07. |

<a id="1104"></a>
## [1104] Recovery and historical clients

Use the [firmware directory](Firmware.md) for model-matched manufacturer recovery instructions. There is no universal unbrick executable. [EZ-FLASH Omega recovery PDF](https://www.ezflash.cn/zip/recovery-en.pdf) applies to the stated original Omega procedure, not all products.

I/II need the matching EZClient and external writer; III needs its own EZ3 Manager/OS; older IV workflows use EZ4 Client. [Historical IV-family research](https://github.com/pejal-git/ez4-kernel) documents variants and release context. GBA ExpLoader by Rudolph controls supported 3-in-1 revisions from a Slot-1 card. The [contemporary 0.58b news announcement](https://gbatemp.net/threads/gba-exploader-v0-58b-released.124412/) and [original author's December 21 post](http://web.archive.org/web/20081222103923id_/http://kotei.blog.so-net.ne.jp:80/2008-12-21) record unconfirmed Plus support using only the first 32 MB of NOR. No unofficial firmware binary mirrors are distributed here.

[EZ-Flash II Writer](../Resources/Community/EZFlash_II_Writer.md) is a separate modern community option with an application, open writer firmware and custom menu. Its author physically tested a specific AMD-pair 256 Mbit PowerStar on Windows; Linux/macOS builds and other capacities have explicit test limits. It is not a universal plug-in replacement for every I/II/III linker.

[EZ-Flash II USB Flasher by YoshKoz](../Resources/Community/EZFlash_II_USB_Flasher.md) is another, distinct application using vendor writer firmware. Its v0.2.1 release includes an explicitly hardware-untested Goomba save extractor; writing remains experimental, and an original-Writer-I macOS initialization report is unresolved. Neither project's name identifies a physical Writer2/Writer3 specimen.

The [ApacheThunder GBA ExpLoader fork](https://github.com/ApacheThunder/GBA-Exploader) is a distinct maintained branch. Its 64 MiB Plus writing support does not establish support for retail 64 MiB GBA Video cartridges. ExpLoader's SRAM layout differs from other managers; back up before switching between them. Preserve original Rudolph credits and use exact revision support from the selected release.

<a id="1105"></a>
## [1105] A reproducible tool workflow

Record tool version and source, input game revision, input/output format and size, cart revision, and installed software. Work from duplicates, verify output before replacing a working file, and keep enough information to undo the change. For RTC management, preserve both save data and supported RTC registers with a compatible tool; for save verification, reopen the exported battery save in a compatible emulator/editor rather than treating a file's existence as proof.
