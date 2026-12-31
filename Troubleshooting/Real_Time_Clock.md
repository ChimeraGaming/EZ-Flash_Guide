<a id="1240"></a>
# [1240] RTC and time-based game events

[Return to Index](../README.md) | [Previous Section](README.md#1211) | [Next Section](Crystal_Oscillator_Failure_No_Nintendo_Logo_Fix.md)

Applicable models: carts/emulators with the relevant RTC implementation; IV/Reform do not acquire physical RTC from a software patch. Related: [battery role](../Models/Batteries.md), [save transfer](../Docs/Save.md#0704). Reviewed 2026-12-29.

<a id="1241"></a>
## [1241] Separate hardware clock from game timestamps

A save can contain a time offset, last-event time, or elapsed-time state while actual clock registers live elsewhere. Copying only `.sav` does not necessarily transfer both. Emulator RTC metadata is format-specific. Symptoms such as berries not growing do not by themselves prove a dead battery.

| Observation | First investigation |
| --- | --- |
| Menu date/time resets after power-off | Battery/holder, clock setup, RTC hardware |
| Menu clock holds but one game stops daily events | Game offset/timestamps, enabled RTC option, game-specific compatibility |
| Problem began after device/emulator transfer | Whether RTC registers/metadata and offsets were transferred consistently |
| Only GB/GBC emulated on GBA fails | Emulator RTC implementation, mapper support, emulator version |
| Only direct/Mode B fails | Exact product and firmware; consult its RTC fix history |
| Model has no physical RTC | Supported software clock patch or emulation, with stated limits |

<a id="1242"></a>
## [1242] Diagnose with preserved data

1. Back up the save and any supported RTC metadata. Record current console/menu time and game time.
2. Identify exact cartridge revision, kernel, game region/revision, and whether it is native or emulated.
3. Verify the RTC option and set the menu clock using the model instructions.
4. Test whether the clock continues over a powered-off interval. Do not overwrite the only valuable game save for the test.
5. If the hardware clock holds, investigate the game's own offset/event behavior and transfer format.
6. Use a compatible tool only after identifying what must change. Keep the original values so the edit can be reversed.

[FlashGBX](https://github.com/lesserkuma/FlashGBX) can preserve/read/write supported original-cartridge RTC registers with compatible readers. [mGBA](https://mgba.io/) can test supported games, but “run for a few seconds” is not a universal clock-resynchronization procedure. [PKHeX](https://github.com/kwsch/PKHeX) supports particular game data; editing one timer is not equivalent to repairing an RTC circuit.

<a id="1243"></a>
## [1243] Claims that are not established

Writing a game to NOR does not inherently make its RTC more stable. Short ROM paths do not resynchronize clock registers. No universal defect in Epilogue's software is established by this guide; consult the current [Playback documentation](https://www.epilogue.co/software/playback) and export format.

Battery replacement can help a verified retention problem, but it may erase pending SRAM on some carts. It is not restricted to original retail game cartridges: Junior, Air, and other battery-equipped flashcarts also need correct retention power.

Sources: [DE manual](https://www.ezflash.cn/omegade-en.pdf), [Junior research](https://github.com/daid/ezflashjr), [GBATEK RTC protocol](https://problemkaputt.de/gbatek.htm), [Pan Docs RTC](https://gbdev.io/pandocs/MBC3.html), and linked tool documentation. Unknown transfer formats and untested hardware combinations remain unresolved.
