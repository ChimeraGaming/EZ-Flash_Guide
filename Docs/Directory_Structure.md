<a id="0600"></a>
# [0600] microSD cards and file structure

[Return to Index](../README.md) | [Previous Section](Firmware.md) | [Next Section](Save.md)

Applicable models: removable-storage carts; I/II/III have onboard storage and linker workflows. Related: [setup](Setup.md), [storage comparisons](Comparisons.md). Reviewed 2026-12-30.

<a id="0601"></a>
## [0601] Filesystem and capacity choices

| Family | Documented starting point | Important qualification |
| --- | --- | --- |
| Omega / original DE | 4-128 GB; FAT32 at 32 GB and below, 32 KiB allocation; exFAT above 32 GB, allocation at least 32 KiB | Manual wording overlaps its 32 GB boundary. Use FAT32 for a 32 GB card as the documented baseline; do not infer a universal boundary for all products. |
| Air / DE B | Follow that product's manual and current package | Shared family appearance is not proof that an arbitrary card size or cluster setting works. |
| Junior | FAT32; older official guidance specifies 4-32 GB | The November 27, 2026 FW6 replacement has reproduced loading corruption with clusters of 32 KiB or larger. Use its exact workaround; larger-card community tests do not change the older official capacity limit. |
| Parallel | Manufacturer manual: 4–32 GB microSDHC, FAT32, 32 KiB allocation units | No SDXC/exFAT support is established; do not import Junior FW6's different cluster-size workaround. |
| Original IV miniSD | Legacy standard-capacity card / FAT16; newer kernels add SDHC handling on supported hardware | Distinguish original miniSD, microSD revision, and Lite variants. |
| Reform | microSD; IV-family kernel | Use the verified kernel requirements in its model page. |
| V / New Year Edition | Standard-capacity microSD, 2 GB or smaller | Do not assume SDHC because V Plus supports it. |
| V Plus / Vi | Historical SDHC support through 32 GB | Larger capacities Unknown; kernel-specific limits remain relevant. |
| 3-in-1 | No onboard removable card | Storage is in the companion Slot-1 device. |

Sources: [DE manual](https://www.ezflash.cn/omegade-en.pdf), [Junior FW6 test](https://github.com/lukesau/ezgb/issues/18), and the source lists on each [model page](../Models/README.md). This table is a selection aid, not an endorsement of capacities outside documented limits.

The earlier blanket claim “exFAT is unsupported” was wrong for Omega/DE. The earlier universal 64 KiB allocation advice was unsupported. NTFS support is not documented for these stock loaders. A faster speed-class label does not fix wrong formatting or a defective card.

<a id="0602"></a>
## [0602] Stock folder layouts

These are examples, not interchangeable installation packages. The kernel filename is placed directly at the root; optional directories come from the correct product download.

```text
Omega card:
/
|-- ezkernel.bin
|-- GBA/
|   +-- Example.gba
|-- SAVER/
|   +-- Example.sav
|-- CHEAT/          optional official library
|-- IMGS/           optional official thumbnails
|-- RTS/            created/used by supported addon features
+-- PATCH/          loader patch cache where used

Original DE: replace the update file with ezkernelnew.bin
Separate DE B: use ezbluekernel.bin
Air: use ezairkernel.bin; do not infer RTS/sleep from this Omega example
```

```text
Junior card:
/
|-- ezgb.dat
|-- GB/
|   +-- Example.gb
+-- SAVER/
    +-- Example.sav

Parallel card:
/
|-- EZDS.dat
|-- __ezds/
+-- NDS/
    |-- Example.nds
    +-- Example.nds.sav   inspected stock default; settings can change it
```

The inspected IV 2.05 binary uses `/SAVER`, although its bundled official quick tutorial says `SAVE`; retain this [documented source conflict](../Models/GBA/2005_EZ-Flash_IV.md#20423) when following historical instructions. Older client-generated filenames may differ from displayed long filenames. V-family loaders use their own package structure, older `moonshl/` or later `EZ5Shell/`, with historical `/SAVE/` and `/GBASAVE/` save locations. Vi before firmware v101 uses `ez5sys.bin`; v101 and later switch both hardware IDs to the 3.0 branch's `ez5isys.bin`. See each model's directory section rather than transplanting the Omega tree.

<a id="0603"></a>
## [0603] Custom kernels and file naming

Simple/SimpleDE can move `SAVER`, `IMGS`, `RTS`, and `PATCH` under `SYSTEM` and use a `PLUG` directory. Follow the selected package's own instructions. Repository folder-layout references: [SimpleLight](https://github.com/Sterophonick/SimpleLight), [SimpleDE](https://github.com/Sterophonick/omega-de-kernel). SimpleDE's README retains a copied original-Omega `ezkernel.bin` example; read the [filename qualification](../Resources/Community/Simple.md#1522) and [source-checked build handoff](../Tutorials/Creating_Themes.md#1015) before selecting the package's identified output and updater filename. Switching back to stock without restoring paths can make existing saves appear absent.

Use matching ROM and save basenames where required. If two games share a basename and the loader keeps all saves in one folder, rename copies consistently to avoid collisions. Preserve the original save and record any rename. Do not change an extension to “convert” a save or program.

Short paths and one test game are useful diagnostic controls. There is no source here establishing that every folder deeper than two levels corrupts saves. Directory limits are loader/version-specific; do not apply an old Omega listing limit to all carts.

<a id="0604"></a>
## [0604] Check storage without losing data

1. Complete any pending cartridge-to-card backup, then copy the card to another device.
2. Inspect actual capacity, filesystem, allocation size, free space, and root contents. A fake-capacity card can appear normal until later writes overlap earlier data.
3. Read-test copied files or use a reputable full-capacity verifier on an expendable empty card. A full write test is destructive to occupied space.
4. If a card is suspect, stop writing to it and work from a duplicate. Filesystem repair can change allocation tables; image/recover first if the data matters.
5. Test a spare known-good supported card before formatting the original.
6. Safely eject; power the console off before card removal.

The [SD Association formatter](https://www.sdcard.org/downloads/formatter/) uses the SD-standard filesystem for the capacity, not a cartridge-specific override. [Ridgecrop FAT32 formatter, authorized rehost](https://nintendohomebrew.com/guiformat) offers FAT32 formatting on Windows; explicitly verify the selected disk and required cluster size. Neither tool proves that a particular flashcart supports a card.

<a id="0605"></a>
## [0605] Sorting and large libraries

Start with a small verified collection. Some loaders display directory order rather than alphabetical order. [FATSort](https://fatsort.sourceforge.io/) can reorder FAT directory entries on supported operating systems. Back up first, unmount the volume as its manual requires, and identify the correct partition. A file-sort operation is not a save-repair tool.

Keep thumbnails and cheat libraries separate from game folders, maintain free space, and preserve package filenames. If the menu omits files, check extension filtering, archive extraction, directory limits, and card errors before blaming filename punctuation.
