/* Local, dependency-free search UI for the website edition of the guide. */
(function () {
    "use strict";
    const scriptURL = document.currentScript.src;
    const siteRoot = new URL("../", scriptURL);
    const indexURL = new URL("search/search_index.json", siteRoot);
    const workerURL = new URL("guide-search-worker.js", scriptURL);
    const PAGE_SIZE = 15;
    const DEBOUNCE_MS = 220;
    const INDEX_TIMEOUT_MS = 45000;
    const SEARCH_TIMEOUT_MS = 20000;
    const pending = new Map();
    let enginePromise = null;
    let activeWorker = null;
    let requestSerial = 0;

    function errorMessage(message) {
        return new Error(message || "Search is unavailable.");
    }

    function stopWorker(worker, error) {
        if (activeWorker === worker) {
            activeWorker = null;
            enginePromise = null;
        }
        worker.terminate();
        pending.forEach(function (job, key) {
            if (job.worker === worker) {
                clearTimeout(job.timer);
                pending.delete(key);
                job.reject(error);
            }
        });
    }

    async function loadMainThread() {
        const core = window.GuideSearchCore;
        if (!core || typeof core.prepare !== "function" || typeof core.search !== "function") {
            throw errorMessage("The local search code could not load.");
        }
        const controller = typeof AbortController === "function" ? new AbortController() : null;
        let timer;
        const deadline = new Promise(function (_, reject) {
            timer = setTimeout(function () {
                if (controller) controller.abort();
                reject(errorMessage("The search index took too long to load."));
            }, INDEX_TIMEOUT_MS);
        });
        try {
            const loaded = fetch(indexURL.href, {
                credentials: "same-origin",
                signal: controller ? controller.signal : undefined
            }).then(function (response) {
                if (!response.ok) throw errorMessage("The search index could not load.");
                return response.json();
            }).then(function (index) {
                if (!index || !Array.isArray(index.docs)) throw errorMessage("The search index is invalid.");
                return { kind: "main", core: core, docs: core.prepare(index.docs) };
            });
            return await Promise.race([loaded, deadline]);
        } finally {
            clearTimeout(timer);
        }
    }

    function loadWorker() {
        let worker;
        try {
            worker = new window.Worker(workerURL.href);
        } catch (_) {
            return loadMainThread();
        }
        activeWorker = worker;
        return new Promise(function (resolve, reject) {
            let ready = false;
            const timer = setTimeout(function () {
                fail(errorMessage("The search index took too long to load."));
            }, INDEX_TIMEOUT_MS);
            function fail(error) {
                clearTimeout(timer);
                stopWorker(worker, error);
                if (!ready) reject(error);
            }
            worker.addEventListener("error", function () {
                fail(errorMessage("The local search worker could not load."));
            });
            worker.addEventListener("message", function (event) {
                const message = event.data;
                if (!message || typeof message !== "object") return;
                if (message.type === "ready") {
                    if (ready || activeWorker !== worker) return;
                    ready = true;
                    clearTimeout(timer);
                    resolve({ kind: "worker", worker: worker });
                    return;
                }
                const key = message.channel + ":" + message.requestId;
                const job = pending.get(key);
                if (message.type === "error") {
                    if (job && job.worker === worker) {
                        clearTimeout(job.timer);
                        pending.delete(key);
                        job.reject(errorMessage("The local search could not finish."));
                    } else if (!message.channel) {
                        fail(errorMessage("The local search index could not load."));
                    }
                    return;
                }
                if (message.type !== "results" || !job || job.worker !== worker) return;
                if (message.query !== job.query || message.offset !== job.offset) return;
                clearTimeout(job.timer);
                pending.delete(key);
                job.resolve(message);
            });
            try {
                worker.postMessage({ type: "init", indexUrl: indexURL.href });
            } catch (_) {
                fail(errorMessage("The local search worker could not start."));
            }
        });
    }

    function getEngine() {
        if (!enginePromise) {
            const load = typeof window.Worker === "function" ? loadWorker() : loadMainThread();
            enginePromise = load.catch(function (error) {
                enginePromise = null;
                throw error;
            });
        }
        return enginePromise;
    }

    function search(engine, request) {
        if (engine.kind === "main") {
            return Promise.resolve().then(function () {
                return engine.core.search(engine.docs, request.query, request.offset, PAGE_SIZE, request.facets);
            });
        }
        return new Promise(function (resolve, reject) {
            const key = request.channel + ":" + request.requestId;
            const timer = setTimeout(function () {
                stopWorker(engine.worker, errorMessage("The local search took too long."));
            }, SEARCH_TIMEOUT_MS);
            pending.set(key, {
                worker: engine.worker, query: request.query, offset: request.offset,
                resolve: resolve, reject: reject, timer: timer
            });
            try {
                engine.worker.postMessage(request);
            } catch (_) {
                stopWorker(engine.worker, errorMessage("The local search could not start."));
            }
        });
    }

    function element(tag, className, text) {
        const node = document.createElement(tag);
        if (className) node.className = className;
        if (text !== undefined) node.textContent = text;
        return node;
    }

    function localURL(location) {
        // MkDocs uses an empty location for the homepage document.
        if (typeof location !== "string") return null;
        try {
            const url = new URL(location, siteRoot);
            if (url.origin !== siteRoot.origin || url.protocol !== siteRoot.protocol ||
                !url.pathname.startsWith(siteRoot.pathname) || url.username || url.password ||
                /%2f|%5c/i.test(url.pathname)) return null;
            return url;
        } catch (_) {
            return null;
        }
    }

    function resultType(url) {
        const path = url.pathname.slice(siteRoot.pathname.length).toLowerCase();
        if (path.includes("/kernel_updates/")) return "Release history";
        if (/^models\/(gba|gba_nds|gb|all_ds)\//.test(path)) return "Device guide";
        if (path.startsWith("models/")) return "Model reference";
        if (path.startsWith("tutorials/")) return "Tutorial";
        if (path.startsWith("troubleshooting/")) return "Troubleshooting";
        if (path.startsWith("resources/community/")) return "Community project";
        if (path.startsWith("resources/images/")) return "Image reference";
        if (path.startsWith("resources/research/")) return "Research record";
        if (path.startsWith("resources/")) return "Resource";
        if (path.startsWith("faq")) return "FAQ";
        if (path.startsWith("docs/firmware")) return "Firmware reference";
        if (path.startsWith("docs/")) return "Guide";
        return "Guide index";
    }

    function resultArticle(result) {
        if (!result || typeof result !== "object") return null;
        const url = localURL(result.location);
        if (!url) return null;
        const article = element("article", "search-result");
        const pageTitle = typeof result.pageTitle === "string" ? result.pageTitle : "";
        const context = pageTitle && pageTitle !== result.title ? " · " + pageTitle : "";
        article.appendChild(element("p", "search-result-type", resultType(url) + context));
        const heading = element("h3");
        const link = element("a", "", typeof result.title === "string" ? result.title : "Guide section");
        link.href = url.href;
        heading.appendChild(link);
        article.appendChild(heading);
        article.appendChild(element("p", "search-result-summary",
            typeof result.summary === "string" && result.summary ? result.summary : "Open this guide section."));
        return article;
    }

    function browseAdvice(container, text) {
        container.appendChild(element("p", "", text));
        const links = element("p");
        links.appendChild(document.createTextNode("Browse: "));
        [["Models/", "Models"], ["Docs/Setup/", "Setup"], ["Docs/Save/", "Saves"],
            ["Troubleshooting/", "Troubleshooting"]].forEach(function (entry, index) {
            if (index) links.appendChild(document.createTextNode(" · "));
            const link = element("a", "", entry[1]);
            link.href = new URL(entry[0], siteRoot).href;
            links.appendChild(link);
        });
        container.appendChild(links);
    }

    function invalidate(context) {
        clearTimeout(context.debounce);
        context.requestId = ++requestSerial;
        context.busy = false;
        context.focusHeading = false;
    }

    function selectedFacets(context) {
        const controls = context.facetControls || {};
        return {
            model: controls.model ? controls.model.value : "",
            revision: controls.revision ? controls.revision.value : "",
            category: controls.category ? controls.category.value : ""
        };
    }

    function facetKey(context) {
        return JSON.stringify(selectedFacets(context));
    }

    function updateRevisionOptions(context) {
        const controls = context.facetControls || {};
        const revision = controls.revision;
        if (!revision) return;
        const model = controls.model ? controls.model.value : "";
        let cleared = false;
        Array.from(revision.options || revision.querySelectorAll("option")).forEach(function (option) {
            const parent = option.getAttribute("data-model-id") || "";
            const unavailable = Boolean(model && parent && parent !== model);
            option.hidden = unavailable;
            option.disabled = unavailable;
            if (unavailable && revision.value === option.value) {
                revision.value = "";
                cleared = true;
            }
        });
        if (context.facetStatus) context.facetStatus.textContent = cleared ?
            "Revision filter reset to all revisions because the selected model changed." : "";
    }

    function resetFacets(context) {
        const controls = context.facetControls || {};
        Object.keys(controls).forEach(function (name) { controls[name].value = ""; });
        updateRevisionOptions(context);
    }

    function clear(context, focus, keepFacets) {
        invalidate(context);
        if (!keepFacets) resetFacets(context);
        context.input.value = "";
        context.query = "";
        context.facetKey = facetKey(context);
        context.shown = 0;
        context.nextOffset = 0;
        context.filtered = false;
        context.results.replaceChildren();
        context.advice.replaceChildren();
        context.results.removeAttribute("aria-busy");
        context.more.hidden = true;
        context.more.disabled = false;
        const scoped = Object.values(selectedFacets(context)).some(Boolean);
        context.status.textContent = scoped ? "Enter a query to search within the selected reference filters." :
            "Enter a model name, filename, or topic to search all guide pages.";
        if (context.channel === "home") context.panel.hidden = true;
        if (focus) context.input.focus();
    }

    function showError(context, action) {
        context.status.textContent = "Search is unavailable. Try again or browse the guide.";
        const retry = element("button", "search-retry", "Retry search");
        retry.type = "button";
        retry.addEventListener("click", function () {
            const sameQuery = context.input.value.trim() === action.query && facetKey(context) === action.facetsKey;
            run(context, sameQuery ? action.offset : 0, sameQuery && action.append, false, retry);
        });
        context.advice.appendChild(retry);
        browseAdvice(context.advice, "Your query stays in this browser. You can also open a guide below.");
        return retry;
    }

    async function run(context, offset, append, focusHeading, trigger) {
        clearTimeout(context.debounce);
        const query = context.input.value.trim();
        if (!query) {
            clear(context, false, true);
            return;
        }
        const facets = selectedFacets(context);
        const filtersKey = JSON.stringify(facets);
        // Removing Retry or disabling More can move native focus to BODY.
        // Remember ownership before either mutation, and respect later focus.
        const ownedTrigger = trigger && document.activeElement === trigger;
        let nextFocus = null;
        const requestId = ++requestSerial;
        context.requestId = requestId;
        context.query = query;
        context.facetKey = filtersKey;
        context.busy = true;
        context.focusHeading = focusHeading;
        context.panel.hidden = false;
        context.advice.replaceChildren();
        if (!append) {
            context.results.replaceChildren();
            context.shown = 0;
            context.filtered = false;
        }
        context.more.hidden = !append;
        context.more.disabled = true;
        context.status.textContent = append ? "Loading more results…" :
            Object.values(facets).some(Boolean) ? "Searching filtered guide references…" : "Searching all guide pages…";
        context.results.setAttribute("aria-busy", "true");
        const current = function () {
            return context.requestId === requestId && context.input.value.trim() === query && facetKey(context) === filtersKey;
        };
        try {
            const engine = await getEngine();
            if (!current()) return;
            const response = await search(engine, {
                type: "search", channel: context.channel, requestId: requestId,
                query: query, offset: offset, facets: facets
            });
            if (!current()) return;
            if (!response || !Array.isArray(response.results) ||
                !Number.isSafeInteger(response.total) || response.total < 0 || response.offset !== offset ||
                response.results.length > PAGE_SIZE || response.total < offset + response.results.length ||
                (response.total > offset && response.results.length === 0)) {
                throw errorMessage("The search response is invalid.");
            }
            const fragment = document.createDocumentFragment();
            let added = 0;
            response.results.forEach(function (result) {
                const article = resultArticle(result);
                if (article) {
                    fragment.appendChild(article);
                    added += 1;
                }
            });
            if (response.results.length && !added) throw errorMessage("The result links are invalid.");
            const firstNewLink = fragment.querySelector("a");
            context.results.appendChild(fragment);
            context.shown += added;
            context.filtered = context.filtered || added !== response.results.length;
            context.nextOffset = offset + response.results.length;
            context.more.hidden = context.nextOffset >= response.total;
            context.more.disabled = false;
            if (!response.total) {
                context.status.textContent = "No matching guide sections.";
                browseAdvice(context.advice, "Try a model name, update filename, error message, or fewer words.");
            } else if (context.filtered) {
                context.status.textContent = context.shown + " guide results shown.";
            } else {
                context.status.textContent = "Showing " + context.shown + " of " + response.total +
                    (response.total === 1 ? " matching section." : " matching sections.");
            }
            if (ownedTrigger) nextFocus = firstNewLink || context.heading || context.input;
        } catch (_) {
            if (current()) nextFocus = showError(context, { query: query, offset: offset, append: append, facetsKey: filtersKey });
        } finally {
            if (current()) {
                context.busy = false;
                context.more.disabled = false;
                context.results.removeAttribute("aria-busy");
                if (ownedTrigger && nextFocus &&
                    (document.activeElement === trigger || document.activeElement === document.body)) {
                    nextFocus.focus();
                }
                if (context.focusHeading && context.heading &&
                    (document.activeElement === document.body || document.activeElement === context.input ||
                        context.form.contains(document.activeElement))) {
                    context.heading.focus();
                    context.heading.scrollIntoView({ block: "start" });
                }
            }
        }
    }

    function bind(context) {
        const facetRoot = context.facetRoot || context.form;
        context.facetControls = {};
        if (facetRoot) {
            facetRoot.querySelectorAll("[data-search-filter]").forEach(function (control) {
                const name = control.getAttribute("data-search-filter");
                if (["model", "revision", "category"].includes(name)) context.facetControls[name] = control;
            });
            context.facetStatus = facetRoot.querySelector("[data-search-facet-status]");
        }
        context.advice = element("div", "search-advice");
        context.results.parentNode.insertBefore(context.advice, context.results.nextSibling);
        context.status.classList.add("search-status");
        context.status.setAttribute("role", "status");
        context.status.setAttribute("aria-live", "polite");
        context.status.setAttribute("aria-atomic", "true");
        context.input.setAttribute("aria-label", "Search all guide pages");
        context.input.setAttribute("aria-controls", context.results.id);
        context.input.setAttribute("enterkeyhint", "search");
        context.input.setAttribute("autocomplete", "off");
        context.more.type = "button";
        context.more.classList.add("search-more");
        context.more.textContent = "Show more results";
        context.more.setAttribute("aria-controls", context.results.id);
        clear(context, false);

        function typed() {
            invalidate(context);
            if (context.composing) return;
            if (!context.input.value.trim()) {
                clear(context, false, true);
                return;
            }
            context.debounce = setTimeout(function () { run(context, 0, false, false); }, DEBOUNCE_MS);
        }
        context.input.addEventListener("input", typed);
        context.input.addEventListener("compositionstart", function () {
            context.composing = true;
            invalidate(context);
        });
        context.input.addEventListener("compositionend", function () {
            context.composing = false;
            typed();
        });
        context.form.addEventListener("submit", function (event) {
            event.preventDefault();
            if (!context.composing) run(context, 0, false, true);
        });
        context.input.addEventListener("keydown", function (event) {
            if (event.isComposing) return;
            if (event.key === "ArrowDown") {
                const first = context.results.querySelector("a");
                if (first && !context.busy && context.input.value.trim() === context.query && facetKey(context) === context.facetKey) {
                    event.preventDefault();
                    first.focus();
                }
            } else if (event.key === "Escape" && context.channel === "home") {
                event.preventDefault();
                clear(context, true);
            }
        });
        context.more.addEventListener("click", function () {
            if (!context.busy && context.input.value.trim() === context.query && facetKey(context) === context.facetKey) {
                run(context, context.nextOffset, true, false, context.more);
            }
        });
        if (context.clearButton) {
            context.clearButton.type = "button";
            context.clearButton.addEventListener("click", function () { clear(context, true); });
        }
        Object.keys(context.facetControls).forEach(function (name) {
            context.facetControls[name].addEventListener("change", function () {
                if (name === "model") updateRevisionOptions(context);
                invalidate(context);
                if (!context.composing) run(context, 0, false, false);
            });
        });
        if (facetRoot) {
            facetRoot.querySelectorAll("[data-search-facets-reset]").forEach(function (button) {
                button.addEventListener("click", function () {
                    resetFacets(context);
                    invalidate(context);
                    if (!context.composing) run(context, 0, false, false);
                });
            });
            facetRoot.querySelectorAll("[data-search-facets-clear]").forEach(function (button) {
                button.addEventListener("click", function () { clear(context, true); });
            });
        }
        return context;
    }

    function init() {
        const homeForm = document.getElementById("guide-search-form");
        let home = null;
        if (homeForm) {
            home = bind({ channel: "home", form: homeForm,
                input: document.getElementById("guide-search-input"),
                panel: document.getElementById("guide-search-panel"),
                heading: document.getElementById("guide-search-heading"),
                status: document.getElementById("guide-search-status"),
                results: document.getElementById("guide-search-results"),
                more: document.getElementById("guide-search-more"),
                clearButton: document.getElementById("guide-search-clear") });
            document.querySelectorAll("[data-search-query]").forEach(function (button) {
                button.addEventListener("click", function () {
                    home.input.value = button.getAttribute("data-search-query") || "";
                    home.input.focus();
                    run(home, 0, false, true);
                });
            });
        }
        const modalInput = document.getElementById("mkdocs-search-query");
        let modal = null;
        if (modalInput) {
            const results = document.getElementById("mkdocs-search-results");
            const status = element("p", "search-status");
            status.id = "guide-modal-search-status";
            results.parentNode.insertBefore(status, results);
            const more = element("button", "search-more");
            results.parentNode.insertBefore(more, results.nextSibling);
            const label = element("label", "", "Search all guide pages");
            label.htmlFor = modalInput.id;
            modalInput.parentNode.insertBefore(label, modalInput);
            modalInput.setAttribute("aria-describedby", status.id);
            modal = bind({ channel: "modal", form: modalInput.form || modalInput.closest("form"),
                facetRoot: document.getElementById("mkdocs_search_modal"), input: modalInput,
                panel: results.parentNode, status: status, results: results, more: more });
            document.getElementById("mkdocs_search_modal").addEventListener("shown.bs.modal", function () {
                if (modal.input.value.trim() && (modal.input.value.trim() !== modal.query || facetKey(modal) !== modal.facetKey)) {
                    run(modal, 0, false, false);
                }
            });
        }
        const initialQuery = new URL(window.location.href).searchParams.get("q");
        const target = home || modal;
        if (target && initialQuery && initialQuery.trim()) {
            target.input.value = initialQuery;
            run(target, 0, false, Boolean(home));
        }
    }

    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
    else init();
}());
