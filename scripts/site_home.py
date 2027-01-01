"""Render the compact photograph-led homepage; preserve the canonical README tail."""
from __future__ import annotations
import html
import json
from pathlib import Path, PurePosixPath
from urllib.parse import quote
from hardware_catalog import catalog_fragment


def _web_url(markdown_path: str) -> str:
    path=PurePosixPath(markdown_path.replace('\\','/'))
    if path.is_absolute() or '..' in path.parts or path.suffix.lower()!='.md':
        raise ValueError(f'Expected a relative Markdown path: {markdown_path!r}')
    if path.name.lower() in {'readme.md','index.md'}:
        target=path.parent.as_posix()
        return './' if target=='.' else quote(target,safe='/')+'/'
    return quote(path.with_suffix('').as_posix(),safe='/')+'/'


TOPICS=[
 ('Hardware/Identify.md','Hardware identification'),('Hardware/Compare.md','Model comparison'),
 ('Docs/Setup.md','Setup guides'),('Docs/Firmware.md','Firmware and kernels'),
 ('Docs/Save.md','Saves and backups'),('Troubleshooting/README.md','Troubleshooting'),
 ('Hardware/Galleries/README.md','PCB and shell galleries'),('Models/Batteries.md','Batteries and maintenance'),
 ('Docs/Directory_Structure.md','Storage compatibility'),('Docs/Theme_Files.md','Themes and customization'),
 ('Docs/Homebrew.md','Homebrew'),('Resources/Community/README.md','Community projects'),
 ('Hardware/Research_Gaps.md','Hardware preservation'),('FAQ.md','Frequently asked questions'),
 ('Resources/README.md','Sources and credits'),
]


def render_homepage(markdown: str, root: Path) -> str:
    marker='<a id="0000"></a>'
    if marker not in markdown:
        raise ValueError('The canonical README is missing its explicit 0000 anchor')
    tail=markdown[markdown.index(marker):]
    db=json.loads((Path(root)/'Resources/Data/hardware.json').read_text(encoding='utf-8'))
    catalog=catalog_fragment(db,home=True)
    icon='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>'
    topics=''.join('<a href="'+html.escape(_web_url(path),quote=True)+'">'+icon+'<span>'+html.escape(label)+'</span></a>' for path,label in TOPICS)
    options=''.join('<option value="'+m['catalog_id']+'">'+html.escape(m['name'])+'</option>' for m in sorted(db['models'],key=lambda m:m['name']))
    second_options=options.replace('value="model-20800"','value="model-20800" selected')
    first_options=options.replace('value="model-20700"','value="model-20700" selected')
    return f"""<section class="hardware-home-intro" aria-labelledby="guide-home-title">
<h1 id="guide-home-title">Chimera EZ-Flash Guide</h1>
<p>Hardware identification, setup, firmware, saves and troubleshooting.</p>
<form id="guide-search-form" class="guide-search" role="search" action="./" method="get">
<label class="visually-hidden" for="guide-search-input">Search the whole guide</label>
<div class="search-field"><input id="guide-search-input" type="search" name="q" placeholder="Model, file or topic" aria-describedby="guide-search-help" autocomplete="off"><button type="submit">Search</button></div>
<p id="guide-search-help" class="visually-hidden">Search guides, hardware markings, firmware, symptoms and source references.</p>
</form>
</section>

<section id="guide-search-panel" class="guide-search-panel" aria-labelledby="guide-search-heading" hidden>
<div class="search-panel-heading"><h2 id="guide-search-heading" tabindex="-1">Search results</h2><button id="guide-search-clear" type="button">Clear search</button></div>
<p id="guide-search-status" class="search-status" role="status" aria-live="polite"></p>
<div id="guide-search-results"></div><button id="guide-search-more" class="search-more" type="button" hidden>Show more results</button>
</section>

{catalog}

<section aria-labelledby="guide-topics-title"><h2 id="guide-topics-title">Browse by topic</h2><div class="compact-topic-grid">{topics}</div></section>

<section aria-labelledby="guide-comparison-title"><h2 id="guide-comparison-title">Compare hardware</h2>
<form class="comparison-quick" action="Hardware/Compare/" method="get"><label>First model<select name="models">{first_options}</select></label><label>Second model<select name="models">{second_options}</select></label><button type="submit">Compare</button></form>
<p><a href="Hardware/Timeline/">Explore the product timeline</a> · <a href="Hardware/Accessories/">Writers, shells and original accessories</a></p>
</section>

<aside class="hardware-home-research" aria-labelledby="guide-research-title"><h2 id="guide-research-title">Research and recent updates</h2>
<p>Research updated {html.escape(db['reviewed_on'])}. {len(db['models'])} parent products, with documented revision, capacity and edition distinctions kept separate. Research remains active.</p>
<p><a href="RESEARCH_STATUS/">Current findings and open questions</a> · <a href="Hardware/Research_Gaps/">Gaps by model</a> · <a href="CHANGELOG/">Recent changes</a> · <a href="Hardware/Testing/">Testing report</a></p></aside>

<p class="hardware-home-links"><a href="Resources/Community/">Community projects</a> · <a href="Hardware/Image_Credits/">Photograph credits</a> · <a href="Resources/Chimera_EZ_Flash_Guide.txt">Classic plain-text edition</a> · <a href="https://github.com/ChimeraGaming/EZ-Flash_Guide">GitHub source</a></p>

"""+tail
