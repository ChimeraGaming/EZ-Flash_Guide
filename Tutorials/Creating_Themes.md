<a id="1010"></a>
# [1010] Creating and maintaining a theme

[Return to Index](../README.md) | [Previous Section](../Docs/Theme_Files.md) | [Next Section](Creating_Thumbnails.md)

Applicable models: source-based original Omega and original DE custom kernels; other loaders need their own tools. Related: [software directory](../Docs/Recommended_Tools.md), [theme support](../Docs/Theme_Files.md). Reviewed 2026-12-29.

[1011 Source selection](#1011) | [1012 Readable menus](#1012) | [1013 Installation and revert](#1013) | [1014 Versioned Simple workflow](#1014) | [1015 Icons and output verification](#1015)

<a id="1011"></a>
## [1011] Work from the intended kernel source

The original developer's source and build instructions are the specification. [SimpleLight](https://github.com/Sterophonick/SimpleLight) targets Omega; [SimpleDE](https://github.com/Sterophonick/omega-de-kernel) targets original DE. These are different build targets. They do not establish support for Air or DE B.

1. Record the repository, commit, hardware target, and build prerequisites.
2. Make a separate working copy and obtain the stated devkitPro/devkitARM/libgba toolchain.
3. Build the unchanged project first. If it does not build, resolve toolchain compatibility before editing assets.
4. Find the project's graphics and palette definitions. Keep the dimensions, pixel ordering, palette constraints, and expected generated C data.
5. Change one asset or color at a time. Build with the project's own Makefile or batch instructions.
6. Label the output with target and commit in your release notes. Keep the actual update filename required by that hardware.

There is no verified generic `.skn` compiler in this guide. Do not run a guessed command or install an unknown kernel to test appearance.

<a id="1012"></a>
## [1012] Design for readable menus

Use strong text/background contrast, visible selection and disabled states, and recognizable focus. Check long filenames, accented characters, counters, dialog boxes, save warnings, and both help/settings screens. Avoid placing essential information solely in color. GBA assets must fit 240×160 output, not a DS screen.

A successful compile checks syntax and linking, not hardware safety or readability. If you test on hardware, record cartridge revision, firmware, console, theme commit, and save workflow. Do not claim testing you have not performed.

<a id="1013"></a>
## [1013] Install and revert

Before installation, complete pending save backup and copy the card. Follow [custom-kernel installation](../Docs/Theme_Files.md#1002). Keep a known-working stock kernel and unmodified saves. A blank menu after theming should first be investigated by reverting the correct kernel and restoring its directory layout. Do not erase NOR or reformat the only card merely to change graphics.

Preserve the source project's license and credits, including EZ-FLASH, Sterophonick, Kuwanger/PogoShell, veikkos, and other contributors named by the selected source. The complete [author's skinning article, recovered April 14, 2025 capture](http://web.archive.org/web/20250414023729id_/https://atapi.space/site/projects/atlantis/howtoskinsimple), was checked against the pinned source and scripts below. Its old installer version is historical; the source revisions and local toolchain still need to match.

<a id="1014"></a>
## [1014] Versioned historical Simple build workflow

This walkthrough describes Atapi/Sterophonick's recovered article and source inspected on 2026-12-29. It is a documented Windows workflow, not a reproduced build or hardware test. Preserve the selected revision and an unchanged working copy; later releases can change assets or packaging.

| Target | Reviewed source revision | Editable theme directories | Pinned default output |
| --- | --- | --- | --- |
| Original OMEGA, SimpleLight | [`98604452`, March 19, 2026](https://github.com/Sterophonick/SimpleLight/commit/986044529549f6e6f776d10f547f729dba4704f6) | `source/images/dark/` and `source/images/light/` | Makefile copies the built GBA image to `ezkernel.bin` |
| Original DE Rev.A/Rev.B, SimpleDE | [`b3cb2b49`, March 19, 2026](https://github.com/Sterophonick/omega-de-kernel/commit/b3cb2b49b313b4e9bae482057e5366c5bb3a515e) | `images/dark/` and `images/light/` | Makefile builds `<checkout-folder>.gba`; the author's install filename is `ezkernelnew.bin` |

1. Obtain the selected source in a path without spaces. Adjust the project's hardcoded `DEVKITPRO`, `DEVKITARM`, `LIBGBA` and `PATH` settings to the installed GBA toolchain, then build an unchanged copy first. The two pinned `build.bat` scripts reference different historical MSYS directory names; copying those paths without checking can fail. [SimpleLight script](https://github.com/Sterophonick/SimpleLight/blob/986044529549f6e6f776d10f547f729dba4704f6/build.bat), [SimpleDE script](https://github.com/Sterophonick/omega-de-kernel/blob/b3cb2b49b313b4e9bae482057e5366c5bb3a515e/build.bat).
2. Edit existing background BMPs in the chosen `dark` or `light` folder, retaining each asset's dimensions and purpose. In `source/draw.h`, select the corresponding dark/light define. Both reviewed trees begin with `#define DARK`; the author's light workflow replaces it with `#define LIGHT`.
3. Match UI colors in `source/ezkernel.c` for SimpleLight or `source/ezkernelnew.c` for SimpleDE. The author identifies `gl_color_selected` and nearby color definitions. Their RGB components range from 0 to 31, not 0 to 255. Keep save/error messages readable.
4. Read `Grit/Readme.txt`, provide the required Grit files, and run `Grit/Build Skin Files.bat` in the working copy. Its first run creates `Config.ini`; select the correct folder before running it again. The actual source roots are different:

```ini
; SimpleLight, choose dark or light
Skin_Folder=..\source\images\dark
Image_Folder=..\source\images
```

```ini
; SimpleDE, choose dark or light
Skin_Folder=..\images\dark
Image_Folder=..\images
```

The scripts process BMPs through Grit as 16-bit bitmap C data, replace generated headers and rebuild `image_sizes.h`. They do not compile a `.skn` archive. Keep edits in a disposable source copy because generated headers are overwritten. [Pinned SimpleLight converter](https://github.com/Sterophonick/SimpleLight/blob/986044529549f6e6f776d10f547f729dba4704f6/Grit/Build%20Skin%20Files.bat), [pinned SimpleDE converter](https://github.com/Sterophonick/omega-de-kernel/blob/b3cb2b49b313b4e9bae482057e5366c5bb3a515e/Grit/Build%20Skin%20Files.bat).

<a id="1015"></a>
## [1015] Export icons, verify the output and install by target

For the separate file-type icons, the author uses [Usenti](https://www.coranac.com/projects/usenti/) and its GBA-source exporter. The original [export-settings screenshot](https://github.com/Sterophonick/atapi.space/blob/main/assets/img/projects/gba/simple/guide_26.png), visually checked for this review, shows Gfx enabled, **bitmap (GBA)**, **16 bpp**, compression **none**, and C output, with map and palette exports disabled. Preserve the icon's size; the reviewed `icon_EXE` is 16 by 14 pixels.

The documented icon sequence is to export C source, retain a backup of the old header, rename the new `.c` to `.h`, and match the array name expected by the kernel. For `icon_EXE`, remove an exporter-added `Bitmap` suffix and use `gImage_icon_EXE`. The tracked header confirms this symbol and a 448-byte uncompressed payload. Apply only the corresponding symbol to each icon. [Pinned original icon header](https://github.com/Sterophonick/omega-de-kernel/blob/b3cb2b49b313b4e9bae482057e5366c5bb3a515e/images/icon_EXE.h).

Rebuild after asset conversion, read the build log and identify the actual output. SimpleLight's pinned Makefile explicitly creates `ezkernel.bin`; SimpleDE's pinned Makefile creates a folder-named `.gba`. The recovered author article explicitly assigns **`ezkernelnew.bin` to original DE**. Its repository README retains copied original-OMEGA naming text, so that line alone is insufficient installation evidence. [SimpleLight Makefile](https://github.com/Sterophonick/SimpleLight/blob/986044529549f6e6f776d10f547f729dba4704f6/Makefile), [SimpleDE Makefile](https://github.com/Sterophonick/omega-de-kernel/blob/b3cb2b49b313b4e9bae482057e5366c5bb3a515e/Makefile), [author's installation section](http://web.archive.org/web/20250414023729id_/https://atapi.space/site/projects/atlantis/howtoskinsimple#Compiling).

Finish pending save backup, preserve the whole card and follow [installation/revert safeguards](#1013). Put only the correctly identified output at root under its target's updater name, then use the documented `R`-boot update. SimpleDE requires the stock official kernel for low-level FPGA firmware updates. Source assets, generated data, kernel replacement and FPGA firmware are separate steps. No successful build, update or rollback on hardware is claimed by this documentation review.
