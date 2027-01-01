"""Build the visual reference pages from visually reviewed photograph records.

No remote images are fetched. The unchanged local originals are checked against
their recorded hashes. Run after editing Resources/Images/manifest.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'Resources' / 'Images'


def heading(number, title, level=2):
    return f'<a id="{number}"></a>\n{"#" * level} [{number}] {title}\n\n'


def archived_image(record):
    """Use only an archive replay actually recorded by the image researcher."""
    return record.get('archive_image_url') or record.get('image_access', {}).get('archive_url')


def original_and_archive(record):
    text = f'[Original image]({record["image_url"]})'
    if archived_image(record):
        text += f', [actual archive]({archived_image(record)})'
    return text


def image_review(record):
    """Summarize explicit pixel-review metadata without upgrading page access."""
    status = str(record.get('visual_status', '')).lower()
    negative = ('uninspected', 'not inspected', 'not independently visually inspected',
                'not visually inspected', 'visual review pending')
    if any(phrase in status for phrase in negative):
        return 'Original pixels not inspected; source reference only.'
    if 'inspected' in status:
        date = record.get('visual_checked_on') or record.get('checked_on')
        return 'Original pixels inspected' + (f' on {date}.' if date else '.')
    return 'Image inspection not established in this record; source reference only.'


def figure(photo):
    local = '../../' + photo['local_path']
    text = f'![{photo["view"]}: {photo["model"]}]({local})\n\n'
    text += f'**{photo["image_id"]}: {photo["caption"]}**\n\n'
    text += f'{photo["limitations"]}\n\n'
    text += f'[Open full-resolution photo]({local}) ({photo["width"]} × {photo["height"]}) · '
    text += f'Photo: [Game Boy Advance Encyclopedia / GBASP]({photo["source_page"]}) · '
    text += '[Noncommercial photo permission](https://gbasp.ru/rules-en.html). '
    text += 'Unchanged source image; photograph date unknown.\n\n'
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    check = parser.parse_args().check
    photos = json.loads((FOLDER / 'manifest.json').read_text(encoding='utf-8'))
    by_id = {p['image_id']: p for p in photos}
    if len(by_id) != len(photos):
        raise SystemExit('Duplicate image ID')
    for photo in photos:
        path = (ROOT / photo['local_path']).resolve()
        if not path.is_relative_to(ROOT / 'Assets' / 'Reference'):
            raise SystemExit('Photograph path outside Assets/Reference')
        if hashlib.sha256(path.read_bytes()).hexdigest() != photo['sha256']:
            raise SystemExit(f'Original image bytes changed: {photo["image_id"]}')

    legacy = heading('1560', 'Legacy GBA visual references', 1)
    legacy += '[Return to Index](../../README.md#0000) | [Previous Section: image index](README.md) | [Next Section: modern GBA](Modern.md) | [Related Guides: models](../../Models/README.md) | [Sources](Source_Index.md#1557)\n\n'
    legacy += 'Use these photographs alongside the model identification and PCB categories. Each image is a photographed example, not a universal production specification. Open full resolution to read markings. Individual source entries retain their inspection dates.\n\n'
    sections = [
        ('1561', 'EZ-FLASH I: white and transparent examples', ['REF-002', 'REF-003', 'REF-004', 'REF-019', 'REF-020'], '../../Models/GBA/2002_EZ-Flash_I.md'),
        ('1562', 'EZ-FLASH II and PowerStar labels', ['REF-005', 'REF-006'], '../../Models/GBA/2003_EZ-Flash_II.md'),
        ('1563', 'EZ-FLASH III', ['REF-007'], '../../Models/GBA/2005_EZ-Flash_III.md'),
        ('1564', 'EZ-FLASH IV: miniSD and microSD presentations', ['REF-008'], '../../Models/GBA/2005_EZ-Flash_IV.md'),
        ('1565', 'EZ-FLASH IV Lite: shell size', ['REF-009'], '../../Models/GBA/2006_EZ-Flash_IV_Lite.md'),
        ('1566', 'EZ-FLASH IV Lite Compact', ['REF-010'], '../../Models/GBA/2006_EZ-Flash_IV_Lite_Compact.md'),
        ('1567', 'EZ-FLASH IV Lite Deluxe', ['REF-011'], '../../Models/GBA/2006_EZ-Flash_IV_Lite_Deluxe.md'),
    ]
    legacy += ' | '.join(f'[{i} {title.split(":")[0]}](#{i})' for i, title, _, _ in sections) + ' | [1568 Reform](#1568)\n\n'
    for ident, title, identifiers, target in sections:
        legacy += heading(ident, title) + f'[Model reference]({target})\n\n'
        legacy += ''.join(figure(by_id[i]) for i in identifiers)
        if ident == '1561':
            legacy += 'Original manufacturer captures also preserve a [cream writer beside the GBA loader](http://web.archive.org/web/20021231082501/http://ezflash.com.cn:80/photos/desk.jpg), [its cartridge bay](http://web.archive.org/web/20021003062823/http://ezflash.com.cn:80/photos/desk2.jpg), and a [translucent writer with an EZ-Cart 128Mb label](http://web.archive.org/web/20021231083557/http://ezflash.com.cn:80/photos/desk3.jpg). The first two photographs visibly credit Borden. The [English client screenshot](http://web.archive.org/web/20021018141345/http://ezflash.com.cn:80/photos/client_eng.jpg) provides original interface context. All were inspected as archived pixels, but no fitted chip inventory is readable. Their unknown reuse rights keep them as source links; capture dates are not photograph or first-sale dates.\n\n'
            legacy += 'An additional [blue-board close-up](https://gbasp.ru/img/ezflashhistory1/image13.webp) in the [GBASP history](https://gbasp.ru/ezflashhistory1-en.html) visibly reads `EZ-Cart 128/256` and `CaiBird-BDN 2002`. It shows traces and contacts rather than fitted memory faces; neither a measured capacity nor a manufacture date follows from that marking alone.\n\n'
        if ident == '1562':
            legacy += '[SimonB’s original 2004 review](https://www.gbadev.org/index.php?showinfo=1285) includes an inspected [EZ230 board view](https://www.gbadev.org/hardware/ezf204s.jpg). Its small 190-pixel source shows four large packages and a coin cell, but not reliable complete chip identifiers. No higher-resolution URL or capacity is inferred.\n\n'
        if ident == '1563':
            legacy += 'The [March 20, 2026 owner thread](https://gbatemp.net/threads/ez-flash-iii-3-help.680511/) adds [two opened 1Gb-labelled III samples](https://gbatemp.net/attachments/1774035318156-png.563398/) and [a closer battery-side view](https://gbatemp.net/attachments/1774035332497-png.563399/). Both unchanged originals were inspected. Panasonic / 3V / JAPAN / plus polarity are readable, while complete cell/IC suffixes and a PCB revision code remain unestablished. The close-up is not the opposite PCB side. Suggested repairs in the thread have no completed outcome, and unknown reuse rights keep these as credited source links.\n\n'
            legacy += 'The same capacity-identified review also links an [EZManager 2.22 NAND listing](https://web.archive.org/web/20160613094022id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/untitled12.jpg) and [a second client capture](https://web.archive.org/web/20160613093558id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/untitled1-1.jpg). Their visible 1024MB EZ-DISK, Saver folder and root .inv examples supply specific 8 Gbit software context. The second transfer is only at 71%. Separate [NDSLoader V1.72](https://web.archive.org/web/20160613093017id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/IMG_1264FIXED.jpg) and [GBA file-list](https://web.archive.org/web/20160613031830id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/IMG_1252FIXED.jpg) photographs identify pictured interfaces; none exposes fitted components or raw save encoding. All four originals were inspected unchanged, with received hashes matching their recorded archive digests. Unknown reuse rights keep them as credited source links.\n\n'
            legacy += 'The [December 25, 2007 DS Database review](https://dsdatabase.org/ezflashiii.html) supplies recovered 3072 × 2304 photographs of an [amber writer with an original cartridge](http://web.archive.org/web/20160613093749id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/IMG_1239FIXED.jpg) and [the reviewed III 8Gb cartridge in the writer](http://web.archive.org/web/20160613093045id_/http://i142.photobucket.com/albums/r98/PharaohsVizier/IMG_1242FIXED.jpg). The review calls it EZ Writer II. Neither view exposes a readable underside type identifier, so shell color does not distinguish Writer2 from Writer3. Unknown reuse rights keep these as source links.\n\n'
        if ident == '1564':
            legacy += 'Two additional **IV-family comparative owner references** keep their exact subtype unassigned: [an unlabelled exterior](http://i124.photobucket.com/albums/p4/dark_emty_soul2/20131004_192242.jpg) and [the owner EZ414 /2006.08 board](http://i124.photobucket.com/albums/p4/dark_emty_soul2/20131004_193235.jpg). Complete memory markings and readable Deluxe branding are absent. Their publisher watermarks remain unchanged, and no reuse grant was found, so these remain source links only. The separately author-identified Scorpei Deluxe pair is presented below with its recorded license.\n\n'
            legacy += 'FAST6191’s [February 10, 2015 staff review](http://web.archive.org/web/20150212101011id_/http://gbatemp.net:80/threads/new-ez4-sdhc-in-house-at-gbatemp.381182/) adds actual [blue component-side](http://web.archive.org/web/20150505151831id_/http://s2.filetrip.net/p/46/256202-EZ4%20new%20PCB%20Back%201.JPG.big.jpg), socket/cell-side and blue/green comparison photographs in its archived gallery. The blue board reads `EZ402TF 2014.08.14`; the older green comparison reads `EZ402 2006.03`. These printed identifiers and the dated reviewed sample are separate from manufacture and first-sale dates. The full memory suffixes and CR2025 identification are the reviewer’s transcriptions where the original pixels are faint or partly covered; they are not independent readings of every character. See the [revision gallery](../../Hardware/Revisions/ez-flash-iv-fullsize-microsd.md) for the four individually identified source views and limitations; the [source ledger](../Research/Claims/legacy_images.json) retains received-image hashes. Reported usable NOR, nominal component density and a battery’s charging behavior are separate questions. Unknown reuse rights keep these views as credited source links.\n\n'
            legacy += 'The [manufacturer’s archived MicroSD product page](http://web.archive.org/web/20150213041028id_/http://www.ezflash.cn:80/ez-flash-iv-microsd/) advertises 2–32 GB cards and preinstalled kernel 1.75 by February 13, 2015. Its inspected [cartridge and tray](http://web.archive.org/web/20150426185233id_/http://www.ezflash.cn/wp-content/uploads/2015/02/EZ4-1-1.jpg), [three cartridges](http://web.archive.org/web/20150426185143id_/http://www.ezflash.cn/wp-content/uploads/2015/02/EZ4-2-2.jpg) and [cartridge on the box](http://web.archive.org/web/20150426185241id_/http://www.ezflash.cn/wp-content/uploads/2015/02/EZ4-3-3.jpg) explicitly identify the full-size MicroSD version. These 800 × 532 originals show exterior labels, without PCB or battery evidence. The advertisement bound and separate image captures do not establish first sale or manufacture dates. No photo reuse grant was found, so these remain credited source links.\n\n'
        if ident == '1567':
            legacy += 'The [original Scorpei Deluxe review](http://web.archive.org/web/20071026213204id_/http://scorpei.com/EZflash_IV_deluxe.html) explicitly identifies this paired sample. Its author, Simon van de Berg, applies [CC BY-NC-SA 2.5 Netherlands](https://creativecommons.org/licenses/by-nc-sa/2.5/nl/) to the page content. The original JPEG bytes and printed credits are retained; navigation copies resize the complete composition. This license belongs to these images separately from the guide text.\n\n'
            legacy += '![Original Scorpei Deluxe logic-side PCB](../../Assets/Hardware/ez-flash-iv-lite-deluxe/original/scorpei-pcb-back.jpg)\n\n**Logic side:** EZ414 /2006.08 and Altera MAX II EPM240GT100C5 are readable; U6 remains uncertain. Photo: Simon van de Berg / Scorpei, CC BY-NC-SA 2.5 NL.\n\n'
            legacy += '![Original Scorpei Deluxe socket and battery side](../../Assets/Hardware/ez-flash-iv-lite-deluxe/original/scorpei-pcb-front.jpg)\n\n**Socket/battery side:** U8 reads JAPAN /84VZ128D-70; no manufacturer-prefix, density or complete cell-type inference. U9 is obscured by the cell. Photo: Simon van de Berg / Scorpei, CC BY-NC-SA 2.5 NL. The paired sample does not resolve every Deluxe SRAM specification.\n\n'
    legacy += heading('1568', 'Reform and remaining board views')
    legacy += 'Tonchiki’s [original Reform review](https://tonchikiroku.com/ez-flash-reform/) supplies inspected [logic-side PCB](https://tonchikiroku.com/wp-content/uploads/2018/02/ezflash_reform_05.jpg) and [battery/card-socket-side PCB](https://tonchikiroku.com/wp-content/uploads/2018/02/ezflash_reform_06.jpg) photographs. The original 570-pixel images expose a blue board, MAX II package, coin-cell holder and removable upper shell strip. Some small memory markings remain difficult to read; the pictures do not establish all production batches. Reuse permission was not located, so these remain original-source links.\n\n'
    legacy += 'The same review shows [the removable strip](https://tonchikiroku.com/wp-content/uploads/2018/02/ezflash_reform_04.jpg) and [the shortened shell flush with a DS Lite](https://tonchikiroku.com/wp-content/uploads/2018/02/ezflash_reform_11.jpg). These are Reform-specific references. Shared stock software or similar shell dimensions do not establish identical Lite/Compact/Deluxe memory. [Reform model reference](../../Models/GBA/2017_EZ-Flash_Reform.md).\n'

    modern = heading('1570', 'Modern GBA visual references', 1)
    modern += '[Return to Index](../../README.md#0000) | [Previous Section: legacy GBA](Legacy.md) | [Next Section: GB and DS](GB_DS.md) | [Related Guides: models](../../Models/README.md) | [Sources](Source_Index.md#1558)\n\n'
    modern += 'Original Omega, original Omega DE Rev A/B, Air and the separate blue DE B require different identification. Local hardware photographs were inspected on 2026-12-29; additional source entries retain their individual review dates. Captions stop where the visible evidence stops.\n\n'
    modern += '[1571 Boards](#1571) | [1572 Mode switch](#1572) | [1573 Original DE revisions](#1573) | [1574 Air and BLUE](#1574) | [1575 Version-labeled menus](#1575)\n\n'
    modern += heading('1571', 'Omega and original DE: battery-side boards')
    modern += figure(by_id['REF-012'])
    modern += 'BZL’s [April 2024 original-OMEGA review](https://blog.bzl-web.com/entry/2024/04/12/002944) supplies another [battery/socket-side photograph](https://cdn-ak.f.st-hatena.com/images/fotolife/B/BZL/20240411/20240411212041.jpg) and [opposite logic-side photograph](https://cdn-ak.f.st-hatena.com/images/fotolife/B/BZL/20240411/20240411212051.jpg). Both were inspected unchanged. The `Omega` identifier is visible, but complete chip and cell models remain unresolved. These are original OMEGA references, not original-DE Rev B evidence. Unknown reuse rights keep them as original-source links.\n\n'
    modern += '[Omega PCB reference](../../Models/GBA/2018_EZ-Flash_Omega.md#20606) | [Original DE PCB reference](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20706). The manufacturer programming document provides the other-side chip map; do not read a battery-side photograph as a complete component inventory.\n\n'
    modern += heading('1572', 'Original DE A/B mode switch')
    modern += figure(by_id['REF-013'])
    modern += 'Identify the physical switch before following [original-DE operating-mode instructions](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20739). Move it only as documented with the console powered off. The switch letters do not identify the FPGA hardware revision.\n\n'
    modern += heading('1573', 'Original DE hardware Rev A versus Rev B')
    modern += 'Use the FPGA-side markings documented in the [model reference](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20704): original `OMEGA DE` / LX9 versus `EZODE` / LX16. Original hardware Rev B shares the original-DE kernel branch and is distinct from the later blue `EZODE-B` product. A seller title containing “B” is insufficient.\n\n'
    modern += heading('1574', 'Air and the separate blue DE B')
    modern += 'Consult [Air identification](../../Models/GBA/2025_EZ-Flash_Air.md#20805) and [DE B identification](../../Models/GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20905). The public [BLUE sleep/state report](https://www.reddit.com/r/EzFlash/comments/1w4n2oi/ez_flash_omega_definitive_edition_b_ezodeb/) includes an inspected [full-resolution EZODE-B board photograph](https://i.redd.it/j21gywq4oymh1.jpeg). Its printed board name and Spansion `98WS01GPF0FW003` marking are legible; the dark FPGA suffix is not assigned. This is one photographed unit, with no view of the opposite side. Unknown redistribution rights keep it as an original-source link.\n\n'
    modern += 'A clear, permission-documented set of both PCB sides remains open for these newer products; no original-DE picture is substituted for either one. The linked model evidence separates visible components from the reported behavior of a cartridge.\n\n'
    modern += 'A separate [issue16 repair photograph](https://github.com/ChimeraGaming/EZ-Flash_Guide/issues/16#issuecomment-5861767565), also published in a [Reddit post](https://www.reddit.com/r/EzFlash/comments/1wr9oxu/), shows the component face of an author-reported blue sample with readable `FM28V100-TG`. It is already altered: the annotated footprint has no component. It does not show an opposite `EZODE-B` identifier, a reliable cell type or a verified oscillator frequency/orientation, and must not be paired with the other user’s rear-board photograph. The two postings show the same annotated composition, not two specimens. [Exact source context](Source_Index.md#image-blue_sylviojoao_repair_fram_side).\n\n'
    modern += heading('1575', 'Version-labeled menus and save commands')
    modern_views = {p['image_id']: p for p in json.loads((ROOT / 'Resources/Research/Claims/modern_images.json').read_text(encoding='utf-8'))}
    def menu_link(image_id, label):
        record = modern_views[image_id]
        return f'[{label}]({record.get("direct_image_url") or record["source_page"]})'
    modern += 'These actual screenshots were inspected on 2026-12-30. They illustrate particular software versions; displayed clocks and forum-edit dates do not date a release. Keep them beside the matching model instructions.\n\n'
    modern += '- **Original Omega:** ' + menu_link('omega_taruru_settings_fw7_k107', 'Taruru’s settings photograph') + ' visibly shows `FW:7 K:1.07`. The separate ' + menu_link('omega_taruru_update_progress', 'update-progress photograph') + ' is at 75%, not completion. The article identifies Omega despite the reused image filenames.\n'
    modern += '- **Original DE:** ' + menu_link('official_de_manual_p11_help', 'manufacturer FAQ page 11') + ' shows `FW:1 K:1.0`, with no Rev A/B label. ' + menu_link('official_de_manual_p8_nor', 'Page 8’s NOR menu') + ' shows `LOAD SAV FILE` and `SAVE SAV FILE`; the accompanying text limits those transfers to the first NOR game. See [DE save management](../../Models/GBA/2021_EZ-Flash_Omega_Definitive_Edition.md#20726) for directions and backup timing.\n'
    modern += '- **Air:** ' + menu_link('official_air_manual_p5_help', 'manufacturer FAQ page 5') + ' explicitly shows `Rev.Air` and `FW:1 K:1.00`. This is an older manual example, not the current FW5/K1.06 package.\n'
    modern += '- **Separate blue DE B:** ' + menu_link('blue_wokann_help_fw1_k101', 'Wokann’s original help-screen image') + ' shows `Rev.BLUE` and `FW:1 K:1.01`. It identifies that pictured software, not the complete PCB or current FW3/K1.02 package.\n\n'
    modern += 'These additional images remain source links because their individual reuse grants were not established. The [source-image entries](Source_Index.md#1558) retain exact captions, documents/pages, inspection status and remaining limits.\n'

    index = heading('1550', 'Photographs and visual references', 1)
    index += '[Return to Index](../../README.md#0000) | [Previous Section: sources](../README.md) | [Next Section: legacy GBA](Legacy.md) | [Related Guides: models](../../Models/README.md) | [Research status](../../RESEARCH_STATUS.md)\n\n'
    index += 'Real hardware photographs help answer “which cartridge is this?” and “does my board match these instructions?” This catalog keeps the original images, visible details, exact sources and limits together. The traditional text guide remains readable without the pictures; its captions and source links are also exported to the text edition.\n\n'
    index += 'The [photo reference companion](Photo_Companion.md) collects the 20 local photographs on large, uncropped PDF pages with captions, credits and original-source links. The download is 60.02 MB; individual full-resolution photographs remain available below.\n\n'
    index += '[1551 Choose a reference](#1551) | [1552 Family overview](#1552) | [1553 Read photographs](#1553) | [1554 Attribution](#1554) | [1555 Missing views](#1555)\n\n'
    index += heading('1551', 'Choose a visual reference')
    index += '| Hardware or task | Reference |\n| --- | --- |\n'
    index += '| I / II / PowerStar / III | [Early labels, writer, packaging and a battery-side I board](Legacy.md#1561) |\n'
    index += '| IV / IV Lite / Compact / Deluxe / Reform | [Shell and label comparisons](Legacy.md#1564) |\n'
    index += '| Omega / original DE | [Boards, batteries and mode switch](Modern.md) |\n'
    index += '| Original DE Rev A/B / separate DE B / Air | [Revision distinctions and remaining photo evidence](Modern.md#1573) |\n'
    index += '| Junior / 3-in-1 / V / V Plus / Vi / Parallel | [GB and DS source-image directory](GB_DS.md) |\n'
    index += '| Redux | [Manufacturer and review exterior/packaging views](Source_Index.md#16800) |\n'
    index += '| Save prompts and emulator tools | [Original interface views](GB_DS.md#1595) |\n'
    index += '| Modern GBA version screens and NOR save commands | [Version-labeled menus](Modern.md#1575) |\n'
    index += '| Community tools and emulator interfaces | [Original Satoru screenshots](Source_Index.md#16801) |\n\n'
    index += heading('1552', 'Family overview') + figure(by_id['REF-001'])
    index += 'For packaging comparisons, open the [six-box original photograph](https://gbasp.ru/img/ezflashparallel/image2.webp) and its [caption and limits](Source_Index.md#image-dsgb-img-081). The white DS-family box remains unassigned; packaging does not identify the board inside.\n\n'
    index += heading('1553', 'Read photographs as evidence')
    index += 'Start with the full printed model name, shell/card-slot arrangement and board silkscreen. Compare the complete chip part number rather than a similar-looking package. A capacity printed in Mb is a bit value; divide by eight for MiB where the memory uses binary megabit units. Identify both PCB sides before applying a revision-specific repair or update.\n\n'
    index += 'A photograph can establish a visible component on that unit. It cannot establish that the unit is electrically healthy, that every production run used the same part, or that a replacement battery is appropriate. Prior repairs and shell swaps are possible. Document which side, revision and markings actually match.\n\n'
    index += heading('1554', 'Attribution and image permissions')
    index += 'The local photographs are credited beside every use to their exact GBASP source page. The publisher’s [terms](https://gbasp.ru/rules-en.html) and current article footer permit noncommercial use of photographs with an active link to the original page. This permission was checked on 2026-12-29. It does not extend to copying the article text or imply that every third-party image found on the web has the same permission.\n\n'
    index += 'The images retain their original bytes, including any source annotations. Their rights and reuse conditions are separate from this repository’s custom text license. The [image manifest](manifest.json) records source URLs, dimensions, visible revision, review date, limits and file hashes. Links to images with unestablished redistribution rights stay as original-source references.\n\n'
    index += heading('1555', 'Views still being researched')
    index += '| Needed view | What it would help resolve |\n| --- | --- |\n'
    index += '| Readable Writer3 underside identifier and both board sides | Separate the actual writer hardware from similar shells and the EZ2Writer application name |\n'
    index += '| Original DE Rev B paired board photographs with LX16 and complete memory markings | Corroborate component substitutions on one identified unit |\n'
    index += '| BLUE paired identified board faces and readable fitted cell | Connect the rear EZODE-B identifier with complete front-side component markings; the separate altered repair photo is not that pair |\n'
    index += '| Model/version-labeled current save-backup prompt | Connect a real interface to its exact kernel and firmware; the device clock is not a release date |\n'
    index += '| Vi board markings and software hardware ID from the same unit | Correlate a physical board with an updater branch without relying on a camera filename |\n'
    index += '| Legible Deluxe SRAM and II 768 Mbit save-memory packages | Resolve documented density conflicts and currently unknown fitted parts |\n\n'
    index += 'Priorities are both PCB sides for each production revision, complete battery markings and attachment, readable memory/FPGA packages, original-DE FPGA-side comparisons, Air/BLUE boards, and version-labeled menu/save prompts. [Research image records](../Research/Claims/ds_gb_images.json) also distinguish a URL discovered in a page from an image actually inspected. Neither a guessed filename nor an automated image-search caption is accepted as a board identification.\n'

    gb_ds = heading('1590', 'Game Boy and Nintendo DS visual references', 1)
    gb_ds += '[Return to Index](../../README.md#0000) | [Previous Section: modern GBA](Modern.md) | [Next Section: source index](Source_Index.md) | [Related Guides: models](../../Models/README.md) | [Sources](Source_Index.md#1559)\n\n'
    gb_ds += 'Local photographs below were visually inspected. The additional original-source links identify the exact image and its context; a source-captioned image is not silently presented as a photograph independently inspected by this guide.\n\n'
    gb_ds += '[1591 Junior](#1591) | [1592 3in1](#1592) | [1593 V, V Plus and Vi](#1593) | [1594 Parallel](#1594) | [1595 Interface views](#1595)\n\n'
    gb_ds += heading('1591', 'Junior board and save references')
    gb_ds += figure(by_id['REF-018'])
    gb_ds += 'The taller GB-shaped Junior is visible in the [family overview](README.md#1552). For components, compare [Daid’s original hardware survey](https://github.com/daid/ezflashjr/blob/master/hardware/README.md), including its [front](https://raw.githubusercontent.com/daid/ezflashjr/master/hardware/photos/front.jpg) and [back](https://raw.githubusercontent.com/daid/ezflashjr/master/hardware/photos/back.jpg) photographs. The [current board notes](https://github.com/lukesau/ezgb/blob/main/docs/hardware-board.md) document substitutions and addressable memory, so one early photograph cannot establish all later boards. Image redistribution permission for the survey was not established; these remain source links. [Junior model reference](../../Models/GB/2019_EZ-Flash_Junior.md).\n\n'
    gb_ds += heading('1592', '3in1 shell and PCB identification') + figure(by_id['REF-016'])
    gb_ds += 'The [original photographic identification thread](https://gbatemp.net/threads/how-to-tell-which-version-of-the-3in1-you-have.130659/) distinguishes printed PCB IDs. Its community revision numbers are not interchangeable with every loader’s detection labels. Contributor photographs remain linked at the source because their redistribution permission is unknown.\n\n'
    ds_images = json.loads((ROOT / 'Resources/Research/Claims/ds_gb_images.json').read_text(encoding='utf-8'))
    images = {p['image_id']: p for p in ds_images}
    gb_ds += '| Printed PCB / source description | Front | Reverse |\n| --- | --- | --- |\n'
    for pcb, front, reverse in [('EZ5C10 / original Lite', '013', '014'), ('EZ5C13 / New3in1', '015', '016'), ('EZ5C3 / Plus', '017', '018'), ('EZ5C11 / later non-Plus', '019', '020')]:
        one, two = images['DSGB-IMG-' + front], images['DSGB-IMG-' + reverse]
        gb_ds += f'| {pcb} | {original_and_archive(one)} | {original_and_archive(two)} |\n'
    gb_ds += '\nThe table preserves that thread’s descriptions; the printed PCB code and board color alone do not establish Plus identity or 64 MiB NOR. `EZ5C3 03/2008` appears on both its blue board and an independently photographed green board. The clearer green example’s M6MGT321S4TP package identifies 4 Mbit SRAM in that package, separate from the cart’s main NOR. See the [3in1 memory evidence](../../Models/GBA_NDS/2007_EZ-Flash_3in1.md#21211).\n\n'
    gb_ds += f'The thread also preserves a full-size EZ5C5 view: {original_and_archive(images["DSGB-IMG-021"])}. The recorded archive links are useful where the current attachment host denies access. Follow the [3in1 model page](../../Models/GBA_NDS/2007_EZ-Flash_3in1.md) for NOR capacities, software limits and battery-retained saves. A board photograph does not prove that a particular loader uses all its memory.\n\n'
    gb_ds += heading('1593', 'V, V Plus and Vi') + figure(by_id['REF-014']) + figure(by_id['REF-015'])
    gb_ds += 'For V Plus and Vi packaging, the [2008 manufacturer product snapshot](http://web.archive.org/web/20080828040711/http://www.ezflash.cn:80/products.htm) and [2009 snapshot](http://web.archive.org/web/20090329003043/http://www.ezflash.cn:80/products.htm) preserve original image references. The [2009 news snapshot](http://web.archive.org/web/20090330122739/http://www.ezflash.cn:80/news.htm) distinguishes Vi Standard and Express bundles. A bundle name describes packaging; the Vi’s actual hardware ID still determines its software branch.\n\n'
    gb_ds += 'Additional inspected original-source views, with recorded archive copies where available:\n\n'
    gb_ds += '- Original V board: ' + original_and_archive(images['DSGB-IMG-079']) + ' (logic side), ' + original_and_archive(images['DSGB-IMG-080']) + ' (socket side), from [xavmax\'s January 2007 review](' + images['DSGB-IMG-079']['source_page'] + '). The fitted Actel ProASIC3 `A3P250 / VQG100 / 0641` is readable; the scuffed U1 marking and complete small-chip/oscillator identifiers are not. Two faces of one sample do not establish NYE/Plus/Vi internals or a numerical PCB revision.\n'
    gb_ds += '- [Original and New Year Edition box comparison](' + archived_image(images['DSGB-IMG-023']) + '): two box fronts, not a PCB comparison or proof of identical internals.\n'
    gb_ds += '- [V and V Plus front labels](' + archived_image(images['DSGB-IMG-053']) + '): Plus at left and V at right. The same review’s [HELP screen](' + archived_image(images['DSGB-IMG-055']) + ') explicitly reads `EZ5 1.8x open beta3`; it is a legacy interface example.\n'
    gb_ds += '- [Vi socket-side board](' + archived_image(images['DSGB-IMG-065']) + ') and [logic-side board](' + archived_image(images['DSGB-IMG-066']) + '): yuye’s photographs, credited in FAST6191’s long-term review. The logic side visibly reads `EZ5081`, `2009/04` and `XC3S50A`; the complete memory part is unresolved. These markings and the camera filename do not establish software hardware ID 705 or 805.\n\n'
    gb_ds += 'The [detailed source entries](Source_Index.md#1559) retain contributor credit, original pages, review dates and limits for all these views. Image-specific reuse permission remains unestablished, so they are linked rather than published as local assets.\n\n'
    gb_ds += heading('1594', 'Parallel') + figure(by_id['REF-017'])
    gb_ds += 'The [launch-era manufacturer page](http://web.archive.org/web/20240306135104/https://www.ezflash.cn/product/ez-flash-parallel/) preserves additional original views. Its November 2023 image-upload path is not proof of a November 2023 retail release. See [Parallel identification and date evidence](../../Models/All_DS/2023_EZ-Flash_Parallel.md).\n\n'
    gb_ds += heading('1595', 'Original interface and procedure views')
    gb_ds += '**Junior pending-save confirmation.** [BACKUPSAVE view](https://gbasp.ru/img/ezflashjunior/backupsave.webp) in [GBASP’s review](https://gbasp.ru/ezflashjunior-en.html). Historical stock interface; not a claim about every FW6/FW7 build.\n\n'
    gb_ds += '**Junior automatic backup and time.** [SET view](https://gbasp.ru/img/ezflashjunior/settings.webp) in [the same review](https://gbasp.ru/ezflashjunior-en.html). Read the installed kernel’s menu; automatic backup changes confirmation behavior.\n\n'
    gb_ds += '**Junior version identification.** [HELP view](https://gbasp.ru/img/ezflashjunior/help.webp). Inspected pixels explicitly show `FW5 / K1.05e`; historical example, not the current release.\n\n'
    gb_ds += '**Junior update completion.** [Completed-update view](https://gbasp.ru/img/ezflashjunior/finishupdate4.webp). Actual screen says current 4, target 5 and 100%; the filename does not identify the target.\n\n'
    gb_ds += '**V options and states.** [Options](https://gbasp.ru/img/ezflashv/image12.webp), [state menu](https://gbasp.ru/img/ezflashv/image14.webp), [source review](https://gbasp.ru/ezflashv-en.html). Historical kernel examples; not proof of support in every release.\n\n'
    gb_ds += '**Parallel per-game configuration.** [Options view](https://gbasp.ru/img/ezflashparallel/image10.webp), [source review](https://gbasp.ru/ezflashparallel-en.html). Ordinary save-slot selection is visible; it is not a state menu or proof of every game’s compatibility.\n\n'
    gb_ds += '**Parallel save extension.** [Filesystem view](https://gbasp.ru/img/ezflashparallel/image14.webp). Pictured setting is `.sav`; inspected stock 1.06 configuration defaults to `.nds.sav`. Match the actual installed setting before moving saves.\n\n'
    gb_ds += '**Satoru Multi-Patcher.** [Inspected original interface screenshots](Source_Index.md#16801). Create ROM, folder processing, patch and saves pages; match patcher/emulator versions.\n\n'
    gb_ds += '**Junior on Game Boy Player and GBI:** k-u-r-u-p-t’s inspected [GBP HELP view](' + images['DSGB-IMG-071']['image_url'] + ') and [GBI HELP view](' + images['DSGB-IMG-073']['image_url'] + ') explicitly show `FW6 K1.06e`. The later [kernel-mod HELP view](' + images['DSGB-IMG-075']['image_url'] + ') adds `MOD 1.0`, while a separate [GBI loading splash](' + images['DSGB-IMG-078']['image_url'] + ') shows `FW6-MOD 1.0`. These are contributor screenshots from [the original test report](https://github.com/lukesau/ezgb/issues/16), not this guide’s hardware tests or evidence for every board, save operation or boot-software version. The [Junior community profile](../Community/Junior.md#1533) retains the version-specific reports.\n\n'
    gb_ds += 'These interface images remain original-source links until image-specific reuse scope is established. Do not label a recreation as a genuine screenshot. [Satoru saving](../Community/Satoru.md#1584) and [cartridge save timing](../../Docs/Save.md#0702) explain the separate emulator and physical-storage stages.\n'

    index += '\n[Original image-source index](Source_Index.md): additional manufacturer, review and contributor views for hardware not yet represented by a local photograph.\n'
    sources = heading('1556', 'Original image-source index', 1)
    sources += '[Return to Index](../../README.md#0000) | [Previous Section: GB and DS](GB_DS.md) | [Next Section: sources and evidence](../README.md) | [Related Guides: visual index](README.md)\n\n'
    sources += 'On the guide website, use [homepage search](../../README.md) with a model name or exact image ID. Use Ctrl+F to find text within this long index. Each entry gives the actual caption, inspection status and remaining limits beside its original links. A source page being accessible does not mean its image was inspected. These are documentary image checks, not physical hardware tests. Dates belong to the individual source records.\n\n'
    sources += '[Legacy GBA](#1557) | [Modern GBA](#1558) | [Game Boy and DS](#1559) | [Redux exteriors](#16800) | [Community interfaces](#16801)\n\n'
    inspected = {p['image_url']: p for p in photos}
    def safe(value):
        return str(value).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('|', '\\|').replace('\n', ' ')
    image_anchors = set()
    for ident, title, dataset in [('1557', 'Legacy GBA sources', 'legacy_images'), ('1558', 'Modern GBA sources', 'modern_images'), ('1559', 'Game Boy and DS sources', 'ds_gb_images'), ('16800', 'Redux historical exterior sources', 'redux_image_candidates'), ('16801', 'Community interface sources', 'community_images')]:
        sources += heading(ident, title)
        source_file = ROOT / 'Resources/Research/Claims' / (dataset + '.json')
        records = json.loads(source_file.read_text(encoding='utf-8'))
        sources += f'[Detailed access, attribution and rights records](../Research/Claims/{dataset}.json). Source-page access alone is not image inspection.\n\n'
        seen = set()
        for item in records:
            url = item.get('image_url') or item.get('direct_image_url')
            page = item.get('source_page')
            if not page:
                raise ValueError(f'Missing original source-page URL: {source_file.name}')
            # Distinct embedded figures can share one public archive address.
            key = url or (page, item.get('source_locator') or item['image_id'])
            if key in seen:
                continue
            seen.add(key)
            view = item.get('view') or item.get('kind') or item.get('caption') or 'Source image'
            name = safe(item.get('model', 'Unspecified model') + ': ' + view)
            image_id = safe(item['image_id'])
            anchor_id = 'image-' + re.sub(r'[^a-z0-9_-]+', '-', item['image_id'].lower()).strip('-')
            if anchor_id == 'image-' or anchor_id in image_anchors:
                raise ValueError(f'Empty or repeated image anchor: {item["image_id"]}')
            image_anchors.add(anchor_id)
            links = f'[Source page]({page}), [image]({url})' if url else f'[Source document / embedded figure]({page})'
            archived_page = item.get('archive_source_page') or item.get('source_page_archive')
            if archived_page and archived_page != page:
                links += f', [archived source page]({archived_page})'
            if archived_image(item):
                links += f', [actual archived image]({archived_image(item)})'
            local_photo = inspected.get(url)
            if local_photo:
                status = 'Original pixels inspected on ' + local_photo['visually_inspected_on'] + '; unchanged local ' + local_photo['image_id'] + '.'
                links += f', [local photo {local_photo["image_id"]}](../../{local_photo["local_path"]})'
            else:
                status = image_review(item)
            sources += f'### <a id="{anchor_id}"></a>{name} (`{image_id}`)\n\n{links}\n\n'
            attribution = local_photo.get('attribution') if local_photo else item.get('author') or item.get('source_author') or item.get('photographer_credit') or item.get('attribution')
            if attribution:
                sources += '**Credit:** ' + safe(attribution) + '\n\n'
            caption = item.get('caption')
            if caption:
                sources += safe(caption) + '\n\n'
            revision = item.get('revision')
            if revision:
                sources += '**Context:** ' + safe(revision).rstrip('.') + '.\n\n'
            embedded = item.get('embedded_asset')
            if embedded:
                sources += '**Embedded figure:** `' + safe(embedded['manual_member']) + '`, MIME part ' + safe(embedded['mime_part']) + '. The source link opens its recorded archive; a standalone public image address was not observed.\n\n'
            sources += '**Image review:** ' + safe(status) + '\n\n'
            if item.get('checked_on'):
                sources += '**Record checked:** ' + safe(item['checked_on']) + '.\n\n'
            if item.get('limitations'):
                sources += '**Limits:** ' + safe(item['limitations']) + '\n\n'
            rights = local_photo['license'] if local_photo else item.get('license_status') or item.get('license')
            if rights:
                sources += '**Reuse:** ' + safe(rights)
                if local_photo:
                    sources += f'. [Publisher terms]({local_photo["license_url"]}).'
                sources += '\n\n'
            sources += '\n'
        sources += '\n'
    outputs = {'README.md': index, 'Legacy.md': legacy, 'Modern.md': modern, 'GB_DS.md': gb_ds, 'Source_Index.md': sources}
    stale = []
    for name, content in outputs.items():
        path = FOLDER / name
        expected = content.rstrip() + '\n'
        if check:
            if not path.exists() or path.read_text(encoding='utf-8') != expected:
                stale.append(name)
        else:
            path.write_text(expected, encoding='utf-8')
    if stale:
        raise SystemExit('Stale visual pages: ' + ', '.join(stale))
    print(f'{len(photos)} unchanged photographs checked; {len(outputs)} visual pages ' + ('current' if check else 'built'))


if __name__ == '__main__':
    main()
