<a id="1020"></a>
# [1020] Creating stock GBA-family thumbnails

[Return to Index](../README.md) | [Previous Section](Creating_Themes.md) | [Next Section](../Docs/Recommended_Tools.md)

Applicable models: reviewed stock original Omega, original DE, Air and separate blue DE B loaders. Custom kernels can use different formats and lookup rules. Format review: 2026-12-29; Thumbmaker artifact follow-up: 2026-12-30.

For example, [Torii artwork](../Resources/Community/Torii.md#16906) uses converted `.bin` assets and a different directory/lookup scheme. Its 80×80 display box does not make the stock BMP recipe below compatible with Torii.

<a id="1021"></a>
## [1021] Verified stock lookup and format

The [original Omega loader](https://github.com/ez-flash/omega-kernel/blob/ea5cc4efd23fb03d7bc718dbbc471b85b50ca457/source/ezkernel.c) reads four header bytes at `0xAC`, constructs `/IMGS/<first>/<second>/<code>.bmp`, and requests `0x4B38` (19,256) bytes. Reviewed official [Air](https://github.com/ezflash-team/ezairkernel/blob/ceab997cce40f87d99e03dd807818520c577b00a/source/ezkernelnew.c) and [BLUE](https://github.com/ezflash-team/ezbluekernel/blob/109f1a050d9c35008379ce61ae40d05dc528c614/source/ezbluekernel.c) source uses the same lookup and read size. These are stock loader rules, not a generic requirement for every artwork tool.

The renderer starts pixel data at byte **54** (`0x36`) and consumes **120 × 80 × 2 = 19,200 bytes**. Thus 19,254 bytes cover the header and pixels it consumes. The inspected read routine does not reject a file merely because it is two bytes shorter than its requested read. [Drumaster's original thread](https://gbatemp.net/threads/creating-your-own-thumbnails-for-the-ez-flash-omega-firmware.510210/), post #5, itself notes Thumbmaker output of 19,254 bytes versus a 19,256-byte Photoshop example. That historical observation was not a hardware test of every output.

| Field | Stock format / lookup |
| --- | --- |
| Dimensions | 120×80 pixels |
| Pixel payload | 19,200 bytes, two bytes per pixel |
| Header and pixels consumed | 54-byte header plus 19,200-byte pixel payload: 19,254 bytes |
| Loader read request / historical example | 19,256 bytes; not a strict exact-length acceptance test |
| Container | Specific 16-bit BMP layout with GBA-compatible color packing/channel order |
| Name | Four-byte GBA game code plus `.bmp` |
| Path example | Game code `BPRE`: `/IMGS/B/P/BPRE.bmp` |
| View | Toggle thumbnail view using the loader's documented SELECT control |

A conventional RGB565 export or a 24-bit editor default can have the wrong packing/header. Use the thumbnail-specific tool or reproduce the documented conversion exactly. File length alone does not establish the pixel offset, color channels or row order. A larger BMP header can shift every pixel even when the dimensions are correct.

<a id="1022"></a>
## [1022] Make and install one image

1. Back up the card and existing thumbnail. Use your own artwork or artwork you have permission to use.
2. Read the game code without modifying the ROM. A hex viewer at `0xAC` or a documented header tool can display it.
3. Use Axel-MaV's [original EZ Omega Thumbmaker WIP attachment](https://gbatemp.net/attachments/ezo-thumbmaker_wip-zip.134931/), or the documented manual conversion process. Static metadata identifies a Windows WinForms utility targeting .NET Framework 4.5.2; a tested current Windows/runtime configuration was not established.
4. Produce a 120×80 image in the required layout. Verify its actual byte length and preview the color channels.
5. Create the two subdirectories and copy the image using the four-character code.
6. Safely eject, boot the correct kernel, enable thumbnail view, and select the game.
7. If absent, test a known-good image from the manufacturer's pack, then inspect the path and actual header code.

The original tool and method remain attributed to Drumaster, Axel-MaV, kuwanger, and EZ-Flash2. [Manufacturer pack location](https://www.ezflash.cn/zip/IMGS.zip) is recorded even when automated access fails. Do not substitute an unauthorised mirror.

<a id="1023"></a>
## [1023] Homebrew, hacks, and GB/GBC wrappers

A hack may retain the base game's code and therefore display the base game's image. Changing a code can also affect cheat/patch matching. Work only on a copy and recompute the header check with a documented tool such as [devkitPro gbafix](https://github.com/devkitPro/gba-tools) if the project requires it.

These GBA header fields are different from the file's name:

| Byte offsets | Field | Length |
| --- | --- | --- |
| `0xA0` through `0xAB` | Internal game title | Up to 12 ASCII bytes |
| `0xAC` through `0xAF` | Game code used by the stock thumbnail lookup | Four ASCII bytes |
| `0xB0` through `0xB1` | Maker code | Two ASCII bytes |

Source: [GBATEK, GBA Cartridge Header](https://problemkaputt.de/gbatek.htm#gbacartridgeheader). Reading these fields does not require modifying them. A renamed file retains its internal game code.

A compiled Goomba `.gba` wrapper uses its GBA header for stock thumbnail lookup. Raw GB/GBC files and custom kernels may follow different behavior. The old instructions for a 40×56 8-bit image beside the wrapper were not tied to a verified stock loader, so they are not a supported stock procedure.

The earlier guide's header screenshot and successful thumbnail example are preserved for historical context:

![Original guide header editing example](https://github.com/user-attachments/assets/0e64c737-afcd-4966-9c16-4a4e3941d242)

![Original guide thumbnail example](https://github.com/user-attachments/assets/6e491d40-5f12-4bf0-a411-7c3c8dbb85eb)

These user-contributed images do not establish a universal format or tool defect. The earlier blanket claim that RHEA necessarily breaks ROMs was not backed by a reproducible, versioned test.

<a id="1024"></a>
## [1024] Historical Photoshop CC 2017 conversion

Drumaster's original screenshots document this specific manual method. It is useful when that editor is already available; another editor must produce the same byte layout rather than merely a file called BMP.

1. Prepare your own **120×80** artwork.
2. In Channel Mixer, set output **Red** to **R=0%, G=0%, B=100%**. Set output **Blue** to **R=100%, G=0%, B=0%**. Leave Green unchanged. This exchanges red and blue for the direct GBA pixel-copy path.
3. Save BMP using **Windows**, **16 Bit**, and **Flip row order** checked, as shown in the author's actual options screenshot. An additional Advanced Modes selection was not established by that screenshot and is not invented here.
4. Verify a **54-byte pixel offset**, **two bytes per pixel**, and pixel rows ordered **top to bottom**. The loader copies rows directly; it does not perform a normal BMP decoder's row inversion. The original Photoshop example is 19,256 bytes, while the consumed header and pixels total 19,254.
5. Install at the game-code path and inspect orientation and colors on the exact stock loader. Preserve the source artwork and original thumbnail while testing.

Original reference views: [Red channel settings](http://web.archive.org/web/20180905165328id_/http://lajulie.free.fr/channel_mixer_R.jpg), [Blue channel settings](http://web.archive.org/web/20180905165330id_/http://lajulie.free.fr/channel_mixer_B.jpg), [BMP options](http://web.archive.org/web/20180905165335id_/http://lajulie.free.fr/bmp_options.jpg). These are recovered source screenshots, not recreated controls. The original [tutorial and attribution](https://gbatemp.net/threads/creating-your-own-thumbnails-for-the-ez-flash-omega-firmware.510210/) remain authoritative for its historical method. Custom artwork renderers in DS Style/DSSMM have separate requirements.
