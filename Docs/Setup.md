<a id="0400"></a>
# [0400] Setup and first use

[Return to Index](../README.md) | [Previous Section](Comparisons.md) | [Next Section](Firmware.md)

Applicable models: all, using the appropriate branch below. Related: [storage](Directory_Structure.md), [saves](Save.md), [troubleshooting](../Troubleshooting/README.md). Reviewed 2026-12-30.

<a id="0401"></a>
## [0401] Identify and prepare

You need the cartridge, a compatible console, reliable power, and a computer/card reader for removable-storage models. Early I/II/III instead require their correct linker, drivers, and client. The 3-in-1 needs a compatible Slot-1 loader to prepare its game and retrieve saves. Check the [model directory](../Models/README.md) before buying storage or downloading software.

The community [EZ-Flash II Writer](../Resources/Community/EZFlash_II_Writer.md) supplies a newer workflow for its documented hardware. Its tested 256 Mbit PowerStar configuration, writer-firmware changes and platform limits must be read before treating it as an alternative to legacy EZClient. Redux's separate entry covers historical identification; operational 3DS launcher setup is outside this guide's validated instructions.

1. Record the model label, PCB revision if visible, console, installed kernel/firmware, and card capacity. Do not disassemble merely to complete a checklist if identification is already clear.
2. Complete the appropriate [save backup or export](Save.md#0702). Deferred-backup models need their existing menu; I/II use the matching client's per-game export, and III completes pending backup before manager export.
3. For removable-storage models, copy the entire card to a dated folder on another device. For I/II/III, preserve client exports and the relevant manager library instead. Verify copied saves or compare bytes; retain custom configuration too.
4. Keep the original working card intact if you have a spare suitable card. Formatting erases its contents.
5. Download from the [model-specific software directory](Firmware.md). Read its release notes before changing anything.

<a id="0402"></a>
## [0402] Prepare removable storage

1. Use the exact model's [filesystem and capacity requirements](Directory_Structure.md#0601). Avoid treating the original IV's miniSD instructions as Reform or Omega instructions.
2. In the formatter, verify the removable disk's name and capacity. Disconnect unrelated removable drives if this reduces ambiguity.
3. Back up, then format with that model's required filesystem and allocation size. The SD Association formatter restores the SD-standard layout, which may be exFAT on SDXC cards; that does not make exFAT compatible with every cart.
4. Extract the package. Copy its contents, not the ZIP or an extra containing folder, to the required location.
5. Safely eject the card. Insert and remove it only with console power off.

**Junior FW6 exception:** independently reproduced loading corruption affects the **November 27, 2026 replacement FW6 with clusters of 32 KiB or larger**. Earlier test/withdrawn FW6 builds are separate versions. Read the [Junior model page](../Models/GB/2019_EZ-Flash_Junior.md) and [developer investigation](https://github.com/lukesau/ezgb/issues/18) before selecting a cluster size or running an updater. Use 16 KiB or smaller clusters for the documented stock workaround. Do not launch any firmware updater, including public FW7, from that affected combination of installed FW6 and cluster size. Resolve the loading condition first and read the [current package and update limits](../Models/GB/2019_EZ-Flash_Junior.md#21021).

<a id="0403"></a>
## [0403] Install the correct software

| Cartridge | Root contents / preparation | First successful result |
| --- | --- | --- |
| Omega | `ezkernel.bin`, optional `CHEAT/` and `IMGS/` | Its own menu and installed versions appear. |
| Original Omega DE, Rev A/B | `ezkernelnew.bin`, model-matched package | DE menu; firmware selected for that hardware by the correct official bundle. |
| Omega DE B, separate product | `ezbluekernel.bin` only from its package | DE B menu and versions. “Rev B” is insufficient identification. |
| Air | `ezairkernel.bin`, its own package | Air menu; observe NOR migration warnings. |
| Junior | `ezgb.dat`; firmware updater only if deliberately needed | GB/GBC file browser. `EZFLASHJR.BIN` is not the documented kernel. |
| Parallel | Package file `EZDS.dat` (manual spells `EZDS.DAT`) and `__ezds/` | DS-mode menu. The supported FAT32 filesystem is case-insensitive; `PARALLEL.BIN` is not its setup file. |
| IV / Reform | Correct `ezfla_up.bin`; modern versus old-client procedures differ | Model-compatible menu; save backup on startup completes. |
| V / V Plus / Vi before firmware v101 | Release-matched loader and `shell/`, `moonshl/` or `EZ5Shell/` tree; later 2.0 branch uses `ez5sys.bin` | Very early V packages differ; do not substitute the newer Vi binary or discard a required historical directory. |
| Vi at firmware v101 or later, hardware 705/805 | `ez5isys.bin` plus release-matched `EZ5Shell/` | Separate 3.0 branch; installed firmware and exact updater prerequisites apply. |
| 3-in-1 | Slot-1 loader / GBA ExpLoader files on the Slot-1 card | Tool detects the particular expansion revision. |
| I / II / III | Correct PC linker/client and drivers | Client identifies capacity and can read an existing save before writing. |

For update button sequences use the model page, stable power, and the documented boot button. Modern IV/Reform kernel advice does not establish compatibility with Lite, Compact, or Deluxe boards. An updater that cannot start is a diagnostic result, not a reason to substitute another model's file. Current versions and payload-access limitations are in [firmware](Firmware.md).

Vi's old/new software labels do not establish a third physical hardware family. The recovered v101 documentation requires installed firmware **v12 or later**, switches both 705/805 to `ez5isys.bin` and says the earlier kernel becomes unusable after that update. Later updater prerequisites differ: the separate 106A readme omits a source minimum, while its bundled UI asks for **v101 first**. Enforcement, all accepted source-version bounds and transition safety remain unassessed. Read the [Vi version and update reference](../Models/GBA_NDS/2009_EZ-Flash_Vi.md#21521) before changing a working installation. These Vi updaters do not apply to V or V Plus.

Parallel's manufacturer manual specifies **4–32 GB microSDHC, FAT32 and 32 KiB allocation units**. This is a different model from Junior's affected November 27 FW6 replacement described above. A cluster-size rule for one cartridge must not be applied across both.

<a id="0404"></a>
## [0404] Install and test one game

1. Choose a supported, uncompressed program you are entitled to use, or a homebrew build from its author. A DS file is not a GBA file.
2. Use a simple test path, such as `/GBA/Test.gba`, `/GB/Test.gb`, or `/NDS/Test.nds`, only on the matching model. These folder names are organizational examples unless the loader explicitly requires them.
3. Launch without cheats, custom themes, or optional addons first. Legacy carts may require client patching; modern Omega does not require EZClient save patching.
4. Make an ordinary in-game save. Follow that model's shutdown and backup procedure.
5. Restart, load the same game, and confirm the saved progress. Then complete the appropriate backup/export and add more games.
6. Enable optional features one at a time. Keep a known-working configuration for comparison.

**Historical EZ4Client installations need the generated save file too.** The original 2007 manual requires copying and preserving the client's `saver/<same-basename>.sav` output along with the prepared program, in their required card locations. It warns that a missing or deleted file breaks the historical loader's save-backup/read workflow. Follow the matching [IV installation reference](../Models/GBA/2005_EZ-Flash_IV.md#20424) or separate Lite product page. This is an old client-loader requirement, not an added preprocessing rule for modern 2.x or Reform installations.

If the menu fails, check root files and card compatibility. If one game fails, investigate its dump, version, special hardware, or patch. If the cartridge is not detected by multiple known-working consoles, use the [hardware detection branch](../Troubleshooting/README.md#1202). Do not format the only save copy while diagnosing.

<a id="0405"></a>
## [0405] Sources and assistance

Filenames and workflows: [Omega source](https://github.com/ez-flash/omega-kernel), [DE source](https://github.com/ez-flash/omega-de-kernel), [DE manual](https://www.ezflash.cn/omegade-en.pdf), [Parallel manual](https://www.ezflash.cn/zip/EZP_E.pdf), [Junior research](https://github.com/daid/ezflashjr), and model-specific sources. [Manufacturer downloads](https://www.ezflash.cn/download/) may deny automated access; a fetch failure is recorded rather than treated as a missing file.

For help, provide model, board revision, console, filesystem/cluster size, exact versions, and reproducible symptoms in a [repository issue](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues). Do not upload game ROMs or your only save copy.

<a id="0406"></a>
## [0406] Historical USB writers for I, II and III

These cartridges use a PC-connected writer instead of a microSD installation. Identify the writer separately from the cartridge and from the similarly named PC application.

| Physical writer | Manufacturer-documented target | Selection boundary |
| --- | --- | --- |
| EZ-Writer | EZ-Flash I / II | Match the original cartridge and driver. |
| EZ-Writer2 | EZ-Flash III | Do not infer I/II support from the numeral. |
| EZ-Writer3 | I / II or III | The original package uses `EZ_MODE.exe` to select its working mode. |

Source: [manufacturer writer FAQ, November 15, 2005](http://web.archive.org/web/20060222131415id_/http://www.ezflash.cn:80/en/article.asp?id=11). Its combined driver was included with EZClient 3.20 and EZ3 Manager 2.08. This establishes the historical matrix; it does not qualify current Windows, arbitrary USB passthrough or an unidentified third-party writer. Early PowerStar board-specific drivers remain a separate issue in the [II model reference](../Models/GBA/2003_EZ-Flash_II.md#20219).

The similarly named **EZ2Writer 1.01 application** is a different identification problem: its 2003 announcement explicitly targets II cartridges and excludes I. Early I Classic/Transparent software also had separate branches before a unified client. The later physical-writer table does not override those application-version limits. Read the [I/II client history](../Models/GBA/Kernel_Updates/2001_EZ-Flash_Advance.md) and [I software requirements](../Models/GBA/2002_EZ-Flash_I.md#20119) before selecting an old package.

Read and preserve existing saves with the matching client before a write, format, driver migration or battery change. If the client reports the wrong capacity or cannot read the cartridge reliably, stop before writing and consult its exact hardware/software branch. The [community II Writer profile](../Resources/Community/EZFlash_II_Writer.md) documents its narrower tested alternative.

<a id="0407"></a>
## [0407] Original Omega: fit the DS Lite cover

The original Omega has an alternative low-profile cover for a DS Lite's GBA slot. This procedure applies to that original product and its matching covers. Check the [Omega identification reference](../Models/GBA/2018_EZ-Flash_Omega.md#20605) first.

1. Finish saving and backup, power off the console, then remove the cartridge and microSD card.
2. Work on a clear surface where the small rear screw cannot roll away. Remove it with a fitting small Phillips screwdriver.
3. Release the shell's sliding clips gently. Inspect how the halves engage; do not force them straight apart against the clips.
4. Fit the matching low-profile cover with the PCB seated in its locating points. Keep the board's orientation and component clearance consistent with the original assembly.
5. Check that the microSD opening, contact edge, clips and screw post align without pressure.
6. Refit the screw snugly. Stop if the shell will not close normally; force can damage the case or board.
7. Confirm the card inserts freely, then test detection and one disposable save cycle in the DS Lite.

The sliding clips and central screw are described in [Tom White's firsthand April 2018 inspection](https://gbatemp.net/threads/ezflash-omega-gba-flash-cart-in-house-at-gbatemp.500357/page-9). The [retailer's setup steps](https://www.ezflashomega.com/pages/EZ-Flash-Omega-Setup.html?fullSite=1) corroborate the single Phillips screw, PCB seating and aligned microSD opening. Exact driver size, slide direction and torque were not established. Keep the full-height cover for consoles requiring the GBA cartridge form factor.
