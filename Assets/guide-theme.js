/* Apply the saved reader theme before paint; bind its accessible control later. */
(function () {
    "use strict";
    const KEY = "chimera-guide-theme";
    const root = document.documentElement;
    const preference = typeof window.matchMedia === "function" ? window.matchMedia("(prefers-color-scheme: dark)") : null;
    let choice = null;
    let storage = null;

    function valid(value) {
        return value === "dark" || value === "light" ? value : null;
    }

    try {
        storage = window.localStorage;
        choice = valid(storage.getItem(KEY));
    } catch (_) { /* Storage can be unavailable. */ }

    function apply() {
        const theme = choice || (preference && preference.matches ? "dark" : "light");
        root.setAttribute("data-guide-theme", theme);
        root.setAttribute("data-bs-theme", theme);
        root.style.colorScheme = theme;
        const button = document.getElementById("guide-theme-toggle");
        if (button) {
            const label = theme === "dark" ? "Switch to light mode" : "Switch to dark mode";
            button.setAttribute("aria-pressed", String(theme === "dark"));
            button.title = label;
            button.hidden = false;
        }
        const light = document.getElementById("hljs-light");
        const dark = document.getElementById("hljs-dark");
        if (light) light.disabled = theme === "dark";
        if (dark) dark.disabled = theme !== "dark";
    }

    apply();
    function bind() {
        const button = document.getElementById("guide-theme-toggle");
        if (button) button.addEventListener("click", function () {
            choice = root.getAttribute("data-guide-theme") === "dark" ? "light" : "dark";
            try { if (storage) storage.setItem(KEY, choice); } catch (_) { /* Keep this page usable. */ }
            apply();
        });
        apply();
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bind, { once: true });
    else bind();
    if (preference) {
        const followSystem = function () { if (!choice) apply(); };
        if (typeof preference.addEventListener === "function") preference.addEventListener("change", followSystem);
        else if (typeof preference.addListener === "function") preference.addListener(followSystem);
    }
    window.addEventListener("storage", function (event) {
        if (!storage || event.storageArea !== storage) return;
        if (event.key === KEY || event.key === null) {
            choice = valid(event.newValue);
            apply();
        }
    });
})();
