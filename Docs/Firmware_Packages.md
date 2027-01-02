<a id="0530"></a>
# [0530] Recorded firmware, kernel and client packages

[Return to Index](../README.md#0000) | [Previous Section: firmware directory](Firmware.md) | [Next Section: storage](Directory_Structure.md) | [Related Guides: models](../Models/README.md)

This index makes 112 recorded package observations readable beside their original links. It covers retrieved archives and selected contents, not every release ever published. Repeated filenames can represent different captures or changed bytes. Some records are supporting manuals or source bundles; the total is not a count of installable kernels. Individual entries retain their inspection dates.

Observation IDs provide stable navigation locators; file comparisons use the separate full Archive SHA-256 recorded below.

[0531 Legacy GBA](#0531) | [0532 Modern GBA](#0532) | [0533 GB and DS](#0533) | [0534 Compare a download](#0534) | [0535 Limits and missing versions](#0535)

**Start with the [model-specific firmware directory](Firmware.md#0502).** Select the cartridge and hardware revision before choosing a file here. A matching filename or hash does not establish that a package is safe for another model. Community kernels have their own [project profiles](../Resources/Community/README.md). No firmware binary is rehosted in this repository.

<a id="0531"></a>
## [0531] Legacy GBA clients, loaders and source

[Detailed package records](../Resources/Research/Claims/legacy_packages.json). Use Ctrl+F for an exact filename. Original addresses and archive captures have different availability; a live request failure does not invalidate an independently inspected historical copy.

### `ez3manager205.zip` (observation 0943d7f02f79)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3manager205.zip) | [Recorded archive copy](http://web.archive.org/web/20060113153042/http://www.ezflash.cn:80/zip/ez3manager205.zip)

**Recorded archive size:** 4,427,126 bytes.

**Archive SHA-256:** `baf16704a93e93fe738bea2f45b51258f767c360c3a33692ef2b9382736e6cfa`

**Archive capture:** `20060113153042` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `sysbin/ez_flash.bin`; `sysbin/loader.bin`; `sysbin/GBACrusherCL.exe`; `sysbin/pictrans.exe`; `EZManager.exe`; `EZ-FLASH 3 Usage.mht`; `EZ-FLASH 3 说明书.mht`; `sysbin/RomBuildPro.rom`.

The detailed ledger retains all 25 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3manager208.rar` (observation 73df6b9f726b)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3manager208.rar) | [Recorded archive copy](http://web.archive.org/web/20060623102354/http://www.ezflash.cn:80/zip/ez3manager208.rar)

**Recorded archive size:** 4,022,586 bytes.

**Archive SHA-256:** `30171e129a7cd667502627d7b918e21e5e7fc6916b308b701eb7b473c86f383e`

**Archive capture:** `20060623102354` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez3manager208/sysbin/ez_flash.bin`; `ez3manager208/sysbin/loader.bin`; `ez3manager208/USB_Drivers/tusbez.bin`; `ez3manager208/USB_Drivers/tusbez3.bin`; `ez3manager208/EZManage.exe`; `ez3manager208/EZ_Mode.exe`; `ez3manager208/sysbin/GBACrusherCL.exe`; `ez3manager208/sysbin/pictrans.exe`.

The detailed ledger retains all 40 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3manager209.zip` (observation 1c9ed50faceb)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3manager209.zip) | [Recorded archive copy](http://web.archive.org/web/20060514204957/http://www.ezflash.cn:80/zip/ez3manager209.zip)

**Recorded archive size:** 4,672,683 bytes.

**Archive SHA-256:** `e8d9a641d47bdc8435069c43ce4dd7b9b49c970480c10d38fa1ad48c3904be59`

**Archive capture:** `20060514204957` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `sysbin/ez_flash.bin`; `sysbin/loader_GBA.bin`; `sysbin/loader_NDS.bin`; `USB_Drivers/tusbez.bin`; `USB_Drivers/TUSBEZ3.BIN`; `sysbin/GBACrusherCL.exe`; `sysbin/pictrans.exe`; `EZ_Mode.exe`.

The detailed ledger retains all 35 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Original 2006-02-20 final article ENid27 and 2006-03-14 revised article ENid29 both link this same URL. The May 2006 capture cannot prove untouched February bytes; see LEG-III-209-MUTABLE-URL.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3manager209beta3.zip` (observation f55534b8333d)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3manager209beta3.zip) | [Recorded archive copy](http://web.archive.org/web/20060116050846/http://www.ezflash.cn:80/zip/ez3manager209beta3.zip)

**Recorded archive size:** 4,655,261 bytes.

**Archive SHA-256:** `4bcc5a19fa7901007b1253bbcaaa056754ed8782f52d156406327940bf65abac`

**Archive capture:** `20060116050846` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `sysbin/ez_flash.bin`; `sysbin/loader_GBA.bin`; `sysbin/loader_NDS.bin`; `USB_Drivers/tusbez.bin`; `USB_Drivers/tusbez3.bin`; `EZManage.exe`; `sysbin/GBACrusherCL.exe`; `sysbin/pictrans.exe`.

The detailed ledger retains all 35 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3manager209beta4.rar` (observation e233fb8219dc)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3manager209beta4.rar) | [Recorded archive copy](http://web.archive.org/web/20060209001557/http://www.ezflash.cn:80/zip/ez3manager209beta4.rar)

**Recorded archive size:** 4,242,456 bytes.

**Archive SHA-256:** `50c8b28d58e2765aefd3874f4a6e1f4bb40df06f8d8bf384eb111cdad6b3b615`

**Archive capture:** `20060209001557` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez3manager209beta4/sysbin/ez_flash.bin`; `ez3manager209beta4/sysbin/loader_GBA.bin`; `ez3manager209beta4/sysbin/loader_NDS.bin`; `ez3manager209beta4/USB_Drivers/tusbez.bin`; `ez3manager209beta4/USB_Drivers/TUSBEZ3.BIN`; `ez3manager209beta4/EZManage.exe`; `ez3manager209beta4/EZ_Mode.exe`; `ez3manager209beta4/sysbin/GBACrusherCL.exe`.

The detailed ledger retains all 42 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3manager209fix.rar` (observation 1c1662e72d9d)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3manager209fix.rar) | [Recorded archive copy](http://web.archive.org/web/20060309224916/http://www.ezflash.cn:80/zip/ez3manager209fix.rar)

**Recorded archive size:** 365,725 bytes.

**Archive SHA-256:** `90a94afc77af54ac51c9d3affe489551829b0cc4d1247694e67377b45a48849e`

**Archive capture:** `20060309224916` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `EZManager.exe`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3manager210.zip` (observation 9f8a12f36d5b)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3manager210.zip) | [Recorded archive copy](http://web.archive.org/web/20060424124817/http://www.ezflash.cn:80/zip/ez3manager210.zip)

**Recorded archive size:** 3,749,212 bytes.

**Archive SHA-256:** `82ec939b0e5ffceac7670ad7c680b6bdfacc1586b431e68236dbd56c49a84da9`

**Archive capture:** `20060424124817` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `sysbin/ez_flash.bin`; `sysbin/loader_GBA.bin`; `sysbin/loader_NDS.bin`; `USB_Drivers/tusbez.bin`; `USB_Drivers/TUSBEZ3.BIN`; `EZManager.exe`; `sysbin/GBACrusherCL.exe`; `sysbin/pictrans.exe`.

The detailed ledger retains all 35 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3manager220.rar` (observation 9523a35cb73b)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3manager220.rar) | [Recorded archive copy](http://web.archive.org/web/20060615194703/http://www.ezflash.cn:80/zip/ez3manager220.rar)

**Recorded archive size:** 2,024,369 bytes.

**Archive SHA-256:** `9a6b558ef76cc723b8a463c054cacdb26d27f3e3f76445b83e762f09393488cc`

**Archive capture:** `20060615194703` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez3manager220/sysbin/ez_flash.bin`; `ez3manager220/sysbin/loader_GBA.bin`; `ez3manager220/sysbin/loader_NDS.bin`; `ez3manager220/USB_Drivers/tusbez.bin`; `ez3manager220/USB_Drivers/TUSBEZ3.BIN`; `ez3manager220/EZManager.exe`; `ez3manager220/EZ_Mode.exe`; `ez3manager220/sysbin/GBACrusherCL.exe`.

The detailed ledger retains all 35 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3manager222.rar` (observation 4dd8787a90fd)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn/zip/ez3manager222.rar) | [Recorded archive copy](http://web.archive.org/web/20110605040242/http://www.ezflash.cn/zip/ez3manager222.rar)

**Recorded archive size:** 2,122,970 bytes.

**Archive SHA-256:** `c3cc900dd9d65fc60b0aa84d4146d528af9320fc77c2f859f8dc7b8195398daa`

**Archive capture:** `20110605040242` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `sysbin/ez_flash.bin`; `sysbin/loader_GBA.bin`; `sysbin/loader_NDS.bin`; `USB_Drivers/tusbez.bin`; `USB_Drivers/TUSBEZ3.BIN`; `New_EZManage.exe`; `sysbin/GBACrusherCL.exe`; `sysbin/pictrans.exe`.

The detailed ledger retains all 34 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3managerv1.zip` (observation 5e808bbcfd0c)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3managerv1.zip) | [Recorded archive copy](http://web.archive.org/web/20060108201143/http://www.ezflash.cn:80/zip/ez3managerv1.zip)

**Recorded archive size:** 4,848,034 bytes.

**Archive SHA-256:** `aceaa3321d0b464e86e515c6a9afa9a296076639f4ba842ff6db3c258312f7b4`

**Archive capture:** `20060108201143` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `Sysbin/ez_flash.bin`; `Sysbin/loader.bin`; `temp/GBACrusherCL.exe`; `ar2cht.exe`; `EZ3Manager.exe`; `Sysbin/GBACrusherCL.exe`; `Sysbin/pictrans.exe`; `说明书/EZ-FLASH 3 说明书.mht`.

The detailed ledger retains all 24 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3managerv102.zip` (observation b2702d19001c)

**Recorded target:** Historical III manager/loader family; exact capacity, board, writer and modern host compatibility remain unqualified.

[Original address](http://www.ezflash.cn:80/zip/ez3managerv102.zip) | [Recorded archive copy](http://web.archive.org/web/20051226183244/http://www.ezflash.cn:80/zip/ez3managerv102.zip)

**Recorded archive size:** 3,914,722 bytes.

**Archive SHA-256:** `f28c1290e794f84eb496672f6fe0945ad4c00394269a9689d40a6d07b5d4b4a3`

**Archive capture:** `20051226183244` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `Sysbin/ez_flash.bin`; `Sysbin/loader.bin`; `Readme.txt`; `Sysbin/GBACrusherCL.exe`; `Sysbin/pictrans.exe`; `EzManage.exe`; `patchDLL.dll`; `ResCvt.dll`.

The detailed ledger retains all 21 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ez3pda_src.zip` (observation fc681ab47c1a)

**Recorded target:** Manufacturer-host EZ3PDA source/project bundle containing cached build artifacts; not a complete installable client, authenticated SDK 1.1 or board-qualified firmware release.

[Original address](http://www.ezflash.cn/zip/ez3pda_src.zip) | [Recorded archive copy](http://web.archive.org/web/20180905201054/http://www.ezflash.cn/zip/ez3pda_src.zip)

**Recorded archive size:** 1,102,098 bytes.

**Archive SHA-256:** `d611198146bede731e0270afe79739d76696ecf9c66aa935cb2e84ab7143ac12`

**Archive capture:** `20180905201054` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez3pda/asc126.h`; `ez3pda/asc1616.h`; `ez3pda/BGfunc.cpp`; `ez3pda/BGFunc.h`; `ez3pda/cmddefine.h`; `ez3pda/codepage.h`; `ez3pda/crt0_arm.s`; `ez3pda/dma.h`.

The detailed ledger retains all 61 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash and full manifest rechecked with installed 7-Zip and ZIP directory metadata. Source/project bundle includes 25 object files and one cached AXF build artifact. Only leading identification comments and narrow version labels were inspected in selected source prefixes; implementation and compiled-artifact contents were not analyzed. No code was built or executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ezc301.zip` (observation e19e25844f68)

**Recorded target:** Unified original EZClient family for I/II; driver, writer mode and supported board revisions are version-specific.

[Original address](http://www.ezflash.cn/zip/ezc301.zip) | [Recorded archive copy](http://web.archive.org/web/20050815141615/http://www.ezflash.cn/zip/ezc301.zip)

**Recorded archive size:** 2,521,762 bytes.

**Archive SHA-256:** `83aeb505994771527bef2fe00ae822206204de99bb4c7972e7b17a533b595f6c`

**Archive capture:** `20050815141615` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `Sysbin/ezback_LZ.bin`; `Sysbin/EZLoader.bin`; `Sysbin/ezlogo_LZ.bin`; `Sysbin/ez_flash.bin`; `Sysbin/goomba.gba`; `Sysbin/pceadvance.gba`; `Sysbin/pocketnes.gba`; `Sysbin/boma.exe`.

The detailed ledger retains all 26 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ezc312.zip` (observation 8d3c74befffd)

**Recorded target:** Unified original EZClient family for I/II; driver, writer mode and supported board revisions are version-specific.

[Original address](http://www.ezflash.cn:80/zip/ezc312.zip) | [Recorded archive copy](http://web.archive.org/web/20051224020640/http://www.ezflash.cn:80/zip/ezc312.zip)

**Recorded archive size:** 3,268,478 bytes.

**Archive SHA-256:** `f8763a0e22abe0fd53831301da712219754e33543d4836ad7dce9f34b9876b78`

**Archive capture:** `20051224020640` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `Sysbin/bb.bin`; `Sysbin/ezback_LZ.bin`; `Sysbin/EZLoader.bin`; `Sysbin/ezlogo_LZ.bin`; `Sysbin/ez_flash.bin`; `Sysbin/goomba.gba`; `Sysbin/pceadvance.gba`; `Sysbin/pocketnes.gba`.

The detailed ledger retains all 33 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ezc317.zip` (observation b504597c411a)

**Recorded target:** Unified original EZClient family for I/II; driver, writer mode and supported board revisions are version-specific.

[Original address](http://www.ezflash.cn:80/zip/ezc317.zip) | [Recorded archive copy](http://web.archive.org/web/20051224023811/http://www.ezflash.cn:80/zip/ezc317.zip)

**Recorded archive size:** 3,291,973 bytes.

**Archive SHA-256:** `bd5a67593b018234ba91b77c5b7e7fa4edb948e84c844699eda5a02f5535ba7f`

**Archive capture:** `20051224023811` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `Sysbin/bb.bin`; `Sysbin/ezback_LZ.bin`; `Sysbin/EZLoader.bin`; `Sysbin/EZLoader2.bin`; `Sysbin/ezlogo_LZ.bin`; `Sysbin/ez_flash.bin`; `Sysbin/goomba.gba`; `Sysbin/pceadvance.gba`.

The detailed ledger retains all 34 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ezc323.zip` (observation e36065d9497d)

**Recorded target:** Unified original EZClient family for I/II; driver, writer mode and supported board revisions are version-specific.

[Original address](http://www.ezflash.cn:80/zip/ezc323.zip) | [Recorded archive copy](http://web.archive.org/web/20060128060225/http://www.ezflash.cn:80/zip/ezc323.zip)

**Recorded archive size:** 2,987,951 bytes.

**Archive SHA-256:** `b9c24e3ced7c18dda002433d1ee3713128beb09bb81dcc72afae32ee97f70771`

**Archive capture:** `20060128060225` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `Sysbin/bb.bin`; `Sysbin/ezback_LZ.bin`; `Sysbin/EZLoader2.bin`; `Sysbin/EZLoader_GBA.bin`; `Sysbin/ezlogo_LZ.bin`; `Sysbin/EZNDSLoader.nds.gba`; `Sysbin/ez_flash.bin`; `Sysbin/goomba.gba`.

The detailed ledger retains all 37 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ezc324.rar` (observation d05053fe1322)

**Recorded target:** Unified original EZClient family for I/II; driver, writer mode and supported board revisions are version-specific.

[Original address](http://www.ezflash.cn:80/zip/ezc324.rar) | [Recorded archive copy](http://web.archive.org/web/20060209001904/http://www.ezflash.cn:80/zip/ezc324.rar)

**Recorded archive size:** 2,682,069 bytes.

**Archive SHA-256:** `ec47c6b909ad872aabc9cf664fe9e0633d3833635071aa7a85600892be6bf648`

**Archive capture:** `20060209001904` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezc324/Sysbin/bb.bin`; `ezc324/Sysbin/ezback_LZ.bin`; `ezc324/Sysbin/EZLoader2.bin`; `ezc324/Sysbin/EZLoader_GBA.bin`; `ezc324/Sysbin/ezlogo_LZ.bin`; `ezc324/Sysbin/EZNDSLoader.nds.gba`; `ezc324/Sysbin/ez_flash.bin`; `ezc324/Sysbin/goomba.gba`.

The detailed ledger retains all 44 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `ezc325.zip` (observation 2bc84400a4ce)

**Recorded target:** Unified original EZClient family for I/II; driver, writer mode and supported board revisions are version-specific.

[Original address](http://www.ezflash.cn:80/zip/ezc325.zip) | [Recorded archive copy](http://web.archive.org/web/20060616000941/http://www.ezflash.cn:80/zip/ezc325.zip)

**Recorded archive size:** 3,008,833 bytes.

**Archive SHA-256:** `c83db02ca3bc33ae18744fcb27277f761f0949d16c25914fc46b00aa095cea3e`

**Archive capture:** `20060616000941` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `Sysbin/bb.bin`; `Sysbin/ezback_LZ.bin`; `Sysbin/EZLoader2.bin`; `Sysbin/EZLoader_GBA.bin`; `Sysbin/ezlogo_LZ.bin`; `Sysbin/EZNDSLoader.nds.gba`; `Sysbin/ez_flash.bin`; `Sysbin/goomba.gba`.

The detailed ledger retains all 37 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture is an observed archival availability bound, not an original release date. ZIP member timestamps and PE version fields can be stale.

### `EZ4_20060508.zip` (observation e19c926d4e17)

**Recorded target:** Historical EZ4Client distribution; precise variant support depends on the original dated manual and loader.

[Original address](http://www.ezflash.cn:80/zip/EZ4_20060508.zip) | [Recorded archive copy](http://web.archive.org/web/20060615204101/http://www.ezflash.cn:80/zip/EZ4_20060508.zip)

**Archive SHA-256:** `49488cb103b844b99e275181c0fa2df41df934120cab523b8e7f5f524c2cd03a`

**Archive capture:** `20060615204101` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `moonshell.ds.gba`; `sysbin/ez_flash.bin`; `EZ4_Client.exe`; `sysbin/ROMLISTDS.txt`; `EZ4Patch.dll`; `SkinPPWTL.dll`; `unrar.dll`; `zlib.dll`.

The detailed ledger retains all 16 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename dates are not automatically original release days

### `EZ4_20070521.zip` (observation 976f33cf5bda)

**Recorded target:** Historical EZ4Client distribution; precise variant support depends on the original dated manual and loader.

[Original address](http://www.ezflash.cn/zip/EZ4_20070521.zip) | [Recorded archive copy](http://web.archive.org/web/20110605040217/http://www.ezflash.cn/zip/EZ4_20070521.zip)

**Archive SHA-256:** `59963865d101a294d53c8ea89a51706af964bfe31b69f1136978a91aa1cba404`

**Archive capture:** `20110605040217` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `sysbin/ez_flash.bin`; `EZ4_Client.exe`; `EZ4系列使用说明.mht`; `sysbin/ROMLISTDS.txt`; `EZ4loader070315.zip`; `EZ4Patch.dll`; `MONSTERHOUSE.sav`; `SkinPPWTL.dll`.

The detailed ledger retains all 19 recorded member names and any per-member fingerprints.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename dates are not automatically original release days

### `ez4_20170608.zip` (observation 67b7eb42d5b2)

**Recorded target:** Manufacturer EZ4 update family; no automatic transfer of compatibility to every Lite/Compact/Deluxe/Reform board.

[Original address](http://www.ezflash.cn/zip/ez4_20170608.zip) | [Recorded archive copy](http://web.archive.org/web/20180213234817/http://www.ezflash.cn/zip/ez4_20170608.zip)

**Archive SHA-256:** `eba71af30682c84ab2e18854c0d9eed4e8e5a343ec383c9689fa48e42b54ef2e`

**Archive capture:** `20180213234817` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename dates are not automatically original release days

### `ez4_20170615.zip` (observation 2f2db8107fe5)

**Recorded target:** Manufacturer EZ4 update family; no automatic transfer of compatibility to every Lite/Compact/Deluxe/Reform board.

[Original address](http://www.ezflash.cn/zip/ez4_20170615.zip) | [Recorded archive copy](http://web.archive.org/web/20180927125416/http://www.ezflash.cn/zip/ez4_20170615.zip)

**Archive SHA-256:** `f6128f211e2d19ca1852ce1f393fc3212bc23a14a03f06b7ec0fca4645372ace`

**Archive capture:** `20180927125416` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename dates are not automatically original release days

### `ez4_20170717.zip` (observation 4b7797327aad)

**Recorded target:** Manufacturer EZ4 update family; no automatic transfer of compatibility to every Lite/Compact/Deluxe/Reform board.

[Original address](http://www.ezflash.cn/zip/ez4_20170717.zip) | [Recorded archive copy](http://web.archive.org/web/20201109042912/http://www.ezflash.cn/zip/ez4_20170717.zip)

**Archive SHA-256:** `0a53f6579cf9dda0db7834a04a7b76f43d9bcb7cefe5457199266af6df304a71`

**Archive capture:** `20201109042912` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`; `ez4quicktutorial.html`; `KEYSET.CFG`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename dates are not automatically original release days

### `ez4_20171030.zip` (observation f9000a10759e)

**Recorded target:** Later EZ4 update family; original 2.04 announcement explicitly introduces Reform support. Exact earlier Lite-board qualification remains unverified.

[Original address](http://www.ezflash.cn/zip/ez4_20171030.zip) | [Recorded archive copy](http://web.archive.org/web/20180213234847/http://www.ezflash.cn/zip/ez4_20171030.zip)

**Archive SHA-256:** `478a780afa872bbd7f10beab85337fc20660b7c207b813ca4327ede64185a570`

**Archive capture:** `20180213234847` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`; `ez4quicktutorial.html`; `KEYSET.CFG`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename dates are not automatically original release days

### `ez4_update_20150108.zip` (observation 99edbdc06ff7)

**Recorded target:** Manufacturer EZ4 update family; no automatic transfer of compatibility to every Lite/Compact/Deluxe/Reform board.

[Original address](http://www.ezflash.cn/zip/ez4_update_20150108.zip) | [Recorded archive copy](http://web.archive.org/web/20150113225932/http://www.ezflash.cn/zip/ez4_update_20150108.zip)

**Archive SHA-256:** `64233505a3d2e050cf9ba8390f7051d513d0c0cebf6fd7df3f36ffeed30a6ce5`

**Archive capture:** `20150113225932` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename dates are not automatically original release days

### `ez4kernel_1.76.zip` (observation 59d04f62e253)

**Recorded target:** Manufacturer EZ4 update family; no automatic transfer of compatibility to every Lite/Compact/Deluxe/Reform board.

[Original address](http://ezflash.cn/zip/ez4kernel_1.76.zip) | [Recorded archive copy](http://web.archive.org/web/20160305005418/http://ezflash.cn/zip/ez4kernel_1.76.zip)

**Archive SHA-256:** `60179b9e4df616ae4ef85fce4c6404bffb7b0d441dbadbcdd255b0032eabea85`

**Archive capture:** `20160305005418` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename dates are not automatically original release days

### `ez4_20180104.zip` (observation 0967eb0a7f37)

**Recorded target:** Later EZ4 update family; original 2.04 announcement explicitly introduces Reform support. Exact earlier Lite-board qualification remains unverified.

[Original address](http://www.ezflash.cn/zip/ez4_20180104.zip) | [Recorded archive copy](http://web.archive.org/web/20180213233940/http://www.ezflash.cn/zip/ez4_20180104.zip)

**Archive SHA-256:** `046c0ea3deae8458c2855532ef228e147bfbf2cb0b58b1d612680705b30d491f`

**Archive capture:** `20180213233940` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`; `ez4quicktutorial.html`; `KEYSET.CFG`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Filename date and capture are not proof of first public release day

### `EZ4loader061010.zip` (observation eb396b27a955)

**Recorded target:** Manufacturer EZ4 update family; no automatic transfer of compatibility to every Lite/Compact/Deluxe/Reform board.

[Original address](http://www.ezflash.cn:80/zip/EZ4loader061010.zip) | [Recorded archive copy](http://web.archive.org/web/20061102213403id_/http://www.ezflash.cn:80/zip/EZ4loader061010.zip)

**Recorded archive size:** 785,821 bytes.

**Archive SHA-256:** `3ff857cb343a5c6d4e61722a3d35e9fa10c32ce72bfb2f663af270881334d95b`

**Archive capture:** `20061102213403` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Filename datecode, archive capture and original release day are distinct; changelog pairing requires original text

### `EZ4loader070315.zip` (observation 18e177234fbe)

**Recorded target:** Manufacturer EZ4 update family; no automatic transfer of compatibility to every Lite/Compact/Deluxe/Reform board.

[Original address](http://www.ezflash.cn/zip/EZ4loader070315.zip) | [Recorded archive copy](http://web.archive.org/web/20150113020041id_/http://www.ezflash.cn/zip/EZ4loader070315.zip)

**Recorded archive size:** 786,072 bytes.

**Archive SHA-256:** `0a0562bed4daef4704d55753c5a1644c3cb9f77f11f6a052dec3238c79e6562c`

**Archive capture:** `20150113020041` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Filename datecode, archive capture and original release day are distinct; changelog pairing requires original text

### `ez4kernel1.78.zip` (observation 4705cd7a6e7c)

**Recorded target:** Exact hardware target unverified from this one-file package alone; no bundled readme or compatibility manifest.

[Original address](http://www.ezflash.cn/zip/ez4kernel1.78.zip) | [Recorded archive copy](http://web.archive.org/web/20190129031927id_/http://www.ezflash.cn/zip/ez4kernel1.78.zip)

**Recorded archive size:** 364,412 bytes.

**Archive SHA-256:** `db9868086aa0f34a9fe30d94194ea986bd6958d5df417f2f3d8093ea56c256cb`

**Archive capture:** `20190129031927` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezfla_up.bin`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Capture and filename are not original release day

### `Client200aEng.rar` (observation de08f368ab9e)

**Recorded target:** Original I-era Client 2.00a beta branch; not the later II-only EZ2Writer application.

[Original address](http://www.ezflash.com.cn:80/download/Client200aEng.rar) | [Recorded archive copy](http://web.archive.org/web/20030409065805id_/http://www.ezflash.com.cn:80/download/Client200aEng.rar)

**Recorded archive size:** 73,708 bytes.

**Archive SHA-256:** `f12f1962648e69ac8775c48d5a2df1478da02b4069227c4acc46102e6ebca5d6`

**Archive capture:** `20030409065805` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `yy_English/BL.bin`; `yy_English/EZWriter.exe`.

**Inspection:** Archive hash rechecked; installed 7-Zip listed the archive and successfully extracted selected documents, PE resources and loader metadata. Selected-member CRC checks passed; no client, driver, loader or updater was executed.

**Limit:** Original Chinese/English entries date 2.00a beta February 15. The April capture and February 16 executable-member timestamp are distinct; neither proves untouched first-release bytes or runtime version.

### `ez3manager20.zip` (observation c6608ba67ea5)

**Recorded target:** Historical III PC manager and bundled loader distribution from Winsunx; compiled client labels identify 2.0. Exact capacity, PCB, writer and modern host compatibility remain unqualified.

**Recorded version labels:** kernel EZ3Manager 2.0 compiled client labels; static PE file/product version 1.0.0.1; firmware Bundled sysbin/loader.bin; public cartridge-OS version not established.

[Original address](http://www.winsunx.com:80/GBABACKUP/ez3manager20.zip) | [Recorded archive copy](http://web.archive.org/web/20051108220803id_/http://www.winsunx.com:80/GBABACKUP/ez3manager20.zip) | [Source page](http://web.archive.org/web/20050831080954id_/http://www.winsunx.com:80/indexgbabackuptools.php?mod=download)

**Recorded archive size:** 3,914,023 bytes.

**Archive SHA-256:** `a2df05f8bebaf3591188ce62bfa9903f63be096765daceea711c6b826cd922bf`

**Archive capture:** `20051108220803` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP; 1,778 entries, including 1,752 .cht files; no README/MHT member.

**File highlights:** `sysbin/loader.bin`; `EZManager.exe`.

**Inspection:** Retailer ZIP retained and full manifest listed. Only EZManager.exe and sysbin/loader.bin were read and ZIP-CRC checked; executable version resources and bounded compiled 2.0 labels were inspected statically. No unselected cheat, driver, media or implementation member was opened and no historical program or hardware was run.

**Limit:** The download-link page was captured August 31, 2005; actual ZIP bytes were captured November 8, 2005. Selected ZIP DOS times are February 5, 2005 09:48:50 for the EXE and February 3, 2005 13:19:42 for the loader, timezone unknown. Those timestamps and the separate February 4 manufacturer announcement do not authenticate untouched first-release bytes.

**Limit:** This is a retailer distribution, not manufacturer-host provenance or a recommended update. Compiled client 2.0 labels differ from stale PE 1.0.0.1; a numbered public OS version and universal compatibility remain unestablished. It is not evidence for a 2.06 or 2.21 payload. CRC validation covers two selected members only.

<a id="0532"></a>
## [0532] Modern GBA packages

[Detailed package records](../Resources/Research/Claims/modern_packages.json). Use Ctrl+F for an exact filename. Original addresses and archive captures have different availability; a live request failure does not invalidate an independently inspected historical copy.

### `omegade-B-F3K102.zip` (observation 911d5143f891)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition B

**Recorded version labels:** kernel 1.02; firmware 3.

[Original address](https://www.ezflash.cn/zip/omegade-B-F3K102.zip) | [Source page](https://www.ezflash.cn/download/)

**Recorded archive size:** 593,533 bytes.

**Archive SHA-256:** `4681b7ffffc006ed89813079c56b91a08d0efce37005e62ee0c8743f15b4cceb`

**Record checked:** 2026-12-29.

**File highlights:** `ezbluekernel.bin`.

**Inspection:** Static ZIP directory, member bytes, digests, version strings and published source resource-image equivalence. No execution, flashing, source build or hardware test.

**Limit:** ZIP member timestamps have no timezone and do not prove first public publication.

### `air20260929.zip` (observation cd7e6cf63402)

**Recorded target:** EZ-FLASH Air

**Recorded version labels:** kernel 1.06; firmware 5.

[Original address](https://www.ezflash.cn/zip/air20260929.zip) | [Source page](https://www.ezflash.cn/download/)

**Recorded archive size:** 561,698 bytes.

**Archive SHA-256:** `d58f37a35e213293b1bfff81258f2eedb2511979e36b9264a9bcf2995aa7c32d`

**Record checked:** 2026-12-29.

**File highlights:** `ezairkernel.bin`; `changelog.txt`; `更新履历.txt`.

**Inspection:** Static ZIP directory, member bytes, digests, version strings and published source resource-image equivalence. No execution, flashing, source build or hardware test.

**Limit:** ZIP member timestamps have no timezone and do not prove first public publication.

### `omegakernel20240905.zip` (observation 068329c4780f)

**Recorded target:** EZ-FLASH OMEGA

**Recorded version labels:** kernel 1.10; firmware 9.0.

[Original address](https://www.ezflash.cn/zip/omegakernel20240905.zip) | [Recorded archive copy](http://web.archive.org/web/20260602225245id_/https://www.ezflash.cn/zip/omegakernel20240905.zip) | [Source page](http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 724,511 bytes.

**Archive SHA-256:** `1e9c6e834aacbff6ef21f7892fec40efcfdf54dbdc538aae17f2877a501dcf85`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernel.bin`; `user manual.html`; `用户手册.html`.

**Inspection:** Actual ZIP bytes, member directory, member bytes/digests and relevant manual/changelog/version markers inspected. No execution, flashing, source build or hardware test.

**Limit:** Archive capture, filename date, ZIP member timestamps without timezone and source commit are separate from first public package availability.

### `omegade-k1.06-fw7.zip` (observation 98762128ba80)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition

**Recorded version labels:** kernel 1.06; firmware Rev.A 5 / Rev.B 7.

[Original address](https://www.ezflash.cn/zip/omegade-k1.06-fw7.zip) | [Recorded archive copy](http://web.archive.org/web/20260602225243id_/https://www.ezflash.cn/zip/omegade-k1.06-fw7.zip) | [Source page](http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 1,514,749 bytes.

**Archive SHA-256:** `cf3668f8e4244d51531bfc6d03df4a5a46c6e09d281aa82e000f32c7465aa881`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernelnew.bin`; `User Manual.pdf`; `使用说明书.pdf`.

**Inspection:** Actual ZIP bytes, member directory, member bytes/digests and relevant manual/changelog/version markers inspected. No execution, flashing, source build or hardware test.

**Limit:** Archive capture, filename date, ZIP member timestamps without timezone and source commit are separate from first public package availability.

### `air20250922.zip` (observation baecdec7c792)

**Recorded target:** EZ-FLASH Air

**Recorded version labels:** kernel 1.04; firmware 3.

[Original address](https://www.ezflash.cn/zip/air20250922.zip) | [Recorded archive copy](http://web.archive.org/web/20260602225259id_/https://www.ezflash.cn/zip/air20250922.zip) | [Source page](http://web.archive.org/web/20260602225210id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 550,817 bytes.

**Archive SHA-256:** `14a68e63f000c66dd6ecae3555faa5f0e2b44647f0477444b5aaaa45798bc5cb`

**Record checked:** 2026-12-30.

**File highlights:** `ezairkernel.bin`; `changelog.txt`; `更新履历.txt`.

**Inspection:** Actual ZIP bytes, member directory, member bytes/digests and relevant manual/changelog/version markers inspected. No execution, flashing, source build or hardware test.

**Limit:** Archive capture, filename date, ZIP member timestamps without timezone and source commit are separate from first public package availability.

### `ezode-B-F1K1.zip` (observation 4d16c0f9d6e6)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition B

**Recorded version labels:** kernel 1.00 literal; historical listing 1.0; firmware 1, filename and manufacturer listing attribution.

[Original address](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=164349403&fk=304dde) | [Source page](https://cn.ezflash.cn/)

**Recorded archive size:** 595,173 bytes.

**Archive SHA-256:** `85e648e9bcbe615ba8e23bbf8c70a7a452f3a79b97d132a32e7ed4e336361049`

**Record checked:** 2026-12-30.

**File highlights:** `ezbluekernel.bin`.

**Inspection:** Static ZIP directory, complete archive/member identities, relevant bilingual technical changelogs where present and exact printable version labels only. No execution, flashing, source build, disassembly, control-flow/protection inspection or hardware test.

**Limit:** Folder display date, dated filename and ZIP member timestamps without timezone are separate metadata and do not prove first public publication. Browser-supplied signed session links are intentionally omitted rather than guessed.

### `omegade-B-F2K101.zip` (observation 47c689297414)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition B

**Recorded version labels:** kernel 1.01 literal and maker changelog label; firmware 2, filename and manufacturer changelog attribution.

[Original address](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=164349403&fk=304dde) | [Source page](https://cn.ezflash.cn/)

**Recorded archive size:** 594,120 bytes.

**Archive SHA-256:** `76d05c65d5e1e671136efe8eb0280029bc88907456ca190e490d5db3820f6ce8`

**Record checked:** 2026-12-30.

**File highlights:** `ezbluekernel.bin`.

**Inspection:** Static ZIP directory, complete archive/member identities, relevant bilingual technical changelogs where present and exact printable version labels only. No execution, flashing, source build, disassembly, control-flow/protection inspection or hardware test.

**Limit:** Folder display date, dated filename and ZIP member timestamps without timezone are separate metadata and do not prove first public publication. Browser-supplied signed session links are intentionally omitted rather than guessed.

### `air20260630.zip` (observation 93adf2f7bc05)

**Recorded target:** EZ-FLASH Air

**Recorded version labels:** kernel 1.05; firmware 4, bundled changelog label.

[Original address](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d) | [Source page](https://cn.ezflash.cn/)

**Recorded archive size:** 552,908 bytes.

**Archive SHA-256:** `7b742e39396b8e4c31c0a90c4595a3e46afb1d949e38de1944b410354989bd5f`

**Record checked:** 2026-12-30.

**File highlights:** `ezairkernel.bin`; `changelog.txt`; `更新履历.txt`.

**Inspection:** Static ZIP directory, complete archive/member identities, relevant bilingual technical changelogs where present and exact printable version labels only. No execution, flashing, source build, disassembly, control-flow/protection inspection or hardware test.

**Limit:** Folder display date, dated filename and ZIP member timestamps without timezone are separate metadata and do not prove first public publication. Browser-supplied signed session links are intentionally omitted rather than guessed.

### `air20260630.zip` (observation bc70d08a30ee)

**Recorded target:** EZ-FLASH Air

**Recorded version labels:** kernel 1.05; firmware 4, bundled changelog label.

[Original address](https://www.ezflashomega.com/downloads/air20260630.zip) | [Source page](https://www.ezflashomega.com/pages/EZ-Flash-Air-Downloads.html)

**Recorded archive size:** 552,908 bytes.

**Archive SHA-256:** `7b742e39396b8e4c31c0a90c4595a3e46afb1d949e38de1944b410354989bd5f`

**Record checked:** 2026-12-30.

**File highlights:** `ezairkernel.bin`; `changelog.txt`; `更新履历.txt`.

**Inspection:** Static ZIP directory, complete archive/member identities, relevant bilingual technical changelogs where present and exact printable version labels only. No execution, flashing, source build, disassembly, control-flow/protection inspection or hardware test.

**Limit:** Folder display date, dated filename and ZIP member timestamps without timezone are separate metadata and do not prove first public publication. Browser-supplied signed session links are intentionally omitted rather than guessed.

### `omegakernel20210711.zip` (observation caa09b0e8b54)

**Recorded target:** EZ-FLASH OMEGA

**Recorded version labels:** kernel 1.08; firmware 8, contemporary manufacturer listing attribution.

[Original address](https://www.ezflash.cn/zip/omegakernel20210711.zip) | [Recorded archive copy](http://web.archive.org/web/20231007194311id_/https://www.ezflash.cn/zip/omegakernel20210711.zip) | [Source page](http://web.archive.org/web/20210715202452id_/http://www.ezflash.cn/download/)

**Recorded archive size:** 574,005 bytes.

**Archive SHA-256:** `70a83d45c4c9a2fded0a735a4d7cb14fae084bbd8fe1d5a7260ed3159118dd07`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernel.bin`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP/member identities, technical update readmes, already inspected identical manual bytes, exact printable kernel labels and relevant historical manufacturer checksum/revision passages. No source build, flashing, disassembly, control-flow/protection implementation inspection or hardware test.

**Limit:** Filename, ZIP member timestamps without timezone, source commit dates and capture times are separate observations, not proof of exact first publication.

### `omegakernel20210824.zip` (observation 22680dc93554)

**Recorded target:** EZ-FLASH OMEGA

**Recorded version labels:** kernel 1.09; firmware 9, historical manufacturer listing attribution.

[Original address](https://www.ezflash.cn/zip/omegakernel20210824.zip) | [Recorded archive copy](http://web.archive.org/web/20210831130436id_/https://www.ezflash.cn/zip/omegakernel20210824.zip) | [Source page](http://web.archive.org/web/20240904165004id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 573,956 bytes.

**Archive SHA-256:** `d02ee4c23a9381af3bc55760f187c181bbdbd9932c466b90f88d6a1f00a78775`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernel.bin`; `1.09 offset.txt`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP/member identities, technical update readmes, already inspected identical manual bytes, exact printable kernel labels and relevant historical manufacturer checksum/revision passages. No source build, flashing, disassembly, control-flow/protection implementation inspection or hardware test.

**Limit:** Filename, ZIP member timestamps without timezone, source commit dates and capture times are separate observations, not proof of exact first publication.

### `omegade k1.04-fw6.zip` (observation 5172ea76cf06)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition

**Recorded version labels:** kernel 1.04; firmware Rev.A 5 / Rev.B 6, historical manufacturer listing attribution.

[Original address](https://www.ezflash.cn/zip/omegade%20k1.04-fw6.zip) | [Recorded archive copy](http://web.archive.org/web/20240805151009id_/https://www.ezflash.cn/zip/omegade%20k1.04-fw6.zip) | [Source page](http://web.archive.org/web/20240502132810id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 1,511,341 bytes.

**Archive SHA-256:** `7990838848c2c3ed1d866013b1d1e3bb6f10067cf6ef3289775f74657a4e2ab6`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernelnew.bin`; `User Manual.pdf`; `使用说明书.pdf`.

**Inspection:** Complete ZIP/member identities, technical update readmes, already inspected identical manual bytes, exact printable kernel labels and relevant historical manufacturer checksum/revision passages. No source build, flashing, disassembly, control-flow/protection implementation inspection or hardware test.

**Limit:** Filename, ZIP member timestamps without timezone, source commit dates and capture times are separate observations, not proof of exact first publication.

### `omegade-k1.05-fw7.zip` (observation c02e0d76ac9c)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition

**Recorded version labels:** kernel 1.05; firmware Rev.A 5 / Rev.B 7, historical manufacturer listing attribution.

[Original address](https://www.ezflash.cn/zip/omegade-k1.05-fw7.zip) | [Recorded archive copy](http://web.archive.org/web/20240907060117id_/https://www.ezflash.cn/zip/omegade-k1.05-fw7.zip) | [Source page](http://web.archive.org/web/20240904165004id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 1,514,746 bytes.

**Archive SHA-256:** `39c6f274ffed3921520476518821bdf2295dd51721f4d248d6ab762fab33edd7`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernelnew.bin`; `User Manual.pdf`; `使用说明书.pdf`.

**Inspection:** Complete ZIP/member identities, technical update readmes, already inspected identical manual bytes, exact printable kernel labels and relevant historical manufacturer checksum/revision passages. No source build, flashing, disassembly, control-flow/protection implementation inspection or hardware test.

**Limit:** Filename, ZIP member timestamps without timezone, source commit dates and capture times are separate observations, not proof of exact first publication.

### `omegade1.03.zip` (observation 5eed17db61f3)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition

**Recorded version labels:** kernel 1.03; firmware 4, historical manufacturer listing attribution.

[Original address](https://www.ezflash.cn/zip/omegade1.03.zip) | [Recorded archive copy](http://web.archive.org/web/20210831130442id_/https://www.ezflash.cn/zip/omegade1.03.zip) | [Source page](http://web.archive.org/web/20210831130418id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 1,411,453 bytes.

**Archive SHA-256:** `9efe6c3d27eefd228ec2932b18caed1a989c376bf8a8273519f5d52094537c60`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernelnew.bin`; `User Manual.pdf`; `使用说明书.pdf`.

**Inspection:** Complete static ZIP/member identity, unchanged original manual comparison, exact printable K:1.03 text and relevant manufacturer release/revision wording only. No changed-region, runtime-code, implementation/control-flow/protection analysis, source build, flashing or hardware test.

**Limit:** ZIP member timestamps have no timezone; those, capture dates and filenames do not establish exact first publication.

### `omegade1.03-fw5.zip` (observation f72f09748d38)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition

**Recorded version labels:** kernel 1.03; firmware 5; manufacturer explicitly lists both original Rev.A and Rev.B.

[Original address](https://www.ezflash.cn/zip/omegade1.03-fw5.zip) | [Recorded archive copy](http://web.archive.org/web/20220223045229id_/https://www.ezflash.cn/zip/omegade1.03-fw5.zip) | [Source page](http://web.archive.org/web/20220123014034id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 1,513,949 bytes.

**Archive SHA-256:** `93af7164bc1c0fa0d08083ac38226523ea5eb111bb7d31fd1e555533b9b458b5`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernelnew.bin`; `User Manual.pdf`; `使用说明书.pdf`.

**Inspection:** Complete static ZIP/member identity, unchanged original manual comparison, exact printable K:1.03 text and relevant manufacturer release/revision wording only. No changed-region, runtime-code, implementation/control-flow/protection analysis, source build, flashing or hardware test.

**Limit:** ZIP member timestamps have no timezone; those, capture dates and filenames do not establish exact first publication.

### `omegade k1.03-fw6.zip` (observation 6844ed55d684)

**Recorded target:** EZ-FLASH OMEGA Definitive Edition

**Recorded version labels:** kernel 1.03; firmware Rev.A 5 / Rev.B 6, historical manufacturer listing attribution.

[Original address](https://www.ezflash.cn/zip/omegade%20k1.03-fw6.zip) | [Recorded archive copy](http://web.archive.org/web/20220327212519id_/https://www.ezflash.cn/zip/omegade%20k1.03-fw6.zip) | [Source page](http://web.archive.org/web/20240304081419id_/https://www.ezflash.cn/download/)

**Recorded archive size:** 1,510,157 bytes.

**Archive SHA-256:** `9624607970677eff383b9b742497d1b95f9412efbe105aef00ab1fea9ca36dc5`

**Record checked:** 2026-12-30.

**File highlights:** `ezkernelnew.bin`; `User Manual.pdf`; `使用说明书.pdf`.

**Inspection:** Complete ZIP/member identities, CRCs, exact printable version label, original publisher revision text and full manual equality. No execution, source build, flashing, disassembly or control-flow/protection implementation analysis.

**Limit:** March 27, 2022 capture, February 19 member timestamp without timezone and exact first publication are separate.

### `air20250729.zip` (observation e850a3d934b1)

**Recorded target:** EZ-FLASH Air

**Recorded version labels:** kernel 1.01; firmware Not separately identified in the bundled technical texts or static version label.

[Original address](https://www.ezflash.cn/zip/air20250729.zip) | [Recorded archive copy](http://web.archive.org/web/20250730234527id_/https://www.ezflash.cn/zip/air20250729.zip) | [Source page](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d)

**Recorded archive size:** 559,044 bytes.

**Archive SHA-256:** `9802f19d54c4c767850ffde32fd43c470b37d97b6ecef4ddf60be2ffee64f9cb`

**Record checked:** 2026-12-30.

**File highlights:** `ezairkernel.bin`; `changelog.txt`; `更新履历.txt`.

**Inspection:** Complete ZIP and technical-member identities/CRCs, bilingual changelog text and ordinary printable version labels/UI placeholders. No execution, source build, flashing, disassembly, control-flow/protection analysis or hardware test.

**Limit:** Filename July 29, updater member July 28, changelog members July 29 and actual July 30 capture are separate observations. ZIP times have no timezone and do not establish first publication/sale.

### `air20250802.zip` (observation 5f252792fc7b)

**Recorded target:** EZ-FLASH Air

**Recorded version labels:** kernel 1.02; firmware Not separately identified in the bundled technical texts or literal kernel label.

[Original address](https://gbatemp.net/attachments/air20250802-zip.566083/) | [Source page](https://gbatemp.net/threads/ez-flash-air-save-problem.675309/post-10840690)

**Recorded archive size:** 559,272 bytes.

**Archive SHA-256:** `0f35b39878952638103b450a5ba0a3bccd48e879b36ae4c341a34ea9606c6ce1`

**Record checked:** 2026-12-30.

**File highlights:** `ezairkernel.bin`; `changelog.txt`; `更新履历.txt`.

**Inspection:** Complete ZIP/member fingerprints and CRCs, bundled English and Chinese technical changelogs and literal K:1.02 label; independently reviewed. No execution, source build or hardware test.

**Limit:** Post displayed April 3, 2026; ZIP kernel member August 1, 2025 and changelog members August 2, 2025 without timezone. These metadata do not establish first release, first upload or immutable archive provenance.

**Limit:** Community archive provenance. Matching the kernel to the original manufacturer checksum does not establish whole-ZIP identity with the unretrieved publisher archive or immutable first-publication timing. Both changelogs give the ordinary R-at-power-on/A-prompt kernel update procedure but no explicit low-level firmware pairing, installed-source minimum, revision transition ladder or downgrade/recovery qualification. No updater execution, source build or hardware test.

### `omegakernel20180326.zip` (observation 138d29995acd)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.00; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.00 / firmware 2 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20180326.zip) | [Recorded archive copy](http://web.archive.org/web/20180903012516id_/http://www.ezflash.cn/zip/omegakernel20180326.zip)

**Recorded archive size:** 480,199 bytes.

**Archive SHA-256:** `2c32ed267e1c259afea64d419946c78f06fc6d3d73bc57b179598bde5cca0211`

**Archive capture:** `20180903012516` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 differs from the observed CDX digest; the received artifact is retained, with no explanation or untouched indexed/first-release authenticity inferred. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20180404.zip` (observation 1ea454901b62)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.01; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.01 / firmware 3 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20180404.zip) | [Recorded archive copy](http://web.archive.org/web/20180906103954id_/http://www.ezflash.cn/zip/omegakernel20180404.zip)

**Recorded archive size:** 549,056 bytes.

**Archive SHA-256:** `5b8233dc2509b45f2617d8459aeed1c9debd3870755faeee9cbd9a54ed379e65`

**Archive capture:** `20180906103954` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 differs from the observed CDX digest; the received artifact is retained, with no explanation or untouched indexed/first-release authenticity inferred. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20180404.zip` (observation 3e6722f76518)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.01; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.01 / firmware 3 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20180404.zip) | [Recorded archive copy](http://web.archive.org/web/20190425212517id_/http://www.ezflash.cn/zip/omegakernel20180404.zip)

**Recorded archive size:** 549,056 bytes.

**Archive SHA-256:** `5b8233dc2509b45f2617d8459aeed1c9debd3870755faeee9cbd9a54ed379e65`

**Archive capture:** `20190425212517` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 matches the observed CDX digest. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20180427.zip` (observation d306590d469c)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.02; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.02 / firmware 4 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20180427.zip) | [Recorded archive copy](http://web.archive.org/web/20180903015637id_/http://www.ezflash.cn/zip/omegakernel20180427.zip)

**Recorded archive size:** 556,462 bytes.

**Archive SHA-256:** `42c8877d3409705d5c41bce17c0b1dd8a3dd8d3d73bc75ddc602b0342dd135df`

**Archive capture:** `20180903015637` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 differs from the observed CDX digest; the received artifact is retained, with no explanation or untouched indexed/first-release authenticity inferred. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20180627.zip` (observation 2443b1176c10)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.03; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.03 / firmware 5 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20180627.zip) | [Recorded archive copy](http://web.archive.org/web/20180705115319id_/http://www.ezflash.cn/zip/omegakernel20180627.zip)

**Recorded archive size:** 559,015 bytes.

**Archive SHA-256:** `dc2d4472af17e131b2231152e9cd66ef41969561bb633c61c603558f6ab176e9`

**Archive capture:** `20180705115319` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 matches the observed CDX digest. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20180807.zip` (observation 133443e7f695)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.04; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.04 / firmware 6 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20180807.zip) | [Recorded archive copy](http://web.archive.org/web/20190129031935id_/http://www.ezflash.cn/zip/omegakernel20180807.zip)

**Recorded archive size:** 560,855 bytes.

**Archive SHA-256:** `71fa9ec207df0dda8e6dd512d44fa78b8cd40301d584872559e6ab30dd68e7f1`

**Archive capture:** `20190129031935` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 differs from the observed CDX digest; the received artifact is retained, with no explanation or untouched indexed/first-release authenticity inferred. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20190327.zip` (observation b9fa4d59296e)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.05; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.05 / firmware 6 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](https://www.ezflash.cn/zip/omegakernel20190327.zip) | [Recorded archive copy](http://web.archive.org/web/20220419012658id_/https://www.ezflash.cn/zip/omegakernel20190327.zip)

**Recorded archive size:** 557,734 bytes.

**Archive SHA-256:** `b2f093213a73d38c6c49e9c83e71376f80673fe37c3b8fee4eec814a66792e9c`

**Archive capture:** `20220419012658` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 matches the observed CDX digest. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20190412.zip` (observation da60b4ea2f12)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.06; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.06 / firmware 7 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20190412.zip) | [Recorded archive copy](http://web.archive.org/web/20190715185414id_/http://www.ezflash.cn/zip/omegakernel20190412.zip)

**Recorded archive size:** 556,778 bytes.

**Archive SHA-256:** `44f15477dd120489d9297bbe68e4e245d2fed96a82de2af8a708266305109f91`

**Archive capture:** `20190715185414` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 matches the observed CDX digest. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20190412.zip` (observation 1e9f6658e82e)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.06; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.06 / firmware 7 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20190412.zip) | [Recorded archive copy](http://web.archive.org/web/20200119035211id_/http://www.ezflash.cn/zip/omegakernel20190412.zip)

**Recorded archive size:** 556,131 bytes.

**Archive SHA-256:** `496a51b992813400be7c6b8d77dad367f16aa8cd19f3a927c9b181c310d22c12`

**Archive capture:** `20200119035211` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** GZIP-wrapped ZIP.

**File highlights:** `ezkernel.bin`; `Read this before use.txt`; `使用前必读.txt`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 matches the observed CDX digest. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegakernel20200609.zip` (observation 50c67518905d)

**Recorded target:** Original OMEGA historical kernel distribution; not original OMEGA DE or BLUE. Exact per-board/revision accepted-source matrix remains unqualified.

**Recorded version labels:** kernel 1.07; firmware Not separately identified from the inspected literal kernel label or bundled texts; later cumulative maker history is separate version context..

**Manufacturer history pairing:** kernel 1.07 / firmware 7 in the [manufacturer changelog](https://www.ezflash.cn/download/). Documentary version pairing only; not an independent identification of embedded firmware in the acquired archive or a validated update transition.

[Original address](http://www.ezflash.cn/zip/omegakernel20200609.zip) | [Recorded archive copy](http://web.archive.org/web/20200728053040id_/http://www.ezflash.cn/zip/omegakernel20200609.zip) | [Source page](http://web.archive.org/web/20210625000155id_/http://www.ezflash.cn/download/)

**Recorded archive size:** 573,559 bytes.

**Archive SHA-256:** `ec9545a10039053ea4dcbacd27864fd51edf6271b64651d80294a546d80c4c68`

**Archive capture:** `20200728053040` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ezkernel.bin`; `使用前必读.txt`; `Read this before use.txt`.

**Inspection:** Complete ZIP directory and CRC/hashes of its kernel and technical text members; bounded literal K:x.xx labels and readme scope only. No execution, implementation, firmware control-flow analysis, source build or hardware test.

**Limit:** Original filename datecode, archive capture and ZIP DOS member timestamps are separate. DOS timestamps have no assigned timezone and do not prove original publication or first-release identity.

**Limit:** Acquisition observation, not a separately authenticated release. Received raw-body SHA1 matches the observed CDX digest. Literal K labels do not identify embedded firmware, successful physical updating, long-run efficacy or universal revision compatibility.

### `omegafw3downgrade.zip` (observation 9f44257226fd)

**Recorded target:** Historical May 15, 2018 original-OMEGA diagnostic for affected FW4 units still able to reach the working kernel; not dead-card recovery or a universal board/revision downgrade.

**Recorded version labels:** kernel Not a kernel package; firmware Advertised FW3 diagnostic utility; executable firmware implementation and embedded identity not inspected..

[Original address](http://www.ezflash.cn/zip/omegafw3downgrade.zip) | [Recorded archive copy](http://web.archive.org/web/20180906035805id_/http://www.ezflash.cn/zip/omegafw3downgrade.zip) | [Source page](https://gbatemp.net/threads/ez-flash-omega-white-screen-micro-sd-initial-error-after-kernel-update.503520/)

**Recorded archive size:** 226,113 bytes.

**Archive SHA-256:** `15918b87f52369caf2ecb728e122e8ece33adf9625cf8be01d0637d8d9b22013`

**Archive capture:** `20180906035805` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `omegafw3.gba`.

**Inspection:** One-member ZIP manifest, CRC and complete member hash only. No executable strings, implementation, physical downgrade or historical software execution.

**Limit:** The source posts display May 15, 2018; member DOS time May 15, 2018 10:26:30 has no timezone; capture is September 6, 2018. These are distinct and do not authenticate untouched original-release bytes.

**Limit:** Received raw-body SHA1 differs from the observed CDX digest; no causal explanation, untouched indexed/first-release identity or long-run efficacy inferred. No modern recommendation, universal source/revision transition matrix or interrupted-write/dead-card recovery qualification.

### `air20250802.zip` (observation d4fecb2384ff)

**Recorded target:** EZ-FLASH Air

**Recorded version labels:** kernel 1.02; firmware Not separately identified in the bundled technical texts or literal kernel label.

[Original address](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=69454810&fk=2ee90d) | [Source page](https://cn.ezflash.cn/)

**Recorded archive size:** 559,272 bytes.

**Archive SHA-256:** `0f35b39878952638103b450a5ba0a3bccd48e879b36ae4c341a34ea9606c6ce1`

**Record checked:** 2027-01-01.

**File highlights:** `ezairkernel.bin`; `changelog.txt`; `更新履历.txt`.

**Inspection:** Unchanged complete publisher ZIP and all three members hashed, CRC-checked and byte-compared with the previously acquired sam2895 community container. Both bundled technical texts read. No execution, source build or hardware test.

**Limit:** Current file listing observed January 1, 2027. Displayed folder/file dates and ZIP timestamps have no authenticated publication timezone and do not prove immutable first-release bytes or the first upload day.

**Limit:** Whole current publisher/community ZIP identity is established for these two received artifacts. Low-level firmware pairing for 1.02, exact installed-source minimum, revision transitions and safe downgrade/recovery remain unqualified by the bundled texts. Earlier community-only access observations remain preserved as dated history.

### `ezairkernel.bin` (observation 74ca7d867cb3)

**Recorded target:** Unofficial TheMechanix Air Kernel Fix. The developer documents an installed FW5/K1.06 prerequisite; this observation identifies a pinned committed file, not stock firmware, tested acceptance or a safe transition.

[Original address](https://raw.githubusercontent.com/The-Mechanix/ezairkernel/50d4f0c54d0237aeec23cecbfd7ce00885b729e8/ezairkernel.bin) | [Source page](https://github.com/The-Mechanix/ezairkernel/blob/50d4f0c54d0237aeec23cecbfd7ce00885b729e8/ezairkernel.bin)

**Recorded file size:** 2,123,424 bytes.

**File SHA-256:** `d22deaca7a14a00fd181e4ab17b8d2f87565c0adb6cf2c7dd2c9b23716b15ffa`

**Record checked:** 2027-01-02.

**Observed file format:** raw binary.

**Inspection:** Opaque file-byte length, whole-file SHA1/SHA256 and Git blob identity only. No archive or member inventory applies. No version-string scan, instruction/disassembly/data parsing, emulator/media extraction, source build, payload execution or hardware operation.

**Limit:** Identifies the file committed at this exact repository pin only. No forum ZIP equality, reproducible source/build correspondence, embedded emulator composition, named runtime version, physical test, accepted firmware-source range, installation, repair or rollback qualification follows. The earlier same-day metadata-only checkpoint remains historical. The forum displays ezairkernel.zip, but its actual attachment href/bytes were not recovered in this pass; an exact canonical-thread GET returned 403 and stopped. No binary is rehosted by this record, and this is not a new official stock version.

<a id="0533"></a>
## [0533] Game Boy and DS packages

[Detailed package records](../Resources/Research/Claims/ds_gb_packages.json). Use Ctrl+F for an exact filename. Original addresses and archive captures have different availability; a live request failure does not invalidate an independently inspected historical copy.

### `2.0RC20.rar` (observation f53eea5fc137)

**Recorded target:** V/V Plus/old Vi

[Original address](http://www.ezflash.cn/zip/2.0RC20.rar) | [Recorded archive copy](http://web.archive.org/web/20110605040235/http://www.ezflash.cn/zip/2.0RC20.rar)

**Recorded archive size:** 4,139,628 bytes.

**Archive SHA-256:** `fbfe06fa73b4784c60aca33b7a04d8b087b77f7a0543aa3dcd368948b963d83d`

**Archive capture:** `20110605040235` (archive timestamp, not a release date).

**Record checked:** 2026-12-29.

**Observed container:** ZIP.

**File highlights:** `ez5sys.bin`; `changelogs.txt`.

**Limit:** Hash identifies retrieved archived bytes, not a manufacturer signature. Capture/member dates are not automatically first-release dates. Static manifest/configuration review only; no executable run or cartridge tested.

### `3.0OB8.rar` (observation d651316c48b1)

**Recorded target:** Vi

[Original address](http://www.ezflash.cn/zip/3.0OB8.rar) | [Recorded archive copy](http://web.archive.org/web/20180213234647/http://www.ezflash.cn/zip/3.0OB8.rar)

**Recorded archive size:** 3,985,526 bytes.

**Archive SHA-256:** `118e3f841d10029229cc99cce64fb5bc2a0a107ce2a6803356a2aac1b108381d`

**Archive capture:** `20180213234647` (archive timestamp, not a release date).

**Record checked:** 2026-12-29.

**Observed container:** RAR.

**File highlights:** `ez5isys.bin`; `changelogs.txt`.

**Limit:** Hash identifies retrieved archived bytes, not a manufacturer signature. Capture/member dates are not automatically first-release dates. Static manifest/configuration review only; no executable run or cartridge tested.

### `V108a.rar` (observation 2502fc6e5ff9)

**Recorded target:** Vi

[Original address](http://www.ezflash.cn/zip/V108a.rar) | [Recorded archive copy](http://web.archive.org/web/20120708032815/http://www.ezflash.cn/zip/V108a.rar)

**Recorded archive size:** 1,065,142 bytes.

**Archive SHA-256:** `ff36dd1dbe046b533a9883c61d9a6a4ae91f1d69e142dd7481b87b1ffd96ec64`

**Archive capture:** `20120708032815` (archive timestamp, not a release date).

**Record checked:** 2026-12-29.

**Observed container:** RAR.

**File highlights:** `ez5firmwreUP_V108a.nds`; `V108a changelogs.txt`.

**Limit:** Hash identifies retrieved archived bytes, not a manufacturer signature. Capture/member dates are not automatically first-release dates. Static manifest/configuration review only; no executable run or cartridge tested.

### `3in1tool.zip` (observation aeb7265d9078)

**Recorded target:** 3in1 PC tool

[Original address](http://www.ezflash.cn/zip/3in1tool.zip) | [Recorded archive copy](http://web.archive.org/web/20111203164427/http://www.ezflash.cn/zip/3in1tool.zip)

**Recorded archive size:** 1,680,747 bytes.

**Archive SHA-256:** `dc78888b9154e30844c6c6c2f981bedefab709685bdce368a836e64bf898df84`

**Archive capture:** `20111203164427` (archive timestamp, not a release date).

**Record checked:** 2026-12-29.

**Observed container:** ZIP.

**File highlights:** `3In1Tools.exe`; `EZ4Patch.dll`.

**Limit:** Hash identifies retrieved archived bytes, not a manufacturer signature. Capture/member dates are not automatically first-release dates. Static manifest/configuration review only; no executable run or cartridge tested.

### `ezpkernelen20240303.zip` (observation d9052441d096)

**Recorded target:** Parallel

[Original address](https://www.ezflash.cn/zip/ezpkernelen20240303.zip) | [Recorded archive copy](http://web.archive.org/web/20240304081503/https://www.ezflash.cn/zip/ezpkernelen20240303.zip)

**Recorded archive size:** 5,437,356 bytes.

**Archive SHA-256:** `36e2cdf1726f7d69785b9a750e54ef1555c0725907944cd6eecf8d62b8955a51`

**Archive capture:** `20240304081503` (archive timestamp, not a release date).

**Record checked:** 2026-12-29.

**Observed container:** ZIP.

**File highlights:** `EZDS.dat`; `__ezds/globalsettings.ini`.

**Limit:** Hash identifies retrieved archived bytes, not a manufacturer signature. Capture/member dates are not automatically first-release dates. Static manifest/configuration review only; no executable run or cartridge tested.

### `ezpkernelen20240315.zip` (observation 3363674d0ca4)

**Recorded target:** Parallel

[Original address](https://www.ezflash.cn/zip/ezpkernelen20240315.zip) | [Recorded archive copy](http://web.archive.org/web/20240329095211/https://www.ezflash.cn/zip/ezpkernelen20240315.zip)

**Recorded archive size:** 5,442,656 bytes.

**Archive SHA-256:** `86f540d1daf9a7e21046382c9a926a58a4dd7367159f1aaa82109715cc362d55`

**Archive capture:** `20240329095211` (archive timestamp, not a release date).

**Record checked:** 2026-12-29.

**Observed container:** ZIP.

**File highlights:** `EZDS.dat`; `__ezds/globalsettings.ini`.

**Limit:** Hash identifies retrieved archived bytes, not a manufacturer signature. Capture/member dates are not automatically first-release dates. Static manifest/configuration review only; no executable run or cartridge tested.

### `ezpkernelen20240322.zip` (observation 468d89348dd1)

**Recorded target:** Parallel

[Original address](https://www.ezflash.cn/zip/ezpkernelen20240322.zip) | [Recorded archive copy](http://web.archive.org/web/20240329095136/https://www.ezflash.cn/zip/ezpkernelen20240322.zip)

**Recorded archive size:** 5,443,067 bytes.

**Archive SHA-256:** `03b51fc8c58d6f34782080228e3c9e72b404385ba6a2c26f91986bc78614c19c`

**Archive capture:** `20240329095136` (archive timestamp, not a release date).

**Record checked:** 2026-12-29.

**Observed container:** ZIP.

**File highlights:** `EZDS.dat`; `__ezds/globalsettings.ini`.

**Limit:** Hash identifies retrieved archived bytes, not a manufacturer signature. Capture/member dates are not automatically first-release dates. Static manifest/configuration review only; no executable run or cartridge tested.

### `ezpkernelen20240425.zip` (observation 418d6dfea858)

**Recorded target:** Parallel

[Original address](https://www.ezflash.cn/zip/ezpkernelen20240425.zip) | [Recorded archive copy](http://web.archive.org/web/20240502132524/https://www.ezflash.cn/zip/ezpkernelen20240425.zip)

**Recorded archive size:** 5,444,608 bytes.

**Archive SHA-256:** `11bad69185f4ee56c0d849f15e658c57d5061157620c8742c2feae3268c8449c`

**Archive capture:** `20240502132524` (archive timestamp, not a release date).

**Record checked:** 2026-12-29.

**Observed container:** ZIP.

**File highlights:** `EZDS.dat`; `__ezds/globalsettings.ini`.

**Limit:** Hash identifies retrieved archived bytes, not a manufacturer signature. Capture/member dates are not automatically first-release dates. Static manifest/configuration review only; no executable run or cartridge tested.

### `release/en/ezgb.dat` (observation 63ee15899149)

**Recorded target:** EZ-FLASH Junior

[Original address](https://raw.githubusercontent.com/ezflash-team/ezgbkernel/5dc2758e5cdfce28ed0cbb1a3b2ac204ca585ec7/release/en/ezgb.dat) | [Source page](https://github.com/ezflash-team/ezgbkernel/tree/5dc2758e5cdfce28ed0cbb1a3b2ac204ca585ec7)

**Recorded archive size:** 163,840 bytes.

**Archive SHA-256:** `c59554f8bb36a8e96b868055c8f4338c433c409f556af8d1d6bf829c19fe6427`

**Record checked:** 2026-12-29.

**Limit:** Hash identifies official repository file bytes. No source-to-binary reproducibility build or hardware test. Current official manufacturer ZIP kernel was compared and differs byte-for-byte.

### `juniorkernel20261127.zip` (observation 49b8e16642fd)

**Recorded target:** EZ-FLASH Junior

[Original address](https://www.ezflash.cn/zip/juniorkernel20261127.zip) | [Source page](https://www.ezflash.cn/download/)

**Recorded archive size:** 126,389 bytes.

**Archive SHA-256:** `6dc6e7e5a680a40b029947561644bfa690094480bbf85b83af769457296abf0a`

**Record checked:** 2026-12-29.

**File highlights:** `Update_FW6_20261127.gb`; `ezgb.dat`.

**Limit:** Static package manifest/configuration and displayed-checksum comparison. Checksums identify bytes and are not a manufacturer digital signature or compatibility test.

### `ezpkernelen20240425.zip` (observation 39b9dc28af14)

**Recorded target:** EZ-FLASH Parallel

[Original address](https://www.ezflash.cn/zip/ezpkernelen20240425.zip) | [Source page](https://www.ezflash.cn/download/)

**Recorded archive size:** 5,444,608 bytes.

**Archive SHA-256:** `11bad69185f4ee56c0d849f15e658c57d5061157620c8742c2feae3268c8449c`

**Record checked:** 2026-12-29.

**File highlights:** `EZDS.dat`; `__ezds/globalsettings.ini`.

**Limit:** Static package manifest/configuration and displayed-checksum comparison. Checksums identify bytes and are not a manufacturer digital signature or compatibility test.

### `ez5firmwarev5.zip` (observation c17e19b301bf)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/ez5firmwarev5.zip) | [Recorded archive copy](http://web.archive.org/web/20110731093526/http://www.ezflash.cn/zip/ez5firmwarev5.zip)

**Recorded archive size:** 181,038 bytes.

**Archive SHA-256:** `d598c3c32519cae56cb481864f046e35aac6426c3fe53861c6c018006221a291`

**Archive capture:** `20110731093526` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5firmwarev5.nds`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ezfirmwareV9.rar` (observation 65832569751a)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/ezfirmwareV9.rar) | [Recorded archive copy](http://web.archive.org/web/20150114003206/http://www.ezflash.cn/zip/ezfirmwareV9.rar)

**Recorded archive size:** 174,770 bytes.

**Archive SHA-256:** `cc535ea76a1d213fffa27d0e0e5f4d6ca0e33f31caa2731cd71c5b576dcb73ad`

**Archive capture:** `20150114003206` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5firmwreUP.nds`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5firmwareV15.rar` (observation 93158b6f3336)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/ez5firmwareV15.rar) | [Recorded archive copy](http://web.archive.org/web/20181028231515/http://www.ezflash.cn/zip/ez5firmwareV15.rar)

**Recorded archive size:** 251,236 bytes.

**Archive SHA-256:** `6971b7d31014107d940b9f6b10d83ae99b1c8c0c06e02d961497e8ac9bfd4361`

**Archive capture:** `20181028231515` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5firmwareV15.nds`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `EZVi_kernelV3_OB1_Firmware_V101.7z` (observation ec28aea192ab)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/EZVi_kernelV3_OB1_Firmware_V101.7z) | [Recorded archive copy](http://web.archive.org/web/20111210020135/http://www.ezflash.cn/zip/EZVi_kernelV3_OB1_Firmware_V101.7z)

**Recorded archive size:** 1,691,817 bytes.

**Archive SHA-256:** `6dccff0e50442187aa80feed2cba22a7363d9b535d01748022db1e6b7123315e`

**Archive capture:** `20111210020135` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5isys.bin`; `ez5sys.bin`; `ez5i_firmwreUP_V101.nds`; `logs.txt`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5firmwreUP_V104.rar` (observation b354834799fe)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/ez5firmwreUP_V104.rar) | [Recorded archive copy](http://web.archive.org/web/20110605040246/http://www.ezflash.cn/zip/ez5firmwreUP_V104.rar)

**Recorded archive size:** 391,780 bytes.

**Archive SHA-256:** `6242fd36a3ba59ec108ed3496f71419fded5872e7e191044a15ab0b418723e0e`

**Archive capture:** `20110605040246` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5firmwreUP_V104.nds`; `V104changelogs.txt`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5firmwreUP_V105.rar` (observation cb3ec8eea62e)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/ez5firmwreUP_V105.rar) | [Recorded archive copy](http://web.archive.org/web/20111117203801/http://www.ezflash.cn/zip/ez5firmwreUP_V105.rar)

**Recorded archive size:** 390,378 bytes.

**Archive SHA-256:** `bf5b15ec931a2607e53f427759693ceaecd5b203d9d5dea447d54ec35640fdac`

**Archive capture:** `20111117203801` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5firmwreUP_V105.nds`; `V105changelogs.txt`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `EZ5F106A.rar` (observation aa2e6743b309)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/EZ5F106A.rar) | [Recorded archive copy](http://web.archive.org/web/20111117202757/http://www.ezflash.cn/zip/EZ5F106A.rar)

**Recorded archive size:** 927,730 bytes.

**Archive SHA-256:** `7ea82e3b7be07e2b92ff38937dae9b6dcab8f087f7978c654603bf3a3b40a21b`

**Archive capture:** `20111117202757` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `EZ5F106A.nds`; `readme first.txt`.

**Limit:** Static archive manifest/readme, printable UI text and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware test. Member/capture dates are not automatically release dates. No execution, disassembly or enforced-version behavior was assessed.

### `ez5iunbricker1.01.rar` (observation 3acb0eabda25)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/ez5iunbricker1.01.rar) | [Recorded archive copy](http://web.archive.org/web/20150114003418/http://www.ezflash.cn/zip/ez5iunbricker1.01.rar)

**Recorded archive size:** 931,197 bytes.

**Archive SHA-256:** `39ee4fd3627b74bd23a669310ef5755e83d1443f36daa04ef050d9317dc7550a`

**Archive capture:** `20150114003418` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5iunbricker1.01.nds`; `Readme.txt`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5iunbricker2.0.rar` (observation 5ac6707a0348)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/ez5iunbricker2.0.rar) | [Recorded archive copy](http://web.archive.org/web/20120708014132/http://www.ezflash.cn/zip/ez5iunbricker2.0.rar)

**Recorded archive size:** 1,078,336 bytes.

**Archive SHA-256:** `8faee8034fd5c6ec5b1ff2740439d67fad5b05a65119aa8f4fb6942f7eeb9bdb`

**Archive capture:** `20120708014132` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5iunbricker2.0.nds`; `Readme.txt`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `3.0 OB8.rar` (observation 8f27e0461c63)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/3.0%20OB8.rar) | [Recorded archive copy](http://web.archive.org/web/20120708013715/http://www.ezflash.cn/zip/3.0%20OB8.rar)

**Recorded archive size:** 3,985,526 bytes.

**Archive SHA-256:** `118e3f841d10029229cc99cce64fb5bc2a0a107ce2a6803356a2aac1b108381d`

**Archive capture:** `20120708013715` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5isys.bin`; `changelogs.txt`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `3.0 OB6.rar` (observation 4ae006daa348)

**Recorded target:** EZ-FLASH Vi

[Original address](http://www.ezflash.cn/zip/3.0%20OB6.rar) | [Recorded archive copy](http://web.archive.org/web/20110605040222/http://www.ezflash.cn/zip/3.0%20OB6.rar)

**Recorded archive size:** 4,685,137 bytes.

**Archive SHA-256:** `c6e55e0cd12100866ecb4d623f70e16665e32b9a22de6abc4fede1df06ae7522`

**Archive capture:** `20110605040222` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5firmwreUP_V103.nds`; `ez5isys.bin`; `ez5firmwreUP_V101.nds`; `changelogs.txt`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5kernel071013.zip` (observation 8304c4be158c)

**Recorded target:** Original EZ-FLASH V

[Original address](http://www.ezflash.cn/zip/ez5kernel071013.zip) | [Recorded archive copy](http://web.archive.org/web/20150125175036/http://www.ezflash.cn/zip/ez5kernel071013.zip)

**Recorded archive size:** 2,642,957 bytes.

**Archive SHA-256:** `79580d04ce21e95433d819fb69bec0abb0aa9deb599c0f955154f80f41e77a15`

**Archive capture:** `20150125175036` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5upldr.bin`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5kernel071207.zip` (observation 31010e2f37ea)

**Recorded target:** Original EZ-FLASH V

[Original address](http://www.ezflash.cn/zip/ez5kernel071207.zip) | [Recorded archive copy](http://web.archive.org/web/20181019072449/http://www.ezflash.cn/zip/ez5kernel071207.zip)

**Recorded archive size:** 2,710,600 bytes.

**Archive SHA-256:** `d70877206ecdcc600afcca3535fe785898a34fc4911e5e8cb3056f5f1c9cb26f`

**Archive capture:** `20181019072449` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5sys.bin`; `EZ5upldr.bin`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5kernel071208.zip` (observation b842381d5398)

**Recorded target:** Original EZ-FLASH V

[Original address](http://www.ezflash.cn/zip/ez5kernel071208.zip) | [Recorded archive copy](http://web.archive.org/web/20150118132340/http://www.ezflash.cn/zip/ez5kernel071208.zip)

**Recorded archive size:** 2,710,044 bytes.

**Archive SHA-256:** `74f2d8f994b4f8f23c356ac193a529b413aef2da652309e99434ac864f312f96`

**Archive capture:** `20150118132340` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5sys.bin`; `EZ5upldr.bin`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5kernel071224.zip` (observation 6ace2ae45fbd)

**Recorded target:** Original EZ-FLASH V

[Original address](http://www.ezflash.cn/zip/ez5kernel071224.zip) | [Recorded archive copy](http://web.archive.org/web/20210304141354/http://www.ezflash.cn/zip/ez5kernel071224.zip)

**Recorded archive size:** 2,709,359 bytes.

**Archive SHA-256:** `e5c3defaf335745b4a18eddc27c9e6cb342820d9ce86e7cee0d04a01e01bd9d1`

**Archive capture:** `20210304141354` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5sys.bin`; `EZ5upldr.bin`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5kernel080117.zip` (observation 5a61c978f148)

**Recorded target:** Original EZ-FLASH V

[Original address](http://www.ezflash.cn/zip/ez5kernel080117.zip) | [Recorded archive copy](http://web.archive.org/web/20210227074248/http://www.ezflash.cn/zip/ez5kernel080117.zip)

**Recorded archive size:** 2,769,443 bytes.

**Archive SHA-256:** `6f8809b9b03f119731097b9347ef07b767922a4afedee7e3f3765368836e2ff7`

**Archive capture:** `20210227074248` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5sys.bin`; `EZ5upldr.bin`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `ez5kernel080202.zip` (observation f7ecc85e1a8c)

**Recorded target:** Original EZ-FLASH V

[Original address](http://www.ezflash.cn/zip/ez5kernel080202.zip) | [Recorded archive copy](http://web.archive.org/web/20150114140124/http://www.ezflash.cn/zip/ez5kernel080202.zip)

**Recorded archive size:** 2,776,973 bytes.

**Archive SHA-256:** `31e753343a11bbe3d6f1b2e50e86bf3edc8385fc89ad54545068637d8872110e`

**Archive capture:** `20150114140124` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ez5sys.bin`; `EZ5upldr.bin`.

**Limit:** Static archive manifest/readme and payload fingerprints only. Hashes identify retrieved bytes, not a manufacturer digital signature, source-to-binary proof or hardware compatibility test. Member/capture dates are not automatically release dates.

### `512triplecardsrc.rar` (observation 105bd425e0c5)

**Recorded target:** 3in1 developer source archive

[Original address](http://www.ezflash.cn/zip/512triplecardsrc.rar) | [Recorded archive copy](http://web.archive.org/web/20130614034828/http://www.ezflash.cn/zip/512triplecardsrc.rar)

**Recorded archive size:** 3,645 bytes.

**Archive SHA-256:** `9de945185e6b57135104ea59ec38fe382b078ca6ea5d814c0e95d75750ae106f`

**Archive capture:** `20130614034828` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `512triplecardsrc\dsCard.h`; `512triplecardsrc\dsCard.cpp`.

**Limit:** Manifest, copyright/provenance header and fingerprints only. No implementation analysis or execution. Contains dsCard.cpp/.h with EZFlash Group copyright and aladdin credit; no README or license file, so a formal open-source grant is not inferred. Member dates are not release proof.

### `juniorkernel20261230.zip` (observation 70b1056dd322)

**Recorded target:** EZ-FLASH Junior

[Original address](https://www.ezflash.cn/zip/juniorkernel20261230.zip) | [Source page](https://www.ezflash.cn/download/)

**Recorded archive size:** 125,975 bytes.

**Archive SHA-256:** `36baaf0c029b6fd0b8fd85f40846eff2b706fd16a19fe6077d8db10083ce1d33`

**Record checked:** 2026-12-30.

**File highlights:** `Update_FW7_20261225.gb`; `ezgb.dat`.

**Limit:** Exactly two binary members; no bundled README/changelog or explicit source-version minimum. ZIP timestamps and filenames are not first-publication proof. Displayed hashes identify bytes, not digital-signature authenticity or hardware qualification. Current official repository header remains 1.06e/c, not a verified 1.07 source build.

### `ezgb107c-12-30.zip` (observation 528738639dfe)

**Recorded target:** EZ-FLASH Junior

[Original address](https://url42.ctfile.com/d/12804142-42098127-b9cf20?folder_id=42098160&fk=30fe76) | [Source page](https://cn.ezflash.cn/)

**Recorded archive size:** 253,415 bytes.

**Archive SHA-256:** `0022744c2ca746a387bb762536b6c17c53eb05858b24801bc1d0084965251e08`

**Record checked:** 2026-12-30.

**File highlights:** `ezgb.dat`.

**Limit:** Original stable folder URL identifies the actual visible file entry and download chain; signed per-session file links are omitted, not guessed. One binary member and no bundled technical README/changelog. Folder display date and member timestamp are not first-publication proof. No execution, firmware write, reproduced build, private-FW7 equivalence or arbitrary mod compatibility.

### `Update_FW7_20261225.zip` (observation 63b837e28c10)

**Recorded target:** EZ-FLASH Junior

[Original address](https://url42.ctfile.com/d/12804142-42098127-b9cf20?p=265679&folder_id=42098142&fk=924a55) | [Source page](https://cn.ezflash.cn/)

**Recorded archive size:** 84,039 bytes.

**Archive SHA-256:** `54c7ec16e18fd2690fa1f75f6286379a590a89f232f29908117d6bf9230325de`

**Record checked:** 2026-12-30.

**File highlights:** `Update_FW7_20261225.gb`.

**Limit:** Original stable folder URL identifies the actual visible file entry and download chain; signed per-session file links are omitted, not guessed. One binary member and no bundled technical README/changelog. Folder display date and member timestamp are not first-publication proof. No execution, firmware write, reproduced build, private-FW7 equivalence or arbitrary mod compatibility.

### `juniorkernel20200310.zip` (observation 0bb243bbf94f)

**Recorded target:** EZ-FLASH Junior

[Original address](https://www.ezflash.cn/zip/juniorkernel20200310.zip) | [Recorded archive copy](http://web.archive.org/web/20200607002830id_/http://www.ezflash.cn/zip/juniorkernel20200310.zip) | [Source page](http://web.archive.org/web/20240304081419/https://www.ezflash.cn/download/)

**Recorded archive size:** 130,726 bytes.

**Archive SHA-256:** `4c8b241eba48ecc033a678c27788e1ef164a31a9c8fb855fe669cc3b59bdd7a0`

**Archive capture:** `20200607002830` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezgb.dat`; `Update_FW4.gb`; `Changelog.txt`; `readme.txt`.

**Limit:** ZIP member timestamps have no stated timezone and do not establish first-publication dates. Static file identity and bundled wording do not establish accepted source-version bounds, enforced checks, hardware efficacy, safe upgrades/downgrades or equivalence to later public/private FW7. The old 32 KB instruction is package-specific and must not override the separately reproduced November 27 FW6 loading fault. The readme retry/timing text is not an independently validated interrupted-write recovery.

### `FW5K105RC.zip` (observation 137bf4c6b83e)

**Recorded target:** EZ-FLASH Junior

[Original address](https://www.ezflash.cn/zip/FW5K105RC.zip) | [Recorded archive copy](http://web.archive.org/web/20210628014603id_/https://www.ezflash.cn/zip/FW5K105RC.zip) | [Source page](http://web.archive.org/web/20200928031744id_/https://www.ezflash.cn/product/ezflash-junior/)

**Recorded archive size:** 211,407 bytes.

**Archive SHA-256:** `07f0f4945fab8f5054fb80099f1b4bae406b0e2027c43648cf7ab307dd062bd9`

**Archive capture:** `20210628014603` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `ezgb.dat`; `Update_FW5_7-31.gb`.

**Limit:** ZIP member timestamps have no stated timezone and do not establish first-publication dates. Static file identity and bundled wording do not establish accepted source-version bounds, enforced checks, hardware efficacy, safe upgrades/downgrades or equivalence to later public/private FW7.

### `ezjunior-fw5-0918.zip` (observation dbeb27944d10)

**Recorded target:** EZ-FLASH Junior

[Original address](https://www.ezflash.cn/zip/ezjunior-fw5-0918.zip) | [Recorded archive copy](http://web.archive.org/web/20220108101209id_/https://www.ezflash.cn/zip/ezjunior-fw5-0918.zip) | [Source page](https://github.com/daid/ezflashjr/blob/master/official/README.md)

**Recorded archive size:** 212,119 bytes.

**Archive SHA-256:** `f1e62c1bc44d3893499b72dcff3c3a3cbbc31b21971148002dc1561d2f7e636c`

**Archive capture:** `20220108101209` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**File highlights:** `Update_FW5_2021-9-18.gb`; `ezgb.dat`.

**Limit:** ZIP member timestamps have no stated timezone and do not establish first-publication dates. Static file identity and bundled wording do not establish accepted source-version bounds, enforced checks, hardware efficacy, safe upgrades/downgrades or equivalence to later public/private FW7. Manufacturer-host capture proves hosted bytes by January 8, 2022, not that a public download-page link existed or that the package was a final release.

### `ez5190ob11.zip` (observation e695ac7faec0)

**Recorded target:** V/V Plus/Vi, historical 1.90OB11 card kernel

[Original address](http://www.ezflash.cn/zip/ez5190ob11.zip) | [Recorded archive copy](http://web.archive.org/web/20110731093715id_/http://www.ezflash.cn/zip/ez5190ob11.zip) | [Source page](http://web.archive.org/web/20091001050641id_/http://www.ezflash.cn:80/software.htm)

**Recorded archive size:** 3,084,317 bytes.

**Archive SHA-256:** `8d19eaaf84749c8f1cef9e20b301e9f868e0f960377922c45117a4682470887c`

**Archive capture:** `20110731093715` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ez5sys.bin`; `moonshl/resetsp.bin`; `moonshl/Lang/English.ini`; `moonshl/moonshl.ini`.

**Limit:** Local fingerprints identify the retrieved original-host capture, not a manufacturer signature or published checksum. Shipped UI labels are version-specific documentation, not hardware operation tests, SRAM-bank mapping or universal later-kernel behavior. No installed-source firmware minimum, accepted range, migration/downgrade ladder, recovery guarantee or complete game-save path is established. No binaries rehosted.

### `ez5kernel070111.zip` (observation 53bba918aae7)

**Recorded target:** Original EZ-FLASH V, historical maker-linked 1.33 loader package

[Original address](http://www.ezflash.cn:80/zip/ez5kernel070111.zip) | [Recorded archive copy](http://web.archive.org/web/20070115195005id_/http://www.ezflash.cn:80/zip/ez5kernel070111.zip) | [Source page](http://web.archive.org/web/20070111133615/http://www.ezflash.cn:80/en/article.asp?id=43)

**Recorded archive size:** 367,473 bytes.

**Archive SHA-256:** `e10e247116cd1818c1fe96147fe3b0ec422f6f79eefa8fa4ab59dbb916610623`

**Archive capture:** `20070115195005` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** ZIP.

**File highlights:** `ez5upldr.bin`.

**Limit:** Local hashes identify acquired original-host capture bytes, not manufacturer-published checksums or signature authentication. Version association is the maker link, not inspected binary implementation/version strings. No installed-source minimum, accepted range, safe transition/downgrade/recovery or NYE/V Plus/Vi applicability established. This one-file archive is not a complete matched shell-resource tree. No execution, binary rehosting or media decoding.

### `EZ5Manual2.rar` (observation 386c1ae6ed43)

**Recorded target:** Original EZ-FLASH V, documentation archive

[Original address](http://www.ezflash.cn:80/zip/EZ5Manual2.rar) | [Recorded archive copy](http://web.archive.org/web/20070117005431id_/http://www.ezflash.cn:80/zip/EZ5Manual2.rar) | [Source page](http://web.archive.org/web/20070111133615/http://www.ezflash.cn:80/en/article.asp?id=43)

**Recorded archive size:** 91,463 bytes.

**Archive SHA-256:** `477e41412af7554bbc212b7d5e0ea76dd60026d1ac80c85cc8248d2cf1d54366`

**Archive capture:** `20070117005431` (archive timestamp, not a release date).

**Record checked:** 2026-12-30.

**Observed container:** RAR.

**File highlights:** `EZ5Manual.pdf`.

**Inspection:** Installed 7-Zip decoded only the sole PDF. All four Poppler-rendered pages viewed; legible relevant text/figures despite font-substitution warnings. No historical executable, firmware implementation, OCR reconstruction or media pack was used.

**Limit:** Documentation archive observation, not a new kernel release or physical hardware test. Unversioned January 2 manual predates the January 11 1.33 title update. No installed-source minimum, accepted range, safe transition/downgrade/recovery, NYE/V Plus/Vi applicability or complete PCB map follows. Separate shell payload remains unacquired. Image/document redistribution grant unestablished; external source reference only, no public binary/PDF/image rehosting.

### `2.0RC17.rar` (observation d409c03e2775)

**Recorded target:** V/V Plus/old-firmware Vi

[Original address](http://www.ezflash.cn/zip/2.0RC17.rar) | [Recorded archive copy](http://web.archive.org/web/20150114041334id_/http://www.ezflash.cn/zip/2.0RC17.rar) | [Source page](http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&extra=page%3D1)

**Recorded archive size:** 1,503,029 bytes.

**Archive SHA-256:** `c5f0534d28830e97fba2ff2210924fbabd6e4667de2052ea20f34bbac41c1219`

**Archive capture:** `20150114041334` (archive timestamp, not a release date).

**Record checked:** 2027-01-01.

**Observed container:** RAR4.

**File highlights:** `ez5sys.bin`; `RC17logs.txt`; `EZ5Shell\language\English.ini`.

**Inspection:** Installed 7-Zip static listing and selected-member extraction only. Six selected file CRCs across both archives match listings; main-kernel literal version labels inspected without execution or implementation analysis.

**Limit:** Kernel-archive acquisition observation, separate from the earlier notice-only documentary claim. No historical updater, driver, kernel or hardware operation executed. No game/music/source payload evident in the manifest. No installed-source minimum, complete firmware acceptance range, safe transition/downgrade/recovery or production-wide compatibility inferred from filenames, member dates, notes or literal versions.

### `3.0OB2.rar` (observation 9c11b3fe8913)

**Recorded target:** Vi firmware[101] kernel branch

[Original address](http://www.ezflash.cn/zip/3.0OB2.rar) | [Recorded archive copy](http://web.archive.org/web/20150114041352id_/http://www.ezflash.cn/zip/3.0OB2.rar) | [Source page](http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&extra=page%3D1)

**Recorded archive size:** 3,973,387 bytes.

**Archive SHA-256:** `14d39e2a66d2fe61b0347feb96644458ff45701bbb58fba0d849675fecb9f64e`

**Archive capture:** `20150114041352` (archive timestamp, not a release date).

**Record checked:** 2027-01-01.

**Observed container:** RAR4.

**File highlights:** `ez5isys.bin`; `changelog.txt`; `EZ5Shell\language\English.ini`.

**Inspection:** Installed 7-Zip static listing and selected-member extraction only. Six selected file CRCs across both archives match listings; main-kernel literal version labels inspected without execution or implementation analysis.

**Limit:** Kernel-archive acquisition observation, separate from the earlier notice-only documentary claim. No historical updater, driver, kernel or hardware operation executed. No game/music/source payload evident in the manifest. No installed-source minimum, complete firmware acceptance range, safe transition/downgrade/recovery or production-wide compatibility inferred from filenames, member dates, notes or literal versions.

### `RC16.rar` (observation 9ba7f557943d)

**Recorded target:** V/V Plus/Vi, historical 2.0 kernel artifact

[Original address](http://www.ezflash.cn/zip/RC16.rar) | [Recorded archive copy](http://web.archive.org/web/20120205223717id_/http://www.ezflash.cn/zip/RC16.rar)

**Recorded archive size:** 1,502,168 bytes.

**Archive SHA-256:** `2098898978f85b0c1ae0f339699fe3bc238cb435ffb27d6e126aa40461e92b58`

**Archive capture:** `20120205223717` (archive timestamp, not a release date).

**Record checked:** 2027-01-01.

**Observed container:** RAR4.

**File highlights:** `ez5sys.bin`; `RC16logs.txt`; `EZ5Shell\language\English.ini`.

**Inspection:** Installed 7-Zip listed all members and extracted only the kernel, ordinary log and English menu INI. All six selected member sizes/CRCs across both archives match listings. Static literal version labels only; no archive payload executed.

**Limit:** Actual archived-container observation, not hardware/runtime qualification or a new highest kernel. No source-version minimum, accepted updater range, transition/downgrade/recovery safety or exact first-publication date follows. Generic RC16 publisher filename is corroborated by kernel literal 2.0 RC16, not assumed beforehand.

### `3.0 OB4.rar` (observation 147000417aee)

**Recorded target:** Vi, historical 3.0 kernel artifact

[Original address](http://www.ezflash.cn/zip/3.0%20OB4.rar) | [Recorded archive copy](http://web.archive.org/web/20141006040241id_/http://www.ezflash.cn/zip/3.0%20OB4.rar)

**Recorded archive size:** 3,974,737 bytes.

**Archive SHA-256:** `dc6eb8fa79f983a267b4ac98d8272dd885fa9a68f951ff13b9d802aa304d5b5d`

**Archive capture:** `20141006040241` (archive timestamp, not a release date).

**Record checked:** 2027-01-01.

**Observed container:** RAR4.

**File highlights:** `ez5isys.bin`; `logs.txt`; `EZ5Shell\language\English.ini`.

**Inspection:** Installed 7-Zip listed all members and extracted only the kernel, ordinary log and English menu INI. All six selected member sizes/CRCs across both archives match listings. Static literal version labels only; no archive payload executed.

**Limit:** Actual archived-container observation, not hardware/runtime qualification or a new highest kernel. No source-version minimum, accepted updater range, transition/downgrade/recovery safety or exact first-publication date follows. The actual encoded-space original URL is preserved; no equality with a nonspace URL/container is assumed. Logs omission does not close earlier known issues.

### `2.0RC18.rar` (observation 2176cb6eaa56)

**Recorded target:** V/V Plus/Vi, historical 2.0 kernel artifact

[Original address](http://www.ezflash.cn/zip/2.0RC18.rar) | [Recorded archive copy](http://web.archive.org/web/20150114041041id_/http://www.ezflash.cn/zip/2.0RC18.rar)

**Recorded archive size:** 1,504,011 bytes.

**Archive SHA-256:** `c7f7cf9e4f73c5c5c13dd1b839b0535c04f3f924300befd8af2d3e779454ea6a`

**Archive capture:** `20150114041041` (archive timestamp, not a release date).

**Record checked:** 2027-01-01.

**Observed container:** RAR4.

**File highlights:** `ez5sys.bin`; `EZ5Shell\language\English.ini`.

**Inspection:** Installed 7-Zip listed all members and extracted only two kernels, the ordinary OB7 changelog and two English menu INIs across the pair. All five selected member sizes/CRCs match listings. Static literal version labels only; no archive payload executed.

**Limit:** Actual archived-container observation, not hardware/runtime qualification or a new highest kernel. No source-version minimum, accepted updater range, transition/downgrade/recovery safety or exact first-publication date follows. Manifest scope does not establish absence of embedded routines.

### `3.0OB7.rar` (observation e83bc76943ca)

**Recorded target:** Vi, historical 3.0 kernel artifact

[Original address](http://www.ezflash.cn/zip/3.0OB7.rar) | [Recorded archive copy](http://web.archive.org/web/20150114003413id_/http://www.ezflash.cn/zip/3.0OB7.rar)

**Recorded archive size:** 3,984,673 bytes.

**Archive SHA-256:** `ab8e516e8c84f4a66cbf270a761fb29f052b00a73f569484f34fe113c7b1bc50`

**Archive capture:** `20150114003413` (archive timestamp, not a release date).

**Record checked:** 2027-01-01.

**Observed container:** RAR4.

**File highlights:** `ez5isys.bin`; `changelogs.txt`; `EZ5Shell\language\English.ini`.

**Inspection:** Installed 7-Zip listed all members and extracted only two kernels, the ordinary OB7 changelog and two English menu INIs across the pair. All five selected member sizes/CRCs match listings. Static literal version labels only; no archive payload executed.

**Limit:** Actual archived-container observation, not hardware/runtime qualification or a new highest kernel. No source-version minimum, accepted updater range, transition/downgrade/recovery safety or exact first-publication date follows. Manifest scope does not establish absence of embedded routines. The listed big-icon/homebrew changes do not establish that all earlier OB2 limitations were resolved; tentative recovery-tool wording does not qualify a hardware recovery.

### `2.0RC6_9-18.rar` (observation 4a175d61e1ff)

**Recorded target:** V/V Plus/Vi, historical kernel artifact

[Original address](http://www.ezflash.cn/zip/2.0RC6_9-18.rar) | [Recorded archive copy](http://web.archive.org/web/20150114131334id_/http://www.ezflash.cn/zip/2.0RC6_9-18.rar)

**Recorded archive size:** 938,477 bytes.

**Archive SHA-256:** `44d157ec8b9845ce99281eed61e875fc76e62c44be458c0544bf77125e1a2025`

**Archive capture:** `20150114131334` (archive timestamp, not a release date).

**Record checked:** 2027-01-02.

**Observed container:** RAR4.

**File highlights:** `ez5sys.bin`; `EZ5Shell\language\English.ini`.

**Inspection:** Installed 7-Zip listed every member. Across the two archives, only two kernels, two English menu INIs and the ordinary English help were selectively extracted. Five selected member sizes/CRCs match listings. No archive payload executed.

**Limit:** Actual archived-container observation, not hardware/runtime qualification or a new highest kernel. No accepted source-version range, transition/downgrade/recovery safety or exact first-publication date follows. Manifest observations do not establish absence of embedded routines. Only selected ordinary documents and kernel literal version metadata were inspected; other resources, plugins, settings/bookmark files and UI media were not extracted or played.

### `190ob10.zip` (observation 1f73ec6e4ac4)

**Recorded target:** V/V Plus/Vi, historical kernel artifact

[Original address](http://www.ezflash.cn/zip/190ob10.zip) | [Recorded archive copy](http://web.archive.org/web/20210227044929id_/http://www.ezflash.cn/zip/190ob10.zip)

**Recorded archive size:** 3,082,666 bytes.

**Archive SHA-256:** `03b202c18b69aada0b77e2add1f62a8ec3233d3ccd54f10dd76b20f56ccc0234`

**Archive capture:** `20210227044929` (archive timestamp, not a release date).

**Record checked:** 2027-01-02.

**Observed container:** ZIP.

**File highlights:** `ez5sys.bin`; `moonshl\help\english.txt`; `moonshl\Lang\English.ini`.

**Inspection:** Installed 7-Zip listed every member. Across the two archives, only two kernels, two English menu INIs and the ordinary English help were selectively extracted. Five selected member sizes/CRCs match listings. No archive payload executed.

**Limit:** Actual archived-container observation, not hardware/runtime qualification or a new highest kernel. No accepted source-version range, transition/downgrade/recovery safety or exact first-publication date follows. Manifest observations do not establish absence of embedded routines. Only selected ordinary documents and kernel literal version metadata were inspected; other resources, plugins, settings/bookmark files and UI media were not extracted or played. The help text explicitly scopes itself to the older Plus/kernel 1.72 adaptation; it is not a fresh beta10 or Vi compatibility test. Equal selected menu INI bytes do not imply equal kernels or complete archives.

### `ez5kernel080806.zip` (observation d7fec9611a0a)

**Recorded target:** EZ-FLASH V / V Plus

[Original address](http://www.ezflash.cn/zip/ez5kernel080806.zip) | [Recorded archive copy](http://web.archive.org/web/20150124180051id_/http://www.ezflash.cn/zip/ez5kernel080806.zip)

**Recorded archive size:** 3,032,584 bytes.

**Archive SHA-256:** `8bd8839752c98263a1b38006a88810d75499b8b8ab18356458bebec6e374f2b2`

**Archive capture:** `20150124180051` (archive timestamp, not a release date).

**Record checked:** 2027-01-02.

**Observed container:** ZIP.

**File highlights:** `ez5sys.bin`; `moonshl/Lang/English.ini`; `moonshl/moonshl.ini`.

**Inspection:** Installed 7-Zip complete listing and three selected original-member CRC/hash checks; static help-title version and ordinary English settings/menu text only. No archive payload executed.

**Limit:** Static original V/V Plus 1.86 artifact only, bound to the original 2008 maker listing; not a Vi qualification or an identification of the separately listed 1.86H archive. No accepted source-version range, safe transition/recovery, actual save/cheat/3in1 outcome or exact first publication follows. Other plugins/UI resources were not extracted or played.

### `juniorkernel20200112.zip` (observation 808cc2dd44d0)

**Recorded target:** EZ-FLASH Junior

[Original address](http://www.ezflash.cn/zip/juniorkernel20200112.zip) | [Recorded archive copy](http://web.archive.org/web/20200119035210id_/http://www.ezflash.cn/zip/juniorkernel20200112.zip)

**Recorded archive size:** 394,838 bytes.

**Archive SHA-256:** `0e4ed62f8f58ef92dc90ce26c1866a4618bb6dd0892bbaad656b135827d8bac7`

**Archive capture:** `20200119035210` (archive timestamp, not a release date).

**Record checked:** 2027-01-02.

**Observed container:** ZIP.

**File highlights:** `ezgb.dat`; `Update_FW3.gb`; `readme.txt`; `Changelog.txt`; `更新履历.txt`; `使用前必读.txt`.

**Inspection:** Six-member decoded ZIP inspected completely: kernel/updater fingerprints, four ordinary UTF-8 documents and only bounded candidate kernel-version strings. No archive payload executed. Raw HTTP gzip and decoded ZIP remain distinct identities of one artifact observation.

**Limit:** Historical readme instructions do not establish an accepted source-version range, safe transitions/downgrades, uninterrupted or interrupted-write recovery, universal directory/media support, or equivalence to later FW4/FW5/FW6/public-private FW7. The 32 KB recommendation is package-specific and does not override the affected November 27 FW6 loading precautions. No K1.03 ASCII kernel label was found in the bounded candidate-label search; version pairing is documented by the shipped changelogs. Updater bytes were fingerprinted only, without implementation/UI/control-flow analysis or execution.

### `juniorkernel20200104.zip` (observation b747d910dfae)

**Recorded target:** EZ-FLASH Junior

[Original address](http://www.ezflash.cn/zip/juniorkernel20200104.zip) | [Recorded archive copy](http://web.archive.org/web/20200106021255id_/http://www.ezflash.cn/zip/juniorkernel20200104.zip)

**Recorded archive size:** 396,877 bytes.

**Archive SHA-256:** `790721d5bd104e4c114951ea750546f76fcb6a29ccff85b1bed4a2cf2cb84b5d`

**Archive capture:** `20200106021255` (archive timestamp, not a release date).

**Record checked:** 2027-01-02.

**Observed container:** ZIP.

**File highlights:** `ezgb.dat`; `Update_FW2.gb`; `Changelog.txt`; `readme.txt`; `更新履历.txt (strict UTF-8 name interpretation; flag unset)`; `使用前必读.txt (strict UTF-8 name interpretation; flag unset)`.

**Inspection:** Raw HTTP response retained before format validation; normal gzip decode to a separate ZIP; full 12-entry metadata inventory and raw central/local filename-byte/flag verification. Six normal member sizes/CRCs/hashes and four UTF-8 text documents inspected. No sidecar bodies or firmware implementation inspected, and no payload executed.

**Limit:** The FW2/K1.01 attribution is a shipped-document label, not a matched ASCII kernel version or hardware run. No K1.02 identity is inferred from the filename. Historical directory/media and prompt/HELP instructions do not establish an installed-source minimum, accepted update/downgrade range or interrupted-write recovery. The 32 KB cluster instruction does not override affected November 27 FW6 loading precautions. Six __MACOSX/._ entries are sidecar-named metadata whose bodies were not extracted. Only six normal kernel/updater/text members were selected; updater bytes were fingerprinted without implementation/UI/control-flow analysis or execution. ZIP name bytes were not rewritten; legacy CP437 default names and strict UTF-8 interpretations are separate metadata views because UTF-8 flags are unset.

<a id="0534"></a>
## [0534] Compare a download with a recorded package

1. Keep the downloaded archive intact and confirm the exact filename, target model and source address. Do not execute an updater to identify it.
2. Compare the archive size and SHA-256 with the same recorded observation. A member hash describes the extracted member, not the surrounding ZIP/RAR archive.
3. If bytes differ, preserve both copies and check the original release notes, capture and version. A changed download is not automatically malicious or compatible.
4. Read the matching model’s prerequisites, save-backup, installation and recovery sections before any device update. A successful static extraction does not demonstrate a successful cartridge update.

On Windows, use the built-in PowerShell command below on your own archive. Replace the example path with its actual location.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath 'C:\Downloads\package.zip'
```

<a id="0535"></a>
## [0535] Limits and missing versions

These hashes identify the bytes inspected by the guide; they are not manufacturer signatures or proof of untouched first-release bytes. Member timestamps, PE version resources, client title strings and bundled loader identifiers can disagree. Keep each observation attached to its exact file and capture. Mutable original download URLs are especially important in the III 2.09 history.

Some retrieved packages contain source or PC tools rather than an SD kernel. Others include drivers and multiple loader generations. The selected-content list is not a recommendation to copy every listed file to a card. Full metadata and specific extraction limits remain in the detailed records.

Missing historical payloads, board-specific downgrade qualification and untested update/recovery combinations remain documented in the [research status](../RESEARCH_STATUS.md) and [family research logs](../Resources/Research/Completion_Report.md). Read the [save guide](Save.md) before replacing an installation.
