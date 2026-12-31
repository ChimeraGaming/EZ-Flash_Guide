<a id="0800"></a>
# [0800] Gameplay and features

[Return to Index](../README.md) | [Previous Section](Save.md) | [Next Section](../Tutorials/Cheats.md)

Applicable models: all; capability is model-, loader-, and game-specific. Related: [feature tables](Comparisons.md), [homebrew](Homebrew.md). Reviewed 2026-12-30.

<a id="0801"></a>
## [0801] Native versus emulated games

| Cartridge/console mode | Native content | Other systems |
| --- | --- | --- |
| Junior on GB/GBC or compatible GBA GB mode | Supported GB/GBC mapper games | Not GBA or DS programs. |
| GBA carts on GBA, GBA SP, Micro, Game Boy Player, original DS/DS Lite GBA mode | Supported GBA programs | GB/GBC/NES use a GBA-based emulator where provided. |
| V-family / Parallel in DS mode | Supported DS games and DS homebrew | GBA needs a separate Slot-2 device on DS/DS Lite or an explicitly supported emulator. |
| 3-in-1 | GBA program prepared by a compatible controller | No standalone SD menu; rumble/RAM functions need DS software. |

GBA and GBA SP also support original GB/GBC cartridges in a different hardware mode; Game Boy Micro and DS do not. A GBA flashcart does not switch to native GB mode by opening a `.gb` file. Junior's tall GB cartridge form uses GB mode; it is not suitable for Micro or DS Slot-2. Sources: [Pan Docs](https://gbdev.io/pandocs/), [GBATEK](https://problemkaputt.de/gbatek.htm), and cartridge manuals.

Original Omega/DE kernels can launch raw supported GB/GBC/NES files through embedded emulators. The old assertion that every NES game must first be bundled into `.gba` on a computer was wrong. Other cartridges may require such a wrapper. Compatibility remains emulator-specific.

<a id="0802"></a>
## [0802] PSRAM, NOR, and operating modes

PSRAM is temporary program memory loaded at launch. NOR holds written program data without power and is slower to modify. Capacity is a hardware limit, not the size of the removable card. Do not confuse a 256 Mbit chip (32 MiB) with 256 MB.

On products with direct/Mode B operation, the device may present one programmed game or a configured DS expansion function. The available functions differ between original DE, Air, and DE B. Configure and save the intended function in the powered management menu where required; then power off before moving the physical mode switch. Follow the product's save synchronization rules, and do not assume “Mode B” universally means rumble. See the [original-DE operating reference](../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20720) and [BLUE mode qualifications](../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20920).

Back up before a NOR format or management migration. Air's newer NOR manager requires a full erase after the specified upgrade; a save backup is separate from a copy of the program file. See [firmware](Firmware.md).

<a id="0803"></a>
## [0803] Addons, reset, sleep, and states

Enable addons only after verifying clean boot. Configure the documented hotkey rather than copying a combination from another cart. A game's START+SELECT+A+B reset can restart the game without returning to the flashcart menu.

Save states capture execution state, not just normal save data. Hardware registers, RTC, DMA, and audio can prevent exact restoration. Use ordinary in-game saves and external backups as the primary portable record.

Software sleep still uses battery power and can be incompatible with a game's timing or a loader patch. DS lid sleep is a separate behavior. The [DE-family sleep report](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/17) cites K1.02/FW3 and calls the cart Rev B without PCB evidence. Those labels do not settle original DE versus separate DE B identification. It is not a general hardware diagnosis.

<a id="0804"></a>
## [0804] Link cables and multiplayer

Native GBA games can use compatible GBA link features when the game, console, cable, and loader behavior support them. Native GB/GBC games need the correct generation's link cable and mode. Emulated GB/GBC on GBA does not inherit the original Game Boy's physical link implementation.

Test an unmodified game without cheats/addons, a known-good cable, and the exact multiplayer procedure. GBA Wireless Adapter, multiboot, GameCube links, DS Download Play, and DS-to-GBA Slot-2 linkage are distinct features; success with one does not validate the others.

DE direct mode can expose a NOR game for supported DS linkage. Confirm save-memory synchronization first. [Issue #15](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/15) ended with its author suspecting damaged FRAM, so it cannot establish universal R4 incompatibility.

<a id="0805"></a>
## [0805] Rumble, RAM expansion, and special hardware

3-in-1 provides rumble, expansion RAM, and GBA program storage through compatible DS software. Original DE also documents DS expansion functions. A DS game may need explicit support or a suitable patch; simply inserting the cart does not guarantee every rumble title works.

Tilt sensors, solar sensors, cameras, infrared, and unusual mappers are not recreated merely because the game file loads. Look up the exact game's required hardware. A software patch that replaces a sensor changes behavior and should be documented as such.

The GBC's [built-in console infrared port](https://github.com/gbdev/pandocs/blob/master/src/CGB_Registers.md#ff56--rp-cgb-mode-only-infrared-communications-port) is separate from [HuC1 cartridge infrared hardware](https://github.com/gbdev/pandocs/blob/master/src/HuC1.md). A native GB/GBC flashcart does not supply every cartridge-specific sensor, while the host console's own port remains a separate capability. Particular-game infrared compatibility still needs the correct console, cartridge and software combination.

Sources: [DE manual](https://www.ezflash.cn/omegade-en.pdf), [3-in-1 community reference](https://wiki.gbatemp.net/wiki/3_in_1_Expansion_Pack_for_EZ-Flash_V), [Omega source](https://github.com/ez-flash/omega-kernel), [model directory](../Models/README.md).
