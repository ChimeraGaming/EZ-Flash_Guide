<a id="0810"></a>
# [0810] Homebrew compatibility

[Return to Index](../README.md) | [Previous Section](Gameplay.md) | [Next Section](../Tutorials/Emulating%20NES%20and%20SEGA%20Master%20System.md)

Applicable models: use a build targeting the cartridge's native console mode. Related: [tools](Recommended_Tools.md), [patching](../Tutorials/ROM_Dumping_and_Patching.md). Reviewed 2026-12-29.

<a id="0811"></a>
## [0811] Choose the right build

| Platform | Typical output | Requirements |
| --- | --- | --- |
| GB/GBC | `.gb` / `.gbc` | Junior-supported mapper and RAM; special peripherals may be unsupported. |
| GBA | `.gba` | Valid GBA build, fits available program memory; save protocol must be supported. |
| DS | `.nds` | Compatible DS loader/launch method, including supported historical Slot-2 setups; filesystem access may require correct DLDI support. |
| Emulator plugin | Kernel-specific | Custom-kernel plugin registration is separate from stock file support. |

“Homebrew supported” does not mean every build works. Large ROM hacks, unusual save protocols, storage drivers, multiboot-only programs, and direct hardware assumptions need individual checks. GBATA SRAM patching is not a default first step for modern Omega software.

<a id="0812"></a>
## [0812] Safe first run

1. Obtain the build and instructions from the original developer.
2. Keep its license and required assets. Do not fetch a copyrighted BIOS merely because an emulator requests one.
3. Back up saves and follow the [model's installation workflow](Setup.md#0404). Copy a clean native program to a test folder only where the documented removable-card workflow permits it.
4. Check known incompatible programs, then launch cleanly with cheats/addons disabled. On Parallel, do not run `Aging Card NTR`: the [independent compatibility index](https://nds.flashcarts.net/card/ezflash-parallel) records cartridge flash-corruption risk, including on 1.06.
5. If it saves, perform a test save and restart using the cart-specific backup procedure.
6. For DS filesystem access, check its DLDI/loader instructions before concluding the microSD is defective.
7. Record exact program version, loader, and hardware for compatibility reports.

Fixed-storage I/II/III use their [matched writer, client and drivers](Setup.md#0406), rather than a microSD file-copy installation. A [historical EZ4Client workflow](Setup.md#0404) also requires preserving the prepared program's matching `saver/<same-basename>.sav`; do not discard that generated file. These legacy requirements do not add preprocessing to the documented clean-file workflow for EZ4 2.x GBA kernels or Omega.

Useful original projects include [devkitPro GBA tools](https://github.com/devkitPro/gba-tools), [EvilJagaGenius Jagoomba Color](https://github.com/EvilJagaGenius/jagoombacolor), [fluBBa SMSAdvance](https://www.smspower.org/forums/7813-SMSAdvance), and [GB Video Player by LIJI32](https://github.com/LIJI32/GBVideoPlayer). GB Video Player targets **Game Boy Color** with a sufficiently large **MBC5-capable cartridge**. Its author tested one original GBC and predicted GBA operation; that prediction is not confirmed GBA compatibility or a native GBA-format player. [Original hardware-support qualification](https://github.com/LIJI32/GBVideoPlayer/blob/master/README.md#hardware-support).

[METEO by Inside-Cap/AIR Pocket Project](http://web.archive.org/web/20030217120530/http://www.inside-cap.com:80/bsf/meteo.htm) is a historical Windows movie converter that generates a `.gba` image containing the COMET player. Its original page specifies AVI/MPEG1 input playable by the installed Windows Media Player, DirectX 8.1 or later, and an output that fits the target's program-memory limit. The [original manual](http://web.archive.org/web/20030226162125/http://www.inside-cap.com:80/bsf/meteo_manual.htm) documents input/output selection, resizing, frame rate and filtering; it limits use to personal use and prohibits redistribution of the program and generated ROM images. [GameBrew's historical record](https://www.gamebrew.org/wiki/Meteo_Avi-2-GBA) credits Mike Haggar for the English Avi-2-GBA translation. Current Windows compatibility and cartridge playback were not tested here.

Sources: linked original projects, [DLDI documentation](https://www.chishm.com/DLDI/), [model pages](../Models/README.md).
