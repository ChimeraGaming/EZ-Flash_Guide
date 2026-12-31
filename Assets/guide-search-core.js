/* Shared local-index search for the website worker and main-thread fallback. */
(function (root, factory) {
  "use strict";
  var api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.GuideSearchCore = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  function normalize(value) {
    return String(value == null ? "" : value)
      .normalize("NFKD")
      .replace(/\p{M}/gu, "")
      .toLowerCase()
      .replace(/[^\p{L}\p{N}]+/gu, " ")
      .trim();
  }

  function cleanText(value) {
    return String(value == null ? "" : value).replace(/\s+/g, " ").trim();
  }

  function facetValues(value) {
    return Array.isArray(value) ? value.filter(function (item) { return typeof item === "string" && item; }) : [];
  }

  function matchesFacets(doc, filters) {
    if (!filters || typeof filters !== "object") return true;
    return [["model", "models"], ["revision", "revisions"], ["category", "categories"]].every(function (pair) {
      var selected = typeof filters[pair[0]] === "string" ? filters[pair[0]] : "";
      if (!selected) return true;
      var values = doc.facets && doc.facets[pair[1]];
      return (values && values.length ? values : ["unknown"]).indexOf(selected) !== -1;
    });
  }

  // Explicit topic forms, not a general stemmer. Ordinary saves and save states
  // remain separate indexed sections; no answer, route or section ID is chosen.
  var topicForms = [
    ["save", "saves", "saving", "saved"],
    ["backup", "backups"], ["battery", "batteries"],
    ["kernel", "kernels"], ["cheat", "cheats"], ["theme", "themes"],
    ["thumbnail", "thumbnails"], ["revision", "revisions"],
    ["updater", "updaters"], ["file", "files"]
  ];

  function queryTerms(query, phrase) {
    var literal = new Set();
    // Do not apply topic aliases to any component of a dotted filename/path.
    // This also leaves dotted version labels literal, as before.
    var filenames = String(query).match(/[^\s"'<>]+\.[\p{L}\p{N}][^\s"'<>]*/gu) || [];
    filenames.forEach(function (name) {
      normalize(name).split(" ").forEach(function (token) { literal.add(token); });
    });
    (String(query).match(/\S+/g) || []).forEach(function (piece) {
      if (/[\/\\]/.test(piece)) {
        normalize(piece).split(" ").forEach(function (token) { literal.add(token); });
      }
    });
    return Array.from(new Set(phrase.split(" "))).map(function (token) {
      var forms = [token];
      if (!literal.has(token) && !/^\d+$/.test(token)) {
        // The standalone product-brand spelling is a query alternative only.
        // Preserve compact-token matches and unchanged indexed-text offsets.
        if (token === "ezflash") {
          forms = ["ezflash", "ez flash"];
        } else {
          var family = topicForms.find(function (group) { return group.indexOf(token) !== -1; });
          if (family) forms = [token].concat(family.filter(function (form) { return form !== token; }));
        }
      }
      return { value: token, forms: forms };
    });
  }

  function containsTerm(text, term) {
    return term.forms.some(function (form) {
      // A spaced brand alternative keeps the same all-word requirement as
      // typing that spelling, alongside the original compact-token match.
      return form.split(" ").every(function (part) { return text.indexOf(part) !== -1; });
    });
  }

  function routeWeight(location) {
    var path = location.split("#")[0].toLowerCase();
    if (/^models\//.test(path)) return 40;
    if (/^(docs|tutorials|troubleshooting)\//.test(path) || /^faq\//.test(path)) return 35;
    if (/^resources\/community\//.test(path)) return 30;
    if (/^resources\/images\//.test(path)) return 25;
    if (/section_index|chimera_ez_flash_guide/.test(path)) return -140;
    if (/^resources\/research\//.test(path)) return /log|claims|completion|coverage/.test(path) ? -120 : -80;
    if (!path) return -10;
    return 0;
  }

  function prepare(docs) {
    if (!Array.isArray(docs)) throw new TypeError("Search index docs must be an array");
    var prepared = docs.map(function (doc, index) {
      if (!doc || typeof doc !== "object") throw new TypeError("Invalid search-index document at " + index);
      var title = cleanText(doc.title);
      var location = String(doc.location == null ? "" : doc.location);
      var text = cleanText(doc.text);
      var titleText = normalize(title);
      var headingIdentifiers = Array.from(title.normalize("NFKC").matchAll(/\(([^()]+)\)/g), function (match) {
        return match[1].trim();
      }).filter(function (identifier) {
        return /^[\p{L}\p{N}][\p{L}\p{N}\p{M}]*(?:[-_][\p{L}\p{N}][\p{L}\p{N}\p{M}]*)+$/u.test(identifier);
      }).map(normalize);
      var locationText = normalize(location);
      var bodyText = normalize(text);
      return {
        title: title || "Guide page",
        location: location,
        text: text,
        titleText: titleText,
        headingIdentifiers: headingIdentifiers,
        locationText: locationText,
        bodyText: bodyText,
        facets: {
          models: facetValues(doc.guide_facets && doc.guide_facets.models),
          revisions: facetValues(doc.guide_facets && doc.guide_facets.revisions),
          categories: facetValues(doc.guide_facets && doc.guide_facets.categories)
        },
        combined: titleText + " " + locationText + " " + bodyText,
        weight: routeWeight(location),
        ordinal: index
      };
    });
    var pageTitles = new Map();
    prepared.forEach(function (doc) {
      if (doc.location.indexOf("#") === -1 && !pageTitles.has(doc.location)) {
        pageTitles.set(doc.location, doc.title);
      }
    });
    prepared.forEach(function (doc) {
      var pageLocation = doc.location.split("#")[0];
      doc.pageTitle = pageTitles.get(pageLocation) || doc.title;
      doc.pageTitleText = normalize(doc.pageTitle);
      doc.combined = doc.titleText + " " + doc.pageTitleText + " " + doc.locationText + " " + doc.bodyText;
    });
    return prepared;
  }

  function wordMatch(text, token) {
    return (" " + text + " ").indexOf(" " + token + " ") !== -1;
  }

  function headingWeight(text, term) {
    if (wordMatch(text, term.value)) return 32;
    if (term.forms.some(function (form) { return wordMatch(text, form); })) return 30;
    if (text.indexOf(term.value) !== -1) return term.value.length === 1 ? 3 : 22;
    return containsTerm(text, term) ? 20 : 0;
  }

  function score(doc, terms, phrase, filenames) {
    var value = doc.weight + (doc.location.indexOf("#") !== -1 ? 12 : 0);
    // Keep broad/partial matches available, but put a complete filename
    // ahead of unrelated sections containing only its separate components.
    filenames.forEach(function (filename) {
      if ([doc.titleText, doc.pageTitleText, doc.locationText, doc.bodyText].some(function (text) {
        return wordMatch(text, filename);
      })) value += 240;
    });
    var titleWordHits = 0;
    var pageOnlyHits = 0;
    var parentHeadingWeight = 0;
    var contextualHits = 0;
    // A displayed identifier names one entry even when a sibling's longer ID
    // begins with the same words. Keep partial queries and the result set intact.
    if (doc.headingIdentifiers && doc.headingIdentifiers.indexOf(phrase) !== -1) value += 120;
    if (wordMatch(doc.titleText, phrase)) value += 100;
    terms.forEach(function (term) {
      var titleWeight = headingWeight(doc.titleText, term);
      var pageMatch = containsTerm(doc.pageTitleText, term);
      var pageWord = term.forms.some(function (form) { return wordMatch(doc.pageTitleText, form); });
      if (titleWeight) {
        if (titleWeight >= 30) titleWordHits += 1;
        value += titleWeight;
        if (/^\d{3,}$/.test(term.value) && wordMatch(doc.titleText, term.value)) value += 180;
      }
      // A numbered H1 and its page title describe the same heading. Do not
      // reward its model words twice just because the H1 has a section label.
      if (pageMatch && doc.pageTitleText !== doc.titleText &&
          doc.pageTitleText !== doc.titleText.replace(/^\d+\s+/, "")) value += (pageWord ? 18 : 6);
      if (pageWord && !titleWeight) {
        pageOnlyHits += 1;
        parentHeadingWeight += Math.max(0, headingWeight(doc.pageTitleText, term) - 18);
      }
      if (titleWeight >= 30 || pageWord) contextualHits += 1;
      if (containsTerm(doc.locationText, term)) value += 8;
      if (containsTerm(doc.bodyText, term)) value += 2;
    });
    if (titleWordHits === terms.length) value += 45;
    // A model/page name plus its topic heading is stronger than a body-only
    // navigation mention. Parent titles come only from actual index documents.
    // When heading and parent cover the query, parent-name words carry the
    // same weight as those words repeated inside one longer heading.
    if (titleWordHits && pageOnlyHits && contextualHits === terms.length) value += 110 + parentHeadingWeight;
    // Prefer the requested parent name, rather than a longer sibling name
    // that merely begins with it. This works equally for a short model query
    // and its fully written name; it does not choose any particular model.
    var contextTerms = terms.filter(function (term) {
      return !term.forms.some(function (form) { return wordMatch(doc.titleText, form); });
    });
    var contextPhrase = contextTerms.map(function (term) {
      return term.forms.find(function (form) { return wordMatch(doc.pageTitleText, form); }) || term.value;
    }).join(" ");
    if (titleWordHits && contextualHits === terms.length && contextPhrase &&
        wordMatch(doc.pageTitleText, contextPhrase) && doc.pageTitleText.endsWith(contextPhrase)) value += 45;
    // The same specificity applies in the other direction, such as a model
    // heading on a firmware-directory page, without promoting longer siblings.
    var headingTerms = terms.filter(function (term) {
      return !term.forms.some(function (form) { return wordMatch(doc.pageTitleText, form); });
    });
    var headingPhrase = headingTerms.map(function (term) {
      return term.forms.find(function (form) { return wordMatch(doc.titleText, form); }) || term.value;
    }).join(" ");
    var semanticTitle = doc.titleText.replace(/^\d+\s+/, "");
    if (headingPhrase && semanticTitle === headingPhrase) value += 45;
    if (doc.bodyText.indexOf(phrase) !== -1) value += 5;
    return value;
  }

  function originalOffset(text, normalizedOffset) {
    // Normalized indices are not raw offsets after punctuation/diacritics fold.
    var sourceOffset = 0;
    var normalizedLength = 0;
    var hasText = false;
    var pendingSpace = false;
    for (var character of text) {
      var characterOffset = sourceOffset;
      sourceOffset += character.length;
      var folded = character.normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase();
      for (var part of folded) {
        if (/[\p{L}\p{N}]/u.test(part)) {
          if (pendingSpace && hasText) {
            if (normalizedLength >= normalizedOffset) return characterOffset;
            normalizedLength += 1;
          }
          pendingSpace = false;
          if (normalizedLength >= normalizedOffset) return characterOffset;
          normalizedLength += part.length;
          hasText = true;
        } else if (hasText) {
          pendingSpace = true;
        }
      }
    }
    return text.length;
  }

  function excerpt(doc, terms, phrase) {
    if (!doc.text) return doc.title;
    var headingCoversTopic = terms.some(function (term) {
      return term.forms.some(function (form) { return wordMatch(doc.titleText, form); });
    });
    var headingAndParentCoverQuery = terms.every(function (term) {
      return term.forms.some(function (form) {
        return wordMatch(doc.titleText, form) || wordMatch(doc.pageTitleText, form);
      });
    });
    // A well-matched section should explain its workflow immediately, rather
    // than quote a later source note merely because it repeats the model name.
    var hit = headingCoversTopic && headingAndParentCoverQuery ? 0 : doc.bodyText.indexOf(phrase);
    if (hit < 0) {
      var topics = terms.filter(function (term) {
        return !containsTerm(doc.pageTitleText, term) ||
          term.forms.some(function (form) { return wordMatch(doc.titleText, form); });
      });
      var ordered = (topics.length ? topics : terms).slice().sort(function (a, b) {
        var aHeading = headingWeight(doc.titleText, a) >= 30 ? 1 : 0;
        var bHeading = headingWeight(doc.titleText, b) >= 30 ? 1 : 0;
        var aBodyOnly = a.forms.some(function (form) {
          return wordMatch(doc.titleText, form) || wordMatch(doc.pageTitleText, form);
        }) ? 0 : 1;
        var bBodyOnly = b.forms.some(function (form) {
          return wordMatch(doc.titleText, form) || wordMatch(doc.pageTitleText, form);
        }) ? 0 : 1;
        // A model mentioned only in a comparison's body must remain visible;
        // otherwise a generic topic hit could show a different model's row.
        return bBodyOnly - aBodyOnly || bHeading - aHeading || b.value.length - a.value.length;
      });
      for (var term of ordered) {
        var earliest = Infinity;
        for (var form of term.forms) {
          var occurrence = doc.bodyText.indexOf(form);
          if (occurrence >= 0) earliest = Math.min(earliest, occurrence);
        }
        hit = Number.isFinite(earliest) ? earliest : -1;
        if (hit >= 0) break;
      }
    }
    var rawHit = hit >= 0 ? originalOffset(doc.text, hit) : 0;
    var start = Math.max(0, rawHit - 80);
    if (start > 0) {
      var nextSpace = doc.text.indexOf(" ", start);
      if (nextSpace >= start && nextSpace < start + 25 && nextSpace < rawHit) start = nextSpace + 1;
      if (/[\uDC00-\uDFFF]/.test(doc.text.charAt(start))) start += 1;
    }
    var end = Math.min(doc.text.length, start + 248);
    if (end < doc.text.length) {
      var previousSpace = doc.text.lastIndexOf(" ", end);
      if (previousSpace > end - 30 && previousSpace > rawHit) end = previousSpace;
      if (/[\uD800-\uDBFF]/.test(doc.text.charAt(end - 1))) end -= 1;
    }
    return (start > 0 ? "\u2026" : "") + doc.text.slice(start, end).trim() + (end < doc.text.length ? "\u2026" : "");
  }

  function search(preparedDocs, query, offset, limit, filters) {
    if (!Array.isArray(preparedDocs)) throw new TypeError("Prepared search documents must be an array");
    var phrase = normalize(query);
    var first = Number.isFinite(Number(offset)) ? Math.max(0, Math.floor(Number(offset))) : 0;
    var count = Number.isFinite(Number(limit)) && Number(limit) > 0 ? Math.max(1, Math.floor(Number(limit))) : 15;
    if (!phrase) return { total: 0, offset: first, results: [] };
    var terms = queryTerms(query, phrase);
    var filenames = Array.from(new Set((String(query).normalize("NFKC").match(/[\p{L}\p{N}\p{M}_-]+(?:\.[\p{L}\p{N}\p{M}_-]+)*\.[\p{L}][\p{L}\p{N}\p{M}_-]*/gu) || []).map(normalize)));
    var matches = [];
    preparedDocs.forEach(function (doc) {
      if (matchesFacets(doc, filters) && terms.every(function (term) { return containsTerm(doc.combined, term); })) {
        matches.push({ doc: doc, score: score(doc, terms, phrase, filenames) });
      }
    });
    matches.sort(function (a, b) {
      if (a.score !== b.score) return b.score - a.score;
      if (a.doc.location !== b.doc.location) return a.doc.location < b.doc.location ? -1 : 1;
      return a.doc.ordinal - b.doc.ordinal;
    });
    return {
      total: matches.length,
      offset: first,
      results: matches.slice(first, first + count).map(function (match) {
        return { title: match.doc.title, pageTitle: match.doc.pageTitle, location: match.doc.location, summary: excerpt(match.doc, terms, phrase) };
      })
    };
  }

  return { normalize: normalize, prepare: prepare, search: search };
});
