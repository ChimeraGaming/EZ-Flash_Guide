"""Regenerate indexes and comparison tables from the reviewed model records."""
from __future__ import annotations

import json
import re
from pathlib import Path
import os
from urllib.parse import quote, urlsplit
import argparse
from build_firmware_packages import render as render_package_index
from validate_guide import CATEGORIES

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'Resources' / 'Data'
CHECK = False
STALE = []


def records(suffix=''):
    result = []
    for family in ('legacy', 'modern', 'ds_gb', 'additional'):
        result.extend(json.loads((DATA / f'{family}{suffix}.json').read_text(encoding='utf-8')))
    return result


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    expected = text.rstrip() + '\n'
    if CHECK:
        if not p.exists() or p.read_text(encoding='utf-8') != expected:
            STALE.append(path)
    else:
        p.write_text(expected, encoding='utf-8')


def rel(path, origin):
    return quote(Path(os.path.relpath(ROOT / path, (ROOT / origin).parent)).as_posix(), safe='/')


def cell(value):
    if isinstance(value, list):
        value = '; '.join(str(x) for x in value)
    return str(value).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('|', '\\|').replace('\n', ' ')


def head(ident, title, level=2):
    return f'<a id="{ident}"></a>\n{"#" * level} [{ident}] {title}\n\n'


def table(headers, rows):
    return '| ' + ' | '.join(headers) + ' |\n| ' + ' | '.join(['---'] * len(headers)) + ' |\n' + ''.join('| ' + ' | '.join(cell(c) for c in row) + ' |\n' for row in rows) + '\n'


def model_link(m, origin):
    return f'[{m["name"]}]({rel(m["path"], origin)})'


def source_link(m, origin, section=46):
    return f'[Evidence]({rel(m["path"], origin)}#{m["id"] + section})'


def timeline_models(models):
    """Group by the evidenced year, never the historical path's filename year."""
    def year(model):
        match = re.search(r'(?<!\d)(?:19|20)\d{2}(?!\d)', model['release'])
        return int(match.group()) if match else 9999
    return sorted(models, key=year)


def build_directory(models):
    path = 'Models/README.md'
    text = head('0200', 'EZ-Flash model directory', 1)
    text += '[Return to Index](../README.md) | [Previous Section](../README.md#0100) | [Next Section](../Docs/Comparisons.md)\n\n'
    text += f'Applicable models: the {len(models)} separately documented products below. Updated 2026-12-30. Individual sources retain their review dates. This inventory separates marketed products from revisions and from ambiguous historical names. It does not claim that every regional label or component substitution has been recovered. Each actual model has the same 47 research categories; unresolved evidence remains visible.\n\n'
    text += 'Browse the [photographic hardware catalog](../Hardware/README.md), [visual identification tool](../Hardware/Identify.md), [revision and variant entries](../Hardware/Revisions/README.md) or [per-model galleries](../Hardware/Galleries/README.md). The detailed numbered directory below remains available.\n\n'
    text += head('0201', 'Product timeline')
    text += 'Grouped by evidenced year. Entries with an unknown day retain that uncertainty; order within a year does not establish first-sale order.\n\n'
    text += table(['Model', 'Release evidence, not filename year', 'Sources'], [(model_link(m,path),m['release'],source_link(m,path)) for m in timeline_models(models)])
    text += head('0202', 'Identify the cartridge')
    text += table(['Model', 'Identification', 'Console/slot context'], [(model_link(m,path),m['identity'],m['consoles']) for m in models])
    text += head('0203', 'Hardware revisions and marketed variants')
    revisions = [
        ('I', 'Original white EZ-Cart and later transparent revision; full board list Unknown.'),
        ('II', 'Original and PowerStar; storage capacities vary. Rechargeable-cell circuitry needs inspection.'),
        ('III', 'Capacity variants and OS generations; complete PCB map Unknown.'),
        ('IV', 'Original miniSD, later microSD; Lite, Lite Compact, and Lite Deluxe have separate entries. Compact is DS-oriented and rejects ordinary GBA loading in stock documentation.'),
        ('3-in-1', 'GBA-size/Lite shells, original/later boards, and Plus. Plus NOR capacity differs; software detection matters.'),
        ('V / V Plus / Vi', 'V New Year Edition is a V hardware variant. V Plus adds SDHC. Vi hardware IDs and updater compatibility must be distinguished.'),
        ('Redux', 'Historical 3DS identification reference. Exterior photographs do not establish a complete PCB or revision inventory.'),
        ('Reform', 'IV-family low-profile redesign. Do not infer all Lite/Deluxe kernel compatibility.'),
        ('Omega', 'Component revisions exist; no complete manufacturer chip-to-revision register recovered.'),
        ('Original Omega DE', 'Rev A and Rev B are original-DE revisions. Both use original-DE software and FRAM; they are not the separate blue DE B.'),
        ('Junior', 'Documented SRAM/pSRAM component substitutions affect retention; identify actual chip.'),
        ('Parallel', 'No complete public hardware revision register established.'),
        ('Air', 'Independent product with its own update file, SRAM retention, and direct/NOR behavior.'),
        ('Omega DE B', 'Separate blue EZODE-B product, different kernel filename. Do not choose firmware from a seller label alone.'),
    ]
    text += table(['Family', 'Revision distinction'], revisions)
    text += 'The model pages contain revision-specific sources, memory values, and compatibility limits. [Hardware comparison charts](../Docs/Comparisons.md) keep each topic narrow enough to read on a phone.\n\n'
    text += head('0204', 'Historical names and old URLs')
    text += 'The [Advance URL](GBA/2001_EZ-Flash_Advance.md) now explains EZ-Flash I/II versus the separate EZF-Advance name. It is not counted as another product. The [old combined V/Vi page](GBA_NDS/2007_2010_EZ-Flash_V_Vi.md) remains a landing page. IV, III, and Parallel retain existing filename years for inbound links; the sourced release field takes precedence.\n\n'
    text += 'Related guides: [setup](../Docs/Setup.md), [battery reference](Batteries.md), [software](../Docs/Firmware.md), [model coverage](../Resources/Research/Coverage.md). Sources: each model\'s own linked evidence section.\n'
    write(path,text)


CHARTS = [
 ('Product release timeline','release'),('Model identification','identity'),('Console compatibility','consoles'),
 ('Native game systems','native'),('Emulated game systems','emulated'),('PSRAM specifications and loading limits','psram'),
 ('NOR specifications and loading limits','nor'),('SRAM, FRAM, and other active save memory','save_memory'),
 ('Battery comparison','battery'),('Real-time clock','rtc'),('Power consumption and measurement limits','power'),
 ('Storage hardware and microSD compatibility','storage'),('File system compatibility','filesystem'),('Storage capacity limits','capacity'),
 ('Kernel or legacy client versions','kernel'),('Firmware versions and compatibility','firmware'),('Exact update filenames','update_file'),
 ('Save behavior and shutdown','save_behavior'),('Save locations','save_location'),('Save file formats','save_format'),
 ('Cheat support','cheats'),('Theme support','themes'),('Thumbnail support','thumbnails'),('Save state support','states'),
 ('Soft reset support','reset'),('Sleep support','sleep'),('Rumble support','rumble'),('Link and multiplayer','link'),
 ('Nintendo DS expansion','expansion'),('Homebrew compatibility','homebrew'),('Known limitations','limitations'),
 ('Known issues and evidence limits','issues'),('Repair information','repair'),('Recommended software','tools'),
]

# Link a comparison to the relevant model discussion, where its sources and
# qualifications are explained, rather than a generic bibliography landing.
CHART_TARGETS = {
    'release': 'Release Date', 'identity': 'Cartridge Identification',
    'consoles': 'Supported Consoles', 'native': 'Supported Game Systems',
    'emulated': 'Emulation Support', 'psram': 'Memory Specifications',
    'nor': 'Memory Specifications', 'save_memory': 'Memory Specifications',
    'battery': 'Battery Information', 'rtc': 'Real-Time Clock',
    'power': 'Power Consumption', 'storage': 'Storage Compatibility',
    'filesystem': 'Storage Compatibility', 'capacity': 'Storage Compatibility',
    'kernel': 'Kernel History', 'firmware': 'Firmware History',
    'update_file': 'Firmware Installation', 'save_behavior': 'Save Management',
    'save_location': 'Directory Structure', 'save_format': 'Save File Formats',
    'cheats': 'Cheat Support', 'themes': 'Theme Support',
    'thumbnails': 'Thumbnail Support', 'states': 'Save State Support',
    'reset': 'Soft Reset Support', 'sleep': 'Sleep Mode Support',
    'rumble': 'Rumble Support', 'link': 'Link and Multiplayer Compatibility',
    'expansion': 'Additional Features', 'homebrew': 'Homebrew Compatibility',
    'limitations': 'Limitations', 'issues': 'Known Issues',
    'repair': 'Hardware Repairs', 'tools': 'Required Software',
}


def build_comparisons(models):
    path='Docs/Comparisons.md'
    if set(CHART_TARGETS) != {key for _, key in CHARTS}:
        raise ValueError('Every comparison needs an explicit model-category target')
    offsets = {key: CATEGORIES.index(title) + 1 for key, title in CHART_TARGETS.items()}
    for model in models:
        body = (ROOT / model['path']).read_text(encoding='utf-8')
        headings = {int(ident): title for ident, title in re.findall(r'^## \[(\d+)\] (.+)$', body, re.M)}
        for key, offset in offsets.items():
            if headings.get(model['id'] + offset) != CHART_TARGETS[key]:
                raise ValueError(f'Wrong comparison target for {model["name"]}: {key}')
    text=head('0300','Model comparisons',1)
    text+='[Select models or revision entries for an interactive comparison](../Hardware/Compare.md). The complete static charts and their detailed qualifications remain below.\n\n'
    text+='[Return to Index](../README.md) | [Previous Section](../Models/README.md) | [Next Section](Setup.md)\n\nApplicable models: all separately documented products. Updated 2026-12-30. Individual sources retain their review dates. Tables describe the stock or explicitly named historical loader unless a cell names community software. Unknown and Unverified do not mean unsupported. Hardware testing was not performed for this guide. Values are synchronized from the model records; follow each Evidence link for claim-specific sources and qualifications.\n\n'
    text+='PSRAM/NOR quantities preserve the cited bit units. Eight bits equal one byte; a 256 Mbit chip is 32 MiB, not 256 MB. Whole-console current is not cartridge-only current. Exact launch day and final historical release are not inferred. [Glossary](Glossary.md).\n\n'
    text+='\n'.join(f'- [{301+i:04d} {title}](#{301+i:04d})' for i,(title,_) in enumerate(CHARTS))+'\n- [0335 Hardware revisions](#0335)\n- [0336 Firmware downloads](#0336)\n- [0337 Symptom comparison](#0337)\n\n'
    for i,(title,key) in enumerate(CHARTS):
        text+=head(f'{301+i:04d}',title)
        ordered = timeline_models(models) if key == 'release' else models
        if key == 'release':
            text+='Grouped by evidenced year; order within a year is not proof of first-sale order. Announcement, publication and retail evidence remain distinct.\n\n'
        if key == 'power':
            text+='These rows are not a power-efficiency ranking. Whole-system current, a cartridge-versus-retail difference, coin-cell retention current and battery runtime are different measurements. Supply voltage, console/display, game, software, mode and method must match before results can be compared. A midpoint of minimum/maximum readings is not an established sampled average, and a media timecode is not a battery runtime. Follow each Evidence link directly to the model’s measurement scope.\n\n'
        text+=table(['Model / evidence',title],[(f'{model_link(m,path)} ({source_link(m,path,offsets[key])})',m[key]) for m in ordered])
    text+=head('0335','Hardware revisions')
    text+='See the [revision identification chart](../Models/README.md#0203), then the hardware-revision category of the model you own. Revision labels from one family cannot select software for another.\n\n'
    text+=head('0336','Official download and firmware compatibility chart')
    text+='The [firmware directory](Firmware.md#0502) lists every model/revision branch with version, release date, filename, manufacturer target, changelog, installation, recovery, downgrade uncertainty, archived versions, and last review date. A named link is not a validated archive payload.\n\n'
    text+=head('0337','Troubleshooting comparison')
    text+=table(['Symptom group','Models / diagnostic distinction','Guide'],[
        ('Not detected / logo absent','All; boot hardware/contact investigation before filesystem changes','[1202](../Troubleshooting/README.md#1202)'),
        ('Missing or old save','Deferred SRAM/FRAM workflows versus Omega writes during play','[1209](../Troubleshooting/README.md#1209)'),
        ('Update failure','Exact product, PCB, package, and updater prerequisite','[1205](../Troubleshooting/README.md#1205)'),
        ('RTC / battery','Retention power versus game timestamps; battery function differs','[1211](../Troubleshooting/README.md#1211)'),
        ('NOR write','Only models with NOR; capacity and layout migration','[1215](../Troubleshooting/README.md#1215)'),
        ('Junior FW6 loading','November 27 replacement FW6; clusters of 32 KiB or larger','[1221](../Troubleshooting/README.md#1221)'),
        ('Parallel hazardous programs','Version-specific cartridge flash risks','[1222](../Troubleshooting/README.md#1222)'),
    ])
    text+='Related: [community projects](../Resources/Community/README.md), [coverage checklist](../Resources/Research/Coverage.md). The community directory can describe features beyond stock tables, but only for its exact build and hardware.\n'
    write(path,text)


def build_firmware(fw, models):
    path='Docs/Firmware.md'
    by_name={model['name']: model for model in models}
    aliases={'EZ-FLASH 3in1': 'EZ-FLASH 3in1 Expansion Pack'}
    text=head('0500','Firmware and kernel directory',1)
    text+='[Return to Index](../README.md) | [Previous Section](Setup.md) | [Next Section](Directory_Structure.md)\n\nApplicable models: all, including older linker/client devices for which an SD kernel is Not Applicable. Research window: 2026-12-29 to 2026-12-30.\n\n'
    text+='**Find your files:** choose your cartridge in the [version overview](#0502), then open its model entry for exact files, prerequisites and installation steps. For older downloads, use the [recorded package index](Firmware_Packages.md#0530). Unofficial alternatives have separate [community project profiles](../Resources/Community/README.md).\n\n'
    text+=head('0501','Firmware, kernel, and package evidence')
    text+='A kernel is the menu/loader; firmware is lower-level cartridge programming. A single update file can include both. EZClient/EZ3 Manager are PC applications, not modern SD kernels. [Glossary](Glossary.md).\n\nAutomated manufacturer requests and ordinary browser access have different results. All seven English download tabs and the linked Chinese public firmware folders were read on December 30; the [listing audit](../Resources/Research/Claims/official_download_listings.json) records their scope. The deeper audit separately retrieved actual current and archived packages and full manuals, inspected selected files without running them, and compared some binaries with official source-repository files. Access limits remain attached to each source. Each product record distinguishes a listing, an accessed archive, static inspection and source/binary equivalence; none establishes physical update success. A listed filename, member timestamp or package date is not sufficient byte-level validation. We do not distribute mirrored firmware. See the [research logs](../RESEARCH_STATUS.md) and [external-link report](../Resources/Research/External_Links.json).\n\nOfficial development moved to [ezflash-team](https://github.com/ezflash-team), as documented in the [manufacturer representative\'s announcement](https://gbatemp.net/threads/ez-flash-new-github-repos-and-air-kernel-release.678033/). Air, BLUE and Junior now have separately identified public official repositories; old-account searches alone were incomplete. Source publication, kernel version and low-level firmware version remain separate facts.\n\n**Use only software for the identified cartridge and revision.** Preserve pending saves, then export fixed-cartridge data or copy the removable card as appropriate; verify power and updater prerequisites. Do not rename another model\'s binary. A downgrade is Unverified unless its release documentation explicitly supports that source/target/hardware combination. The Redux record is historical identification only; its operational launcher setup is outside this guide\'s validated procedures.\n\n'
    text+=head('0502','Version and compatibility overview')
    text+='Use the [recorded package index](Firmware_Packages.md#0530) for exact archive filenames, original/captured links, sizes, SHA-256 values and inspection limits. Use the [community directory](../Resources/Community/README.md) for unofficial alternatives and their separate hardware qualifications.\n\n'
    text+=table(['Model / detail','Kernel or client','Firmware'],[(f'[{x["model"]}](#{510+i:04d})',x['kernel'],x['firmware']) for i,x in enumerate(fw)])
    text+=head('0503','Installation and recovery rules')
    text+='1. Identify the product, PCB revision, and installed versions.\n2. Preserve pending saves before changing software. For I/II, export through the matching writer/client; for III, export the EZ-Disk and relevant save/state data. For removable-card products, finish the model-specific pending save backup and then copy the whole card.\n3. Read the exact release\'s supported hardware, prerequisites, known issues, and migration steps.\n4. Extract only the matching package and follow the model page\'s installation procedure.\n5. Keep stable power throughout an active update. Do not assume an unchanged progress display means it is safe to interrupt.\n6. Reboot as instructed, confirm versions, and test a disposable game/save.\n7. If unsuccessful, preserve the old files and diagnose before attempting recovery.\n\nOriginal Omega has a [manufacturer recovery PDF](https://www.ezflash.cn/zip/recovery-en.pdf). Its button sequences are not a universal recovery mode. Air NOR-manager migration requires its documented erase after backup. Junior FW6 requires the cluster-size/update warning below. Vi updaters require exact hardware IDs.\n\n'
    for i,x in enumerate(fw):
        text+=head(f'{510+i:04d}',x['model'])
        model=by_name[aliases.get(x['model'],x['model'])]
        destination=rel(model['path'],path)
        ident=model['id']
        if ident==22300:
            text+=f'[Historical identification]({destination}#{ident+5}) | [Recorded software scope]({destination}#{ident+16})\n\n'
        elif ident==21200:
            text+=f'[Expansion reference]({destination}) | [Host manager setup]({destination}#{ident+20}) | [Installation scope]({destination}#{ident+21})\n\n'
        else:
            text+=f'[Model reference]({destination}) | [Installation steps]({destination}#{ident+21}) | [Firmware history]({destination}#{ident+16}) | [Kernel history]({destination}#{ident+17})\n\n'
        fields=[('Kernel / client',x['kernel']),('Firmware',x['firmware']),('Release date evidence',x['date']),('Exact files',x['filename']),('Supported hardware',x['hardware']),('Download target',x['download']),('Changelog / provenance',x['changelog']),('Installation',x['installation']),('Known issues',x['known_issues']),('Recovery',x['recovery']),('Downgrade compatibility',x.get('downgrade','Unverified; no universal downgrade is recommended. Check the exact updater documentation.')),('Archived versions',x['archived_versions']),('Last reviewed',x['verified']),('Evidence / payload status',x['status'])]
        linked_fields=[]
        for label,value in fields:
            if isinstance(value,str) and value.startswith('http'):
                source_label='Retailer reference' if urlsplit(value).hostname in {'ezflashomega.com','www.ezflashomega.com'} else 'Original source'
                value=f'[{source_label}]({value})'
            elif label=='Changelog / provenance' and isinstance(value,str) and value.startswith('Models/') and value.endswith('.md') and (ROOT / value).is_file():
                value=f'[Release history]({rel(value,path)})'
            elif label=='Archived versions' and isinstance(value,str):
                history='Models/GBA/Kernel_Updates/2001_EZ-Flash_Advance.md'
                value=value.replace(history,f'[I/II release history]({rel(history,path)})')
            linked_fields.append((label,value))
        fields=linked_fields
        text+=table(['Field','Reference'],fields)
    text+='Each model entry above links its own installation and software history, or its explicit historical/host-manager scope. Original [I/II release notes](../Models/GBA/Kernel_Updates/2001_EZ-Flash_Advance.md) also remain at their existing path. Related: [community software directory](../Resources/Community/README.md), [setup](Setup.md), [save backups](Save.md).\n'
    write(path,text)


def build_coverage(models):
    path='Resources/Research/Coverage.md'
    text=head('1605','Model research and evidence coverage',1)
    text+='[Return to Index](../../README.md) | [Previous Section](Repository_Review.md) | [Next Section](Validation.md)\n\n**Research in progress.** This is the initial writing-coverage map, not a completed evidence audit. Every model has entries for the same 47 categories; an entry can remain insufficiently researched or unsupported. Follow the [research status](../../RESEARCH_STATUS.md) and claim ledgers for source-verification progress. Exact historical dates, PCB inventories, component substitutions, final historical software, authentic recovery/downgrade paths, power comparisons, and manufacturer payload access remain open where noted. No hardware testing was performed.\n\n'
    text+=table(['Model','Written category coverage','Remaining research gaps'],[(model_link(m,path),'47 entries; deeper claim audit ongoing',m['gaps']) for m in models])
    text+='The category map below is a conservative text audit, not an evidence score. “Open evidence flag” means the entry explicitly mentions Unknown or Unverified. Other entries still require review of the cited source and exact hardware/version. Unsupported/Not Applicable is an evaluated result, not a missing section.\n\n'
    coverage_ids = json.loads((DATA / 'coverage_ids.json').read_text(encoding='utf-8'))
    if set(coverage_ids) != {str(m['id']) for m in models} or len(set(coverage_ids.values())) != len(coverage_ids):
        raise ValueError('Each model needs a unique stable ID in coverage_ids.json')
    for m in models:
        text+=head(coverage_ids[str(m['id'])],m['name'])
        src=(ROOT/m['path']).read_text(encoding='utf-8')
        matches=list(re.finditer(r'^## \[(\d+)\] (.+)$',src,re.M))
        rows=[]
        for j,match in enumerate(matches):
            section=src[match.end():matches[j+1].start() if j+1<len(matches) else len(src)]
            flag='Explicit Unknown/Unverified; research remains open' if re.search(r'\b(?:Unknown|Unverified)\b',section) else 'Draft entry; consult claim audit before treating as verified'
            rows.append((f'[{match.group(2).strip()}]({rel(m["path"],path)}#{match.group(1)})',flag))
        text+=table(['Required category','Review state'],rows)
    text+='Related: [evidence classifications](../README.md#1501), [repository audit](Repository_Review.md), [generated validation](Validation.md).\n'
    write(path,text)


def build_section_index():
    path='Resources/Section_Index.md'
    text=head('1505','Complete searchable section index',1)
    text+='[Return to Index](../README.md) | [Previous Section](README.md) | [Next Section](Community/README.md)\n\nGenerated from canonical active Markdown headings. Search a bracketed number with Ctrl+F, then follow its link. Stable IDs are preserved when a title changes; do not recycle retired numbers.\n\n'
    rows=[]
    paths=[ROOT/'README.md',ROOT/'FAQ.md',ROOT/'CHANGELOG.md',ROOT/'CONTRIBUTING.md',ROOT/'RESEARCH_STATUS.md']
    for folder in ('Models','Hardware','Docs','Tutorials','Troubleshooting','Resources'):
        paths.extend((ROOT/folder).rglob('*.md'))
    for p in sorted(set(paths)):
        if not p.exists() or p==ROOT/path or 'Archive' in p.parts:
            continue
        s=p.read_text(encoding='utf-8')
        for match in re.finditer(r'^#{1,6} \[(\d+)\] (.+)$',s,re.M):
            ident,title=match.groups(); target=rel(p.relative_to(ROOT),path)
            rows.append((int(ident),f'[{ident}]({target}#{ident})',title,p.relative_to(ROOT).as_posix()))
    text+=table(['ID','Section','Canonical page'],[(a,b,c) for _,a,b,c in sorted(rows)])
    write(path,text)


def main():
    global CHECK
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Fail if generated reference files are stale')
    CHECK = parser.parse_args().check
    models=records()
    def year(m):
        hit=re.search(r'(?:19|20)\d{2}',m['release'])
        return int(hit.group()) if hit else 9999
    models.sort(key=lambda m:(year(m),m['id']))
    build_directory(models)
    build_comparisons(models)
    build_firmware(records('_firmware'),models)
    write('Docs/Firmware_Packages.md', render_package_index())
    build_coverage(models)
    build_section_index()
    if STALE:
        raise SystemExit('Stale generated references: ' + ', '.join(STALE))
    print(f'{"Checked" if CHECK else "Regenerated"} directory, 34 focused model tables plus linked revision/download/symptom charts, firmware, coverage, and section index for {len(models)} products.')


if __name__=='__main__':
    main()
