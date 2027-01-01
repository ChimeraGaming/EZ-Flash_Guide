<a id="21600"></a>
# [21600] EZ-FLASH V-family identification and legacy navigation

Applicable models: V, V New Year Edition, V Plus and Vi.

[Return to Index](../../README.md) | [Previous Section](2007_EZ-Flash_3in1.md) | [Next Section](2006_EZ-Flash_V.md) | [Model Directory](../README.md)

This former combined page is retained so existing public links continue to work. The models now have separate 47-category references. The old 2007-2010 filename does not define their release dates.

<a id="21601"></a>
## [21601] Choose the correct model

| Product/variant | Identification and storage | Detailed reference |
| --- | --- | --- |
| V original | DS/DS Lite; non-SDHC microSD, conservative maximum 2 GB; announced December 2006 | [V, 21300](2006_EZ-Flash_V.md) |
| V New Year Edition | Documented V hardware/packaging variant announced December 2007; still not SDHC | [V revisions, 21304](2006_EZ-Flash_V.md#21304) |
| V Plus | DS/DS Lite product adding SDHC; available in 2008 | [V Plus, 21400](2008_EZ-Flash_V_Plus.md) |
| Vi, installed firmware before v101 | H705/H805 hardware ID is separate; legacy 2.0 kernel branch uses `ez5sys.bin`; host support remains version-specific | [Vi firmware, 21516](2009_EZ-Flash_Vi.md#21516) |
| Vi, installed v101-generation firmware | H705/H805 use the unified firmware generation; the 3.0 kernel branch uses `ez5isys.bin`; exact package/readme conditions still apply | [Vi kernel, 21517](2009_EZ-Flash_Vi.md#21517) |

Do not use the original V/NYE bootloader procedure on V Plus or Vi. Kernel files on microSD and internal firmware are different things.

<a id="21602"></a>
## [21602] Related guides and sources

[3in1 expansion](2007_EZ-Flash_3in1.md), [save management](../../Docs/Save.md), [setup](../../Docs/Setup.md), [troubleshooting](../../Troubleshooting/README.md).

- [Original V announcement, 2006-12-11](https://gbatemp.net/threads/new-ds-flash-kit-ez-flash-v.40536/).
- [New Year Edition announcement, 2007-12-26](https://gbatemp.net/threads/ez-flash-v-new-year-edition.69827/).
- [Contemporary V Plus hardware review](https://gbatemp.net/threads/ez-flash-v-plus.95238/).
- [Historical branch-compatibility index](https://wiki.gbatemp.net/wiki/Ultimate_Flashcart_Download_Index).

- [Manufacturer-hosted August 20, 2010 support announcement: RC17 versus Vi firmware[101] OB2](http://web.archive.org/web/20100906174554id_/http://www.ezflash.cn:80/discuz/viewthread.php?tid=14461&extra=page%3D1), authored by displayed supermoderator 听风; actually captured September 6.

Last verified: 2027-01-01 for this branch/source follow-up. Original manufacturer 2.0RC20, 3.0OB8 and v108a packages were statically inventoried and fingerprinted in the [package records](../../Resources/Research/Claims/ds_gb_packages.json); this does not validate every historical build or transition. The linked support announcement distinguishes installed Vi firmware branches. No physical hardware testing or updater execution was performed.
