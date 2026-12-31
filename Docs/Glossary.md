<a id="1400"></a>
# [1400] Technical reference and glossary

[Return to Index](../README.md) | [Previous Section](../FAQ.md) | [Next Section](../Resources/README.md)

Applicable models: all. Related: [hardware comparisons](Comparisons.md), [saves](Save.md). Sources: [GBATEK hardware reference](https://problemkaputt.de/gbatek.htm), [Pan Docs](https://gbdev.io/pandocs/), [official Omega source](https://github.com/ez-flash/omega-kernel), and the linked model manuals. Reviewed 2026-12-29.

<a id="1401"></a>
## [1401] Memory, storage, and units

| Term | Meaning for this guide |
| --- | --- |
| ROM | Program data read from a cartridge or a file containing that data. Copying a file does not convert its console platform. |
| NOR flash | Rewritable, nonvolatile program memory. A game written to NOR can remain after power-off; its save data is usually stored separately. |
| PSRAM | Pseudo-static RAM used to hold program data while powered. It must be loaded again after power-off. Capacity limits which games fit. |
| SRAM | Volatile static RAM. A battery can retain saves between sessions until backup to removable storage. |
| FRAM | Nonvolatile ferroelectric RAM. Retains its contents without battery power; an SD backup is still a separate step. |
| EEPROM | Electrically erasable memory used by some original games for saves. A flashcart may emulate this behavior. |
| Flash save | Original game's writable save-memory protocol. Different from the flashcart's NOR program storage. |
| microSD | Removable storage containing files. An SD file may be older than a pending SRAM/FRAM save. |
| RTC | Real-time clock hardware. A game may also store an offset or event timestamps in its save. |
| Mbit / MByte | Eight bits make one byte. 128 Mbit = 16 MiB when the quoted memory chip uses binary capacities; 256 Mbit = 32 MiB; 512 Mbit = 64 MiB; 1 Gbit = 128 MiB. |
| KB / KiB | Manuals often use KB for 1,024 bytes. This guide uses KiB for precise binary sizes and preserves manufacturer labels when quoting capacity. |
| Cluster | Filesystem allocation unit. A card's capacity and its cluster size are separate settings. |

<a id="1402"></a>
## [1402] Software and console terms

| Term | Meaning |
| --- | --- |
| Firmware | Low-level cartridge programming or device logic. An interrupted write can prevent booting. |
| Kernel | Cartridge menu and loader. Some update files bundle a kernel with firmware. |
| Client / linker | PC software and transfer hardware used by early carts. Modern microSD copying does not replace a missing linker. |
| Clean boot | Launch without the optional in-game addon. It does not guarantee every internal loader operation is bypassed. |
| Addon | Loader patches enabling supported cheat, reset, sleep, or save-state functions. Can affect game compatibility. |
| Native | Runs on the console's hardware mode intended for that game system. |
| Emulation | Software simulates another system, with compatibility and performance limits. |
| Slot-1 / Slot-2 | DS game-card slot / original DS or DS Lite GBA slot. DSi and 3DS have no GBA slot. |
| DS mode | DS software execution on compatible later consoles. Does not imply native DSi-exclusive or 3DS software support. |
| Soft reset | Returning through software. A game's own reset combination may restart only the game. |
| Save state / RTS | Snapshot of execution state. Specific to emulator/addon format; not a portable replacement for an in-game save. |
| Mapper / MBC | Game Boy memory banking hardware. Unsupported special hardware can prevent a game working on Junior. |
| DLDI | DS homebrew storage-access interface. Correct patching or loader support can be necessary. |

<a id="1403"></a>
## [1403] File types and headers

| Extension or field | Interpretation |
| --- | --- |
| `.gba`, `.gb`, `.gbc`, `.nds` | Different native program formats. Renaming an extension does not translate a program. |
| `.sav` | Common in-game save extension; format and size still depend on game/loader. |
| `.srm` | Common emulator save extension; sometimes raw bytes, sometimes a different layout. Inspect before renaming. |
| `.rts`, emulator state | Snapshot format; version-specific. |
| `.ips`, `.ups`, `.bps` | Patch formats, not game thumbnails. |
| `.bmp` | Bitmap container. Dimensions, bit depth, channel order, row orientation, and header all matter. |
| `.cht`, `usrcheat.dat` | Different cheat formats. One loader's database cannot be substituted by changing its name. |
| GBA game code | Four bytes at ROM offsets `0xAC` through `0xAF`. Used by stock Omega thumbnail lookup. |
| GBA title | Twelve bytes at `0xA0` through `0xAB`. Changing header fields can invalidate identification or header checks. |

Do not use a game-title example to infer save capacity. All games in a series do not necessarily use the same EEPROM or flash-save size. Consult the actual dump and loader support.
