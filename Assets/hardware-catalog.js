/* Progressive enhancement for the source-backed hardware reference. */
(function () {
    "use strict";
    const MAX_COMPARE = 4;
    const TRAITS = ["slot", "form", "shell", "colors", "storage", "markings", "switch"];
    // These comparison rows describe listed capabilities, not fitted components
    // or measured specifications. The table caption defines their concise No.
    const FEATURE_FIELDS = new Set(["rtc", "states", "reset", "cheats", "rumble", "link", "expansion"]);
    const USB_WRITER_IDS = new Set(["accessory-ez-writer-original", "accessory-ez-writer2", "accessory-ez-writer3"]);
    // Logical comparison context only: these are not generated technical
    // overrides or claims about the writer's fitted electronics.
    const WRITER_SAVE_CONTEXT = {
        save_memory: "Not applicable as game-save storage; fitted writer components remain Unknown.",
        save_behavior: "Not applicable to in-game saving; the matching cartridge and PC client govern save handling.",
        save_backup_requirements: "Use the matching cartridge and PC-client backup procedure.",
        save_location: "PC-client output; the exact default file path is Unknown.",
        save_format: "Cartridge/client-specific; a universal writer output format is Unknown."
    };
    const collator = new Intl.Collator(undefined, { numeric: true, sensitivity: "base" });
    const words = value => String(value == null ? "" : value).replace(/\s+/g, " ").trim();
    const list = value => Array.isArray(value) ? value : [];
    const knownTrait = value => typeof value === "string" && words(value) && !/^(unknown|unverified|not documented|not known)$/i.test(words(value));
    const traitValues = (item, key) => list((item.traits || {})[key]).filter(knownTrait);
    const isAccessory = item => String(item.catalog_id || "").startsWith("accessory-") || ["accessory", "expansion"].includes(item.catalog_type);

    function parseSelections(search, valid) {
        const result = [];
        new URLSearchParams(search).getAll("models").forEach(value => value.split(",").forEach(id => {
            id = id.trim();
            if (valid.has(id) && !result.includes(id) && result.length < MAX_COMPARE) result.push(id);
        }));
        return result;
    }
    function safeLocal(value, root, image) {
        if (typeof value !== "string" || !value || value.includes("\\")) return null;
        try {
            const url = new URL(value, root);
            if (!/^https?:$/.test(url.protocol) || url.username || url.password || url.origin !== root.origin || !url.pathname.startsWith(root.pathname)) return null;
            const decoded = decodeURIComponent(url.pathname);
            if (/%(?:2f|5c)/i.test(url.pathname) || decoded.includes("\\") || decoded.split("/").includes("..")) return null;
            if (image && (!url.pathname.startsWith(new URL("Assets/", root).pathname) || !/\.(?:webp|png|jpe?g|gif)$/i.test(url.pathname))) return null;
            return url.href;
        } catch (_) { return null; }
    }
    function safeSource(value, root) {
        if (typeof value !== "string" || !value) return null;
        try { const url = new URL(value, root); return /^https?:$/.test(url.protocol) && !url.username && !url.password ? url.href : null; }
        catch (_) { return null; }
    }
    function matches(item, filters) {
        if (filters.kind && (filters.kind === "accessory") !== isAccessory(item)) return false;
        const availability = item.availability || {};
        if (filters.status === "historical" && !item.historical && availability.status !== "discontinued") return false;
        if (filters.status && filters.status !== "historical" && (availability.status || "unknown") !== filters.status) return false;
        if (filters.platform) {
            const [relation, platform] = filters.platform.split(":");
            if (relation === "native" && !list(item.native_platforms).includes(platform)) return false;
            if (relation === "host" && !list(item.hosts).some(host => host.platform === platform)) return false;
        }
        return TRAITS.every(key => {
            const wanted = (filters.traits || {})[key];
            if (!wanted) return true;
            const values = traitValues(item, key);
            return values.length ? values.includes(wanted) : !!filters.includeUnknown;
        });
    }
    function sortItems(items, mode, platforms) {
        return items.slice().sort((a, b) => {
            let order = 0;
            if (mode === "newest" || mode === "oldest") {
                const x = (a.date || {}).sort || "", y = (b.date || {}).sort || "";
                if (!x || !y) order = x ? -1 : y ? 1 : 0;
                else order = (mode === "oldest" ? 1 : -1) * x.localeCompare(y);
            } else if (mode === "platform") {
                const label = item => list(item.native_platforms).map(p => (platforms || {})[p] || p).join(" / ") || "\uffff";
                order = collator.compare(label(a), label(b));
            }
            return order || collator.compare(a.name || "", b.name || "") || String(a.catalog_id).localeCompare(String(b.catalog_id));
        });
    }
    function flatten(value) {
        if (Array.isArray(value)) return value.map(flatten).join("; ");
        if (value && typeof value === "object") return Object.entries(value).map(([key, val]) => key.replace(/_/g, " ") + ": " + flatten(val)).join("; ");
        return words(value);
    }
    function comparisonText(value, key) {
        const text = flatten(value);
        if (!FEATURE_FIELDS.has(key)) return text;
        if (value === true) return "Yes";
        if (value === false || !text) return "No";
        if (/^(?:unknown|unverified|not (?:known|documented|established)|unlisted|no (?:listed|documented) support)[.!?]?$/i.test(text)) return "No";
        const firstClause = words(text.split(/[.;]/, 1)[0]);
        const uncertain = /^(?:unknown|unverified|not (?:known|documented|established)|unlisted)\b|\b(?:unknown|unverified|not known|not documented|not established)$/i.test(firstClause);
        // A later unknown matrix or untested branch must not erase already
        // qualified support, a tested limitation, or explicit nonapplicability.
        const qualified = /\b(?:supported|unsupported|supports|advertised|tested|works|enabled|available|depends|dependent)\b|\bnot applicable\b|\bn\/a\b/i.test(text);
        return uncertain && !qualified ? "No" : text;
    }
    function comparisonValue(item, key, parents) {
        if (String(item.catalog_id).startsWith("model-")) return { text: comparisonText(item[key], key) || "Unknown" };
        const explicit = (item.technical_overrides || {})[key];
        if (explicit != null && flatten(explicit)) return { text: comparisonText(explicit, key) };
        const identification = item.identification || {};
        // Reuse this entry's own qualified identification text. No parent
        // specification or unseen component is inferred from a missing cell.
        const battery = [identification.battery_type, identification.battery_function, identification.battery].filter(Boolean).join("; ");
        const scoped = { release: item.period, identity: item.identification, firmware: item.firmware_scope,
            save_behavior: item.save_scope, limitations: item.limitations, gaps: item.limitations,
            storage: identification.storage_interface, battery };
        if (scoped[key] != null && flatten(scoped[key])) return { text: comparisonText(scoped[key], key) };
        if (USB_WRITER_IDS.has(item.catalog_id) && Object.hasOwn(WRITER_SAVE_CONTEXT, key)) return { text: WRITER_SAVE_CONTEXT[key] };
        const parent = parents.get(item.model_id);
        if (FEATURE_FIELDS.has(key)) return { text: "No", parent };
        return { text: parent ? "Unknown for this revision; see parent model." : "Unknown for this accessory.", parent };
    }
    function identical(values) { return values.length > 1 && values.every(value => words(value) === words(values[0])); }

    function photoFocus(photo, view) {
        if (!photo || !view || typeof photo.local_path !== "string" || !photo.local_path ||
            typeof photo.image_id !== "string" || !photo.image_id || view.image_id !== photo.image_id ||
            !Array.isArray(view.rect) || view.rect.length !== 4) return null;
        const values = [photo.width, photo.height, ...view.rect];
        if (!values.every(value => typeof value === "number" && Number.isFinite(value))) return null;
        const [fullWidth, fullHeight, x, y, width, height] = values;
        if (fullWidth <= 0 || fullHeight <= 0 || x < 0 || y < 0 || width <= 0 || height <= 0 ||
            x + width > fullWidth || y + height > fullHeight) return null;
        const percentages = [-x / width * 100, -y / height * 100, fullWidth / width * 100, fullHeight / height * 100];
        if (!percentages.every(Number.isFinite) || !["alt", "label"].every(key => typeof view[key] === "string" && view[key].trim())) return null;
        return { left: percentages[0], top: percentages[1], width: percentages[2], height: percentages[3], alt: view.alt.trim(), label: view.label.trim() };
    }

    const api = { parseSelections, safeLocal, safeSource, matches, sortItems, comparisonValue, identical, traitValues, photoFocus };
    if (typeof module === "object" && module.exports) { module.exports = api; return; }
    if (typeof document === "undefined" || !document.currentScript || !document.currentScript.src) return;
    const root = new URL("../", document.currentScript.src);
    let dataPromise = null;
    function loadData() {
        if (!dataPromise) {
            dataPromise = (async function () {
                const controller = typeof AbortController === "function" ? new AbortController() : null;
                const timer = controller ? setTimeout(() => controller.abort(), 20000) : null;
                try {
                    const response = await fetch(new URL("Resources/Data/hardware-ui.json", root), { credentials: "same-origin", signal: controller ? controller.signal : undefined });
                    if (!response.ok) throw new Error("Catalog data is unavailable.");
                    const data = await response.json();
                    if (!data || !["models", "variants", "accessories", "images", "comparison_fields"].every(key => Array.isArray(data[key]))) throw new Error("Catalog data has an unsupported structure.");
                    const records = data.models.concat(data.variants, data.accessories);
                    if (records.some(item => !item || typeof item.catalog_id !== "string") || new Set(records.map(item => item.catalog_id)).size !== records.length) throw new Error("Catalog identifiers are invalid.");
                    return data;
                } finally { if (timer) clearTimeout(timer); }
            }()).catch(error => { dataPromise = null; throw error; });
        }
        return dataPromise;
    }
    function element(tag, className, text) {
        const node = document.createElement(tag);
        if (className) node.className = className;
        if (text != null) node.textContent = text;
        return node;
    }
    function button(text, action) {
        const node = element("button", "", text); node.type = "button";
        node.addEventListener("click", action); return node;
    }
    function link(text, value, external) {
        const href = external ? safeSource(value, root) : safeLocal(value, root);
        if (!href) return element("span", "", text);
        const node = element("a", "", text); node.href = href;
        if (external) { node.target = "_blank"; node.rel = "noopener noreferrer"; }
        return node;
    }
    function option(select, text, value) {
        const node = element("option", "", text); node.value = value; select.appendChild(node); return node;
    }
    function fill(select, values, initial) {
        select.replaceChildren(); option(select, initial, "");
        values.forEach(value => option(select, value, value)); select.disabled = false;
    }
    function visibleEnabled(node) {
        if (!node || !node.isConnected || node.disabled) return false;
        for (let parent = node; parent; parent = parent.parentElement || parent.parentNode) {
            if (parent.hidden || (parent.tagName === "FIELDSET" && parent.disabled)) return false;
            if (parent.tagName === "DETAILS" && !parent.open) {
                const summary = Array.from(parent.children).find(child => child.tagName === "SUMMARY");
                if (!summary || !summary.contains(node)) return false;
            }
            if (parent.getAttribute && parent.getAttribute("inert") !== null) return false;
        }
        if (typeof node.getClientRects === "function" && !node.getClientRects().length) return false;
        if (typeof getComputedStyle === "function") {
            const style = getComputedStyle(node);
            if (style.display === "none" || style.visibility === "hidden" || style.visibility === "collapse") return false;
        }
        return true;
    }
    function focusVisible(candidates) {
        for (const target of candidates) {
            if (!visibleEnabled(target)) continue;
            target.focus({ preventScroll: true });
            if (document.activeElement === target) return target;
        }
        return null;
    }
    function focusReleased(trigger) {
        return document.activeElement === trigger || document.activeElement === document.body;
    }
    function photoImage(photo, original, cardView) {
        const focus = !original && photoFocus(photo, cardView);
        const thumb = !original && !focus && list(photo.thumbnails).find(t => safeLocal(t.path, root, true));
        const src = safeLocal(thumb ? thumb.path : photo.local_path, root, true);
        if (!src) return null;
        const image = element("img"); image.src = src;
        image.alt = focus ? focus.alt : photo.caption || photo.view || "Authentic hardware photograph";
        if (Number(photo.width) > 0) image.width = Number(photo.width);
        if (Number(photo.height) > 0) image.height = Number(photo.height);
        image.decoding = "async"; if (!original) image.loading = "lazy";
        if (focus) {
            image.className = "reference-photo-focused-image";
            for (const key of ["left", "top", "width", "height"]) image.style[key] = focus[key] + "%";
            const viewport = element("span", "reference-photo-focus"); viewport.title = focus.label;
            viewport.appendChild(image); return viewport;
        }
        return image;
    }
    function initTimeline() {
        const controls = document.querySelector(".timeline-controls"), timeline = document.querySelector(".hardware-timeline");
        if (!controls || !timeline) return;
        const rows = Array.from(timeline.querySelectorAll(".timeline-event"));
        const year = controls.querySelector("[data-timeline-year-filter]"), kind = controls.querySelector("[data-timeline-kind-filter]");
        fill(year, [...new Set(rows.map(row => row.dataset.timelineYear))].sort().reverse(), "All years");
        fill(kind, [...new Set(rows.map(row => row.dataset.timelineKind))].sort(collator.compare), "All event kinds");
        function update() {
            let count = 0;
            rows.forEach(row => { row.hidden = !!((year.value && row.dataset.timelineYear !== year.value) || (kind.value && row.dataset.timelineKind !== kind.value)); if (!row.hidden) count++; });
            controls.querySelector("[data-timeline-status]").textContent = count + " of " + rows.length + " events shown. Date evidence and original headings remain with each record.";
        }
        year.addEventListener("change", update); kind.addEventListener("change", update);
        const reset = controls.querySelector("[data-timeline-reset]"); reset.disabled = false;
        reset.addEventListener("click", () => { year.value = ""; kind.value = ""; update(); }); update();
    }
    function initGalleryFilters() {
        document.querySelectorAll(".gallery-toolbar").forEach(toolbar => {
            const grid = toolbar.nextElementSibling;
            if (!grid || !grid.classList.contains("hardware-gallery-grid")) return;
            const rows = Array.from(grid.querySelectorAll(".gallery-item"));
            const source = toolbar.querySelector("[data-gallery-source]"), view = toolbar.querySelector("[data-gallery-view]");
            source.disabled = false; view.disabled = false;
            const update = () => {
                rows.forEach(row => { row.hidden = !!((source.value && row.dataset.photoSource !== source.value) || (view.value && row.dataset.photoView !== view.value)); });
                toolbar.querySelector("[data-gallery-status]").textContent = rows.filter(row => !row.hidden).length + " of " + rows.length + " references shown. Original-source links retain their reuse limits.";
            };
            source.addEventListener("change", update); view.addEventListener("change", update); update();
        });
    }
    function enhance(data) {
        const records = data.models.concat(data.variants, data.accessories), byId = new Map(records.map(item => [item.catalog_id, item]));
        const parents = new Map(data.models.map(item => [item.id, item]));
        const images = new Map(data.images.map(photo => [photo.image_id, photo]));
        let selected = parseSelections(location.search, byId);
        if (!selected.length) document.querySelectorAll("[data-compare-id]:checked").forEach(input => { if (byId.has(input.dataset.compareId) && !selected.includes(input.dataset.compareId) && selected.length < MAX_COMPARE) selected.push(input.dataset.compareId); });
        const selectionListeners = [];
        function syncSelection() {
            document.querySelectorAll("input[data-compare-id]").forEach(input => { input.checked = selected.includes(input.dataset.compareId); input.disabled = !byId.has(input.dataset.compareId) || (selected.length >= MAX_COMPARE && !input.checked); });
            document.querySelectorAll(".catalog-compare-tray").forEach(tray => {
                tray.hidden = !selected.length;
                tray.querySelector("[data-selection-count]").textContent = selected.length + " of 4 selected";
                const target = new URL("Hardware/Compare/", root); target.searchParams.set("models", selected.join(","));
                tray.querySelector("[data-compare-link]").href = target.href;
            });
            selectionListeners.forEach(update => update());
        }
        function add(id) { if (byId.has(id) && !selected.includes(id) && selected.length < MAX_COMPARE) selected.push(id); syncSelection(); }
        document.addEventListener("change", event => {
            const input = event.target;
            if (!input.matches || !input.matches("input[data-compare-id]")) return;
            const id = input.dataset.compareId;
            if (input.checked) add(id); else { selected = selected.filter(value => value !== id); syncSelection(); }
        });
        document.querySelectorAll("[data-clear-selection]").forEach(control => control.addEventListener("click", () => {
            const owned = document.activeElement === control; selected = []; syncSelection();
            if (owned && focusReleased(control)) {
                const app = control.closest(".hardware-catalog");
                focusVisible([app.querySelector("[data-catalog-platform]"), app.querySelector("[data-catalog-sort]"), ...app.querySelectorAll("summary")]);
            }
        }));
        document.querySelectorAll(".hardware-catalog").forEach(app => {
            const cards = Array.from(app.querySelectorAll(".hardware-card")), grid = app.querySelector(".hardware-card-grid");
            const platform = app.querySelector("[data-catalog-platform]"), sort = app.querySelector("[data-catalog-sort]"), kind = app.querySelector("[data-catalog-kind]"), status = app.querySelector("[data-catalog-status]");
            const traitControls = Array.from(app.querySelectorAll("[data-trait]")), include = app.querySelector("[data-include-unknown]");
            const candidates = cards.map(card => byId.get(card.dataset.catalogId)).filter(Boolean);
            traitControls.forEach(select => fill(select, [...new Set(candidates.flatMap(item => traitValues(item, select.dataset.trait)))].sort(collator.compare), "Any / not sure"));
            [platform, sort, kind, status, include].filter(Boolean).forEach(control => { control.disabled = false; });
            function update() {
                const filters = { platform: platform.value, kind: kind.value, status: status.value, includeUnknown: include ? include.checked : false,
                    traits: Object.fromEntries(traitControls.map(select => [select.dataset.trait, select.value])) };
                const ordered = sortItems(candidates, sort.value, data.platforms), indexed = new Map(cards.map(card => [card.dataset.catalogId, card]));
                let count = 0;
                ordered.forEach(item => { const card = indexed.get(item.catalog_id); card.hidden = !matches(item, filters); if (!card.hidden) count++; grid.appendChild(card); });
                app.querySelector(".catalog-status").textContent = count + " of " + candidates.length + (app.dataset.hardwareApp === "identify" ? " possible matches. Traits can belong to different variants; confirm the complete label and PCB before identifying a unit." : app.dataset.hardwareHome === "true" ? " hardware entries shown." : " documented products and accessories shown. Dates and console conditions remain qualified in each reference.");
                app.querySelector(".catalog-empty").hidden = count !== 0;
            }
            [platform, sort, kind, status, include, ...traitControls].filter(Boolean).forEach(control => control.addEventListener("change", update));
            const reset = app.querySelector("[data-catalog-reset]"); reset.disabled = false;
            reset.addEventListener("click", () => { platform.value = ""; sort.value = "newest"; kind.value = ""; status.value = ""; traitControls.forEach(control => { control.value = ""; }); if (include) include.checked = true; update(); }); update();
        });
        document.querySelectorAll('[data-hardware-app="compare"]').forEach(app => {
            const picker = app.querySelector("[data-comparison-picker]"), addButton = app.querySelector("[data-comparison-add]");
            const choices = sortItems(records, "name", data.platforms);
            picker.replaceChildren(); option(picker, "Choose hardware", "");
            for (const [prefix, label] of [["model-", "Parent models"], ["revision-", "Revisions and variants"], ["accessory-", "Accessories"]]) {
                const group = element("optgroup"); group.label = label;
                choices.filter(item => item.catalog_id.startsWith(prefix)).forEach(item => option(group, item.name, item.catalog_id)); picker.appendChild(group);
            }
            picker.disabled = false;
            const differences = app.querySelector("[data-comparison-differences]"); differences.disabled = false;
            function update() {
                Array.from(picker.options).forEach(choice => { choice.disabled = !!choice.value && selected.includes(choice.value); });
                addButton.disabled = !picker.value || selected.includes(picker.value) || selected.length >= MAX_COMPARE;
                const chips = app.querySelector("[data-comparison-selections]"); chips.replaceChildren();
                selected.forEach(id => {
                    const item = byId.get(id), chip = element("div", "comparison-selection");
                    chip.appendChild(link(item.name, item.url));
                    const remove = button("Remove " + item.name, () => {
                        const owned = document.activeElement === remove, position = selected.indexOf(id);
                        selected = selected.filter(value => value !== id); syncSelection();
                        if (owned && (document.activeElement === document.body || document.activeElement === remove)) {
                            const remaining = chips.querySelectorAll("button"); (remaining[Math.min(position, remaining.length - 1)] || picker).focus();
                        }
                    }); chip.appendChild(remove); chips.appendChild(chip);
                });
                const output = app.querySelector("[data-comparison-output]"); output.replaceChildren();
                app.querySelector("[data-comparison-status]").textContent = selected.length + " of 4 entries selected. Unknown revision fields do not inherit an unqualified parent specification.";
                if (!selected.length) return;
                const table = element("table", "interactive-comparison"); table.setAttribute("role", "table");
                table.appendChild(element("caption", "", "Hardware comparison. In feature rows, No means no listed or documented support for that entry."));
                const head = element("thead"), row = element("tr"), field = element("th", "", "Field"); field.scope = "col"; row.appendChild(field);
                selected.forEach(id => {
                    const item = byId.get(id), cell = element("th"); cell.scope = "col"; cell.appendChild(link(item.name, item.url));
                    const photo = list(item.card_image_ids || item.image_ids).map(imageId => images.get(imageId)).find(p => p && p.local_path && safeLocal(p.local_path, root, true));
                    if (photo) {
                        const image = photoImage(photo, false, item.card_view); if (image) cell.appendChild(image);
                        if (typeof item.photo_scope_note === "string" && item.photo_scope_note.trim()) cell.appendChild(element("p", "photo-scope-note", item.photo_scope_note.trim()));
                        const credit = link("Photo source", photo.source_page, true); credit.className = "photo-credit";
                        credit.title = photo.photographer || photo.attribution || "Original photograph source"; cell.appendChild(credit);
                    }
                    row.appendChild(cell);
                }); head.appendChild(row); table.appendChild(head);
                const body = element("tbody");
                data.comparison_fields.forEach(spec => {
                    const values = selected.map(id => comparisonValue(byId.get(id), spec.key, parents));
                    if (differences.checked && identical(values.map(value => value.text))) return;
                    const tr = element("tr"), th = element("th", "", spec.label); th.scope = "row"; tr.appendChild(th);
                    values.forEach((value, index) => {
                        const item = byId.get(selected[index]);
                        const cell = element("td"); cell.dataset.model = item.name; cell.dataset.label = cell.dataset.model;
                        const label = element("span", "", cell.dataset.model); label.dataset.modelLabel = "";
                        cell.appendChild(label);
                        const identity = item.identification;
                        if (spec.key === "identity" && !flatten((item.technical_overrides || {}).identity) && identity && typeof identity === "object" && !Array.isArray(identity) && Object.keys(identity).length) {
                            const facts = element("dl", "comparison-identification");
                            Object.entries(identity).forEach(([key, detail]) => {
                                const group = element("div");
                                const name = key.replace(/_/g, " ").replace(/^./, char => char.toUpperCase()).replace(/\bpcb\b/gi, "PCB");
                                group.append(element("dt", "", name), element("dd", "", flatten(detail)));
                                facts.appendChild(group);
                            });
                            cell.appendChild(facts);
                        } else cell.appendChild(document.createTextNode(value.text));
                        if (value.parent) {
                            const parentNote = element("p", "comparison-parent");
                            parentNote.appendChild(link("Parent model: " + value.parent.name, value.parent.url));
                            cell.appendChild(parentNote);
                        }
                        tr.appendChild(cell);
                    }); body.appendChild(tr);
                }); table.appendChild(body); output.appendChild(table);
            }
            picker.addEventListener("change", update); differences.addEventListener("change", update);
            addButton.addEventListener("click", () => { const owned = document.activeElement === addButton; add(picker.value); picker.value = ""; update(); if (owned) picker.focus(); });
            selectionListeners.push(update);
        });
        syncSelection();
        // Until the native dialog is ready, full-size anchors retain normal
        // navigation. The popup uses registered local assets; source-only
        // references keep their ordinary source links.
        const dialog = element("dialog", "photo-dialog");
        if (typeof dialog.showModal !== "function") return;
        dialog.setAttribute("aria-labelledby", "hardware-photo-dialog-title");
        const header = element("div", "photo-dialog-header"), title = element("h2", "", "Hardware photograph"); title.id = "hardware-photo-dialog-title";
        const close = button("Close photographs", () => dialog.close());
        header.append(title, close); const photoGrid = element("div", "photo-dialog-grid"); dialog.append(header, photoGrid); document.body.appendChild(dialog);
        let opener = null;
        dialog.addEventListener("close", () => {
            if (opener && opener.isConnected && (document.activeElement === document.body || document.activeElement === dialog || dialog.contains(document.activeElement))) opener.focus({ preventScroll: true });
        });
        function showPhotos(photos, trigger) {
            if (photos.some(photo => !photo || !safeLocal(photo.local_path, root, true))) return false;
            photoGrid.replaceChildren();
            photos.forEach(photo => {
                const figure = element("figure"), image = photoImage(photo, true), caption = element("figcaption");
                image.addEventListener("error", () => { figure.insertBefore(element("p", "photo-load-error", "Image could not load. Original-file and source links remain available below."), image); }, { once: true });
                figure.appendChild(image); caption.appendChild(element("h3", "", photo.view || photo.image_id));
                caption.appendChild(element("p", "", photo.caption || "Caption unverified."));
                for (const [label, text] of [["Image ID", photo.image_id], ["Revision", photo.revision], ["Limits", photo.limitations], ["Credit", photo.photographer || photo.attribution], ["Copyright holder", photo.copyright_holder], ["Reuse", photo.permission || photo.usage_permissions || photo.license], ["Inspection", photo.verification_status], ["Source access date", photo.date_accessed], ["Photograph date", photo.photographed_on || "Unknown"]]) {
                    if (text) caption.appendChild(element("p", "", label + ": " + text));
                }
                const sources = element("p"); sources.appendChild(link("Open unchanged full-resolution original", photo.local_path));
                if (photo.source_page) { sources.appendChild(document.createTextNode(" · ")); sources.appendChild(link("Original source page", photo.source_page, true)); }
                if (photo.permission_url || photo.license_url) { sources.appendChild(document.createTextNode(" · ")); sources.appendChild(link("Photo permission terms", photo.permission_url || photo.license_url, true)); }
                caption.appendChild(sources); figure.appendChild(caption); photoGrid.appendChild(figure);
            });
            title.textContent = photos.length === 2 ? "Compare two sample photographs" : "Hardware photograph";
            opener = trigger || document.activeElement;
            try { if (!dialog.open) dialog.showModal(); close.focus(); return true; } catch (_) { return false; }
        }
        document.addEventListener("click", event => {
            if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
            const anchor = event.target.closest && event.target.closest("a[data-photo-open]");
            if (!anchor) return;
            const photo = images.get(anchor.dataset.photoId), full = photo && safeLocal(photo.local_path, root, true);
            if (full && anchor.href === full && showPhotos([photo], anchor)) event.preventDefault();
        });
        document.querySelectorAll(".gallery-toolbar").forEach(toolbar => {
            const grid = toolbar.nextElementSibling; if (!grid || !grid.classList.contains("hardware-gallery-grid")) return;
            let picked = [];
            const checkboxes = Array.from(grid.querySelectorAll("[data-photo-select]"));
            const compare = toolbar.querySelector("[data-gallery-compare]"), clear = toolbar.querySelector("[data-gallery-clear]");
            function update() {
                checkboxes.forEach(box => {
                    const photo = images.get(box.dataset.photoSelect);
                    box.checked = picked.includes(box.dataset.photoSelect);
                    box.disabled = !photo || !safeLocal(photo.local_path, root, true) || (picked.length === 2 && !box.checked);
                });
                compare.disabled = picked.length !== 2; clear.disabled = !picked.length; compare.textContent = "Compare selected photographs (" + picked.length + "/2)";
            }
            checkboxes.forEach(box => box.addEventListener("change", () => {
                const id = box.dataset.photoSelect;
                if (box.checked) { if (!picked.includes(id) && picked.length < 2) picked.push(id); }
                else picked = picked.filter(value => value !== id);
                update();
            }));
            compare.addEventListener("click", () => showPhotos(picked.map(id => images.get(id)), compare));
            clear.addEventListener("click", () => {
                const owned = document.activeElement === clear; picked = []; update();
                if (owned && focusReleased(clear)) focusVisible([...checkboxes, toolbar.querySelector("[data-gallery-source]"), toolbar.querySelector("[data-gallery-view]")]);
            }); update();
        });
    }
    function start() {
        initTimeline(); initGalleryFilters();
        const apps = Array.from(document.querySelectorAll("[data-hardware-app]"));
        const needsPhotos = document.querySelector("a[data-photo-open], input[data-photo-select]");
        if (!apps.length && !needsPhotos) return;
        document.querySelectorAll("input[data-compare-id]").forEach(input => { input.disabled = true; });
        let ready = false, retrying = false;
        async function attempt(event) {
            if (ready || retrying) return; retrying = true;
            const trigger = event && event.currentTarget;
            const owned = !!trigger && document.activeElement === trigger;
            const focusScope = trigger && trigger.closest("[data-hardware-app], .gallery-toolbar, .model-visual-intro") || document;
            document.querySelectorAll("[data-hardware-retry]").forEach(control => { control.disabled = true; });
            try {
                const data = await loadData(); enhance(data); ready = true;
                document.querySelectorAll("[data-hardware-retry], [data-hardware-load-status]").forEach(control => control.remove());
            } catch (_) {
                const containers = apps.length ? apps : [document.querySelector(".gallery-toolbar, .model-visual-intro")].filter(Boolean);
                containers.forEach(container => {
                    let message = container.querySelector("[data-hardware-load-status]");
                    if (!message) { message = element("p", "hardware-load-status"); message.dataset.hardwareLoadStatus = ""; message.setAttribute("role", "status"); container.appendChild(message); }
                    message.textContent = "Interactive catalog data could not load. Documentation, source links and full-resolution photo links remain available.";
                    if (!container.querySelector("[data-hardware-retry]")) { const retry = button("Retry interactive controls", attempt); retry.dataset.hardwareRetry = ""; container.appendChild(retry); }
                });
            } finally {
                retrying = false; document.querySelectorAll("[data-hardware-retry]").forEach(control => { control.disabled = false; });
                if (owned && focusReleased(trigger)) {
                    focusVisible(ready ? [...focusScope.querySelectorAll("[data-comparison-picker], [data-catalog-platform], [data-catalog-sort], [data-gallery-source], a[data-photo-open]"), ...focusScope.querySelectorAll("summary")] : [trigger]);
                }
            }
        }
        attempt();
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start, { once: true }); else start();
}());
