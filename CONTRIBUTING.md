<a id="1606"></a>
# [1606] Contributions and maintenance

[Return to Index](README.md) | [Previous Section](CHANGELOG.md) | [Next Section](Resources/Research/Coverage.md)

Applicable models: all. Related: [evidence rules](Resources/README.md#1501), [research gaps](Resources/Research/Coverage.md). Reviewed 2026-12-30.

<a id="1607"></a>
## [1607] Propose a correction with evidence

Use the repository issue templates or a proposed change. Include the exact model/PCB, console, kernel/firmware, game revision, steps, observed result, and a direct source. Separate your own hardware observations from documentation you read. Do not upload copyrighted game ROMs, private information, or the only copy of a save.

Prefer original manufacturer/developer material. For historical products, state the archive date and original publisher. For a defect, include reproducibility, affected versions and known-good controls; do not turn one report into a universal hardware conclusion.

A community project submission belongs in [Community](Resources/Community/README.md). Include author, original release/source, exact supported hardware, base version, install/revert instructions, license, maintenance observation date, and known testing limits.

<a id="1608"></a>
## [1608] Keep paths, identifiers, and evidence consistent

Each actual model uses the same 47 categories. Evaluate unsupported and Not Applicable explicitly; use Unknown/Unverified when evidence is insufficient. Do not mark a model complete from heading count alone.

Keep existing numerical IDs, even when a heading changes. Model IDs use their reserved five-digit blocks; generic chapters use four digits. Never reuse an ID on another page. Preserve inbound paths or leave a landing page. New source claims belong beside the relevant fact and in the model's own Sources section.

Model pages are canonical detailed prose. `Resources/Data/legacy.json`, `modern.json`, `ds_gb.json` and `additional.json` contain reviewed summaries used by comparison tables. Firmware records live in the matching `*_firmware.json` files. When a fact changes, update its detailed page, summary record, firmware history if applicable, and research date together. Claim records under `Resources/Research/Claims/` retain exact source locators, evidence class, access status and limits.

<a id="1609"></a>
## [1609] Regenerate and validate

Run from the repository root:

```text
python scripts/build_image_catalog.py
python scripts/add_banners.py
python scripts/build_reference.py
python scripts/build_plain_text.py
python scripts/validate_guide.py
python scripts/validate_evidence.py
python scripts/build_image_catalog.py --check
python scripts/build_reference.py --check
python scripts/build_firmware_packages.py --check
python scripts/add_banners.py --check
python scripts/build_plain_text.py --check
python scripts/check_external_links.py --incremental
python -m pip install -r requirements-docs.txt
python scripts/build_site.py
```

The first scripts regenerate the image catalog, banners, directory, charts, firmware directory, package evidence index, coverage map, section index and plain-text edition from canonical content. The reference generator also rebuilds the package index from its ledgers. Run it again after adding numbered pages. Image validation compares retained original bytes to the manifest's hashes. Structural validation checks links/anchors/categories/tables; claim validation checks required fields, unique IDs, standard labels and explicit source access. Neither proves the truth of a technical claim. The [claim audit report](Resources/Research/evidence_validation.json) keeps index-only records visible.

Incremental external checks retain dated results for unchanged URLs and request new destinations, including claim/package/image metadata. Omit `--incremental` when a fresh request of every destination is warranted. The report distinguishes access blocks and timeouts from missing pages; a request result is separate from full source or payload inspection.

For a local browser preview, use `python scripts/build_site.py --serve`, then open `http://127.0.0.1:8000`. Generated site files live under ignored `.site-build/`; canonical Markdown stays at its existing paths. No deployment workflow is changed.

Keep the two presentations distinct. GitHub and the text edition retain the original outlined ASCII titles. The website stages a reader-facing homepage, omits decorative ASCII, and uses ordinary text headings and collapsible model contents. It retains the numbered destinations and detailed prose. The homepage bar and header search use the complete generated page/section index, including source notes, images and community projects; new guide pages are included when the site is rebuilt. Queries run locally in the browser. Rebuild and reload the preview after changes.

Ordinary simple reference tables keep their actual column labels when stacked on phones/tablets. Complex matrices and specialised comparison/reference layouts retain their own rules. Package-observation headings provide individual search destinations; their observation identifiers distinguish acquisitions and are not file checksums. Keep their recorded source identity stable when correcting unrelated review notes or dates.

Check both a desktop and narrow viewport, keyboard focus, table scrolling, ordinary text headings, and the plain-text edition. Preserve credits and the existing [custom license](LICENSE); the guide's source availability is not an MIT software grant.
