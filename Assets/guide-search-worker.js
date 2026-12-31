/* Search uses only this website's index; no external query service is used. */
"use strict";
importScripts("guide-search-core.js");

var indexPromise = null;
var loadedIndexUrl = null;

function loadIndex(indexUrl) {
  var url = new URL(indexUrl || "../search/search_index.json", self.location.href);
  if (url.origin !== self.location.origin) throw new Error("The search index must use this website's origin");
  if (indexPromise) {
    if (url.href !== loadedIndexUrl) throw new Error("A different search index is already loading");
    return indexPromise;
  }
  loadedIndexUrl = url.href;
  indexPromise = fetch(url.href, { credentials: "same-origin" }).then(function (response) {
    if (!response.ok) throw new Error("The search index could not be loaded (" + response.status + ")");
    return response.json();
  }).then(function (index) {
    if (!index || !Array.isArray(index.docs)) throw new Error("The search index contains no document array");
    return GuideSearchCore.prepare(index.docs);
  });
  return indexPromise;
}

self.onmessage = async function (event) {
  var message = event.data || {};
  try {
    if (message.type === "init") {
      await loadIndex(message.indexUrl);
      self.postMessage({ type: "ready" });
    } else if (message.type === "search") {
      if (!indexPromise) throw new Error("Search has not been initialized");
      var prepared = await indexPromise;
      var result = GuideSearchCore.search(prepared, message.query, message.offset, 15, message.facets);
      self.postMessage({
        type: "results", channel: message.channel, requestId: message.requestId,
        query: message.query, total: result.total, offset: result.offset, results: result.results
      });
    }
  } catch (error) {
    self.postMessage({
      type: "error", channel: message.channel, requestId: message.requestId,
      message: error && error.message ? error.message : "Search could not be loaded"
    });
  }
};
