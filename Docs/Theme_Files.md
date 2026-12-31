<a id="1000"></a>
# [1000] Themes and thumbnails

[Return to Index](../README.md) | [Previous Section](../Tutorials/Cheats.md) | [Next Section](Recommended_Tools.md)

Applicable models: features differ by stock/custom kernel. Related: [theme creation](../Tutorials/Creating_Themes.md), [thumbnails](../Tutorials/Creating_Thumbnails.md), [comparisons](Comparisons.md). Reviewed 2026-12-29.

<a id="1001"></a>
## [1001] Identify what “theme” means

| Family | What can be established | Installation boundary |
| --- | --- | --- |
| Original Omega | Open kernel source and SimpleLight custom builds | The themed build is a kernel update, not a stock `.skn` file. |
| Original DE Rev A/B | Open kernel source; SimpleDE and derivative builds | Use a build explicitly supporting original DE and its required firmware. |
| Air / DE B | Separate update files and hardware | Compatibility with old Omega/DE themes is not established. Never rename a custom kernel to force it. |
| IV / Reform | Historical kernel skinning workflows | Assets are packaged into a model-compatible loader. Check the release instructions. |
| V / V Plus / Vi | Skin assets depend on the kernel branch: early `shell/`, later `moonshl/` or `EZ5Shell/` packages | Use that release's layout and instructions; DS assets are distinct from GBA kernels. |
| Parallel | Wood-derived menu assets | Follow the current Parallel package's skin layout; do not use an unrelated R4 kernel. |
| Junior | Stock versus community-kernel presentation differs | Replacing `ezgb.dat` changes software; choose a Junior-specific release. |
| I / II / III / 3-in-1 | No common removable `.skn` interface established | Early clients/menus and the 3-in-1's Slot-1 controller are different systems. |

The former guide invented a common `THEMES/default.skn` loader, a Python `build-skin.py` workflow, and DS-sized 256×192 graphics for GBA. Those instructions are withdrawn. GBA display resolution is 240×160. Source: [GBATEK](https://problemkaputt.de/gbatek.htm), [Omega kernel](https://github.com/ez-flash/omega-kernel), [DE kernel](https://github.com/ez-flash/omega-de-kernel).

[Torii](../Resources/Community/Torii.md) is another original-DE custom kernel with its own artwork and light/dark interface. Its current hardware qualification is narrower: author-tested Rev B/LX16/FW7, a Rev A failure/hold-off notice, and no blue DE B support. Its `.bin` artwork and save directories are separate from both stock BMP thumbnails and Simple's layout.

<a id="1002"></a>
## [1002] Install a custom kernel carefully

1. Make a complete card backup, including pending saves and original update file.
2. Identify the exact product and original firmware requirements. Read the custom build's README and release notes.
3. Preserve its documented directory structure. Simple commonly places saves, thumbnails, patch cache, and RTS under `SYSTEM/`; do not move files based solely on another theme's screenshots.
4. Install only its model-matched binary by the documented update method.
5. Confirm the menu, save location, and one disposable test save. Keep the stock kernel ready for reverting.
6. To revert, restore stock files and stock save locations, then install the proper stock package. Verify backup completion before switching again.

SimpleDE's developer instructions require the official kernel for low-level firmware updates. A custom menu reporting an old kernel label does not automatically prove its embedded firmware is current. Sources: [Sterophonick SimpleLight](https://github.com/Sterophonick/SimpleLight), [SimpleDE](https://github.com/Sterophonick/omega-de-kernel), [author's original thread](https://gbatemp.net/threads/new-theme-for-ez-flash-omega.520665/).

<a id="1003"></a>
## [1003] Thumbnails are separate from themes

Stock Omega-family game thumbnails are selected by a GBA header game code and a structured `IMGS` path, not by arbitrary ROM filenames. The [thumbnail tutorial](../Tutorials/Creating_Thumbnails.md) documents the specific stock bitmap format. A custom kernel may add different image formats; those do not become stock features.

A `.bps` file is a patch. It is not a bitmap. A 40×56 8-bit file placed beside a wrapper is not a verified stock Omega thumbnail procedure. Preserve older examples as historical observations until their exact kernel and format are established.
