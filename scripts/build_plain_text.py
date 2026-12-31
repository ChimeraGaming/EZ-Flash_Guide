"""Compile the complete GameFAQs-style plain-text edition from canonical Markdown.

Order: introduction and directory, actual models, comparisons, setup, firmware
and detailed histories, storage, saves, gameplay, tutorials, troubleshooting,
FAQ, glossary/batteries, sources/community profiles, and contribution records.
New numbered pages within the active documentation folders are also included.
The source archive, private/configuration folders, JSON evidence payloads,
generated coverage matrix and redundant complete Markdown section index are
not copied. User-facing research/validation/completion reports are back matter
when present. A grouped front quick index leads to chapters, models and community
profiles; complete numerical contents precede the reference back matter.
Markdown is authoritative; this script only changes presentation.

Uses the Python standard library. Run add_banners.py before this script.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import html
import json
from pathlib import Path
import re
import textwrap
import unicodedata
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Resources" / "Chimera_EZ_Flash_Guide.txt"
WIDTH = 80
REVIEWED = "2026-12-30"
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
NUMBERED = re.compile(r"^\[(\d+)\]\s*(.*)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
REFERENCE = re.compile(r'^\s*\[([^\]]+)\]:\s*(?:<([^>]+)>|(\S+))(?:\s+[\'"].*)?$')
LIST = re.compile(r"^(\s*)([-+*]|\d+[.)])\s+(.+)$")


def readable_text(value: str) -> str:
    replacements = {
        "\u2013": "-", "\u2014": " - ", "\u2018": "'", "\u2019": "'",
        "\u201c": '"', "\u201d": '"', "\u2026": "...", "\u00a0": " ",
        "\u00d7": "x", "\u00f7": "/", "\u2264": "<=", "\u2265": ">=",
        "\u2192": " to ", "\u2190": " from ", "\u00b0": " degrees ",
        "\u03bc": "micro", "\u00b5": "micro", "\u2122": "(TM)",
        "\u00ae": "(R)", "\u00a9": "(c)", "\u2022": "-", "\u00b7": "|",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    result = []
    for character in value:
        if ord(character) < 128:
            result.append(character)
            continue
        folded = unicodedata.normalize("NFKD", character).encode("ascii", "ignore").decode("ascii")
        # Preserve readable names that have no Latin transliteration.
        result.append(folded or character)
    return "".join(result)


def display_width(value: str) -> int:
    """Count full-width source names as two columns in monospaced readers."""
    return sum(0 if unicodedata.combining(c) else 2 if unicodedata.east_asian_width(c) in ("W", "F") else 1 for c in value)


def wrap(value: str, initial: str = "", following: str | None = None, width: int = WIDTH) -> list[str]:
    if following is None:
        following = initial
    if any(unicodedata.east_asian_width(c) in ("W", "F") for c in value):
        lines = []
        prefix = initial
        words = []
        for word in value.split():
            candidate = prefix + " ".join([*words, word])
            if words and display_width(candidate) > width:
                lines.append(prefix + " ".join(words))
                prefix, words = following, [word]
            else:
                words.append(word)
        return [*lines, prefix + " ".join(words)] if words else [initial.rstrip()]
    return textwrap.wrap(
        value, width=width, initial_indent=initial, subsequent_indent=following,
        break_long_words=False, break_on_hyphens=False,
    ) or [initial.rstrip()]


def framed(lines: list[str], heavy: bool = False) -> list[str]:
    border = "+" + ("=" if heavy else "-") * (WIDTH - 2) + "+"
    content = []
    for line in lines:
        content.extend(textwrap.wrap(line, WIDTH - 4, break_long_words=False, break_on_hyphens=False) or [""])
    return [border, *("| " + line.ljust(WIDTH - 4) + " |" for line in content), border]


def read_models() -> list[dict]:
    models = []
    for family in ("legacy", "modern", "ds_gb", "additional"):
        models.extend(json.loads((ROOT / "Resources" / "Data" / f"{family}.json").read_text(encoding="utf-8")))
    return sorted(models, key=lambda item: item["id"])


def source_order_key(path: Path) -> tuple[str, ...]:
    """Keep the established page order on both Windows and case-sensitive hosts."""
    return tuple(part.casefold() for part in path.relative_to(ROOT).parts)


def source_paths() -> list[Path]:
    models = read_models()
    names = ["README.md", "Models/README.md", "Models/GBA/2001_EZ-Flash_Advance.md",
             "Models/GBA_NDS/2007_2010_EZ-Flash_V_Vi.md"]
    names.extend(model["path"] for model in models)
    names.extend(["Docs/Comparisons.md", "Docs/Setup.md", "Docs/README.md", "Docs/Firmware.md", "Docs/Firmware_Packages.md"])
    names.extend(path.relative_to(ROOT).as_posix() for path in sorted((ROOT / "Models/GBA/Kernel_Updates").glob("*.md"), key=source_order_key))
    names.extend([
        "Docs/Directory_Structure.md", "Docs/Save.md", "Tutorials/Editing_Save_Files.md",
        "Docs/Gameplay.md", "Docs/Homebrew.md", "Tutorials/Emulating NES and SEGA Master System.md",
        "Docs/EZ_Flash_Jr_Resources/README.md", "Tutorials/Cheats.md", "Tutorials/ROM_Dumping_and_Patching.md",
        "Tutorials/README.md", "Docs/Theme_Files.md", "Tutorials/Creating_Themes.md",
        "Tutorials/Creating_Thumbnails.md", "Docs/Recommended_Tools.md", "Troubleshooting/README.md",
        "Troubleshooting/Crystal_Oscillator_Failure_No_Nintendo_Logo_Fix.md",
        "Troubleshooting/Real_Time_Clock.md", "FAQ.md", "Docs/Glossary.md", "Models/Batteries.md",
        "Resources/README.md", "Resources/Images/README.md", "Resources/Images/Source_Index.md", "Resources/Images/Legacy.md",
        "Resources/Images/Modern.md", "Resources/Images/GB_DS.md",
        "Resources/Community/README.md", "Resources/Community/Simple.md",
        "Resources/Community/DS_Style.md", "Resources/Community/DSSMM.md", "Resources/Community/Junior.md",
        "Resources/Community/Tools_and_Legacy.md", "Assets/ASCII/README.md", "CHANGELOG.md", "CONTRIBUTING.md",
    ])
    # Explicit public reports only; no raw research payloads or archived prose.
    reports = ["RESEARCH_STATUS.md", "Resources/Research/Repository_Review.md", "Resources/Research/Validation.md",
               "Resources/Research/Completion_Report.md"]
    names.extend(name for name in reports if (ROOT / name).exists())
    paths = [ROOT / name for name in names]
    for path in paths:
        if not path.exists():
            raise ValueError(f"Missing canonical page: {path.relative_to(ROOT)}")
    # Future numbered canonical topics must not quietly disappear from the export.
    extras = []
    for folder in ("Models", "Hardware", "Docs", "Tutorials", "Troubleshooting", "Resources/Community", "Resources/Images", "Resources/Research", "Assets/ASCII"):
        for path in (ROOT / folder).rglob("*.md"):
            if path.name in ("Coverage.md", "Section_Index.md") or "Archive" in path.parts:
                continue
            if path not in paths and re.search(r"^#{1,6}\s+\[\d+\]", path.read_text(encoding="utf-8"), re.MULTILINE):
                extras.append(path)
    paths.extend(sorted(extras, key=source_order_key))
    if len(set(paths)) != len(paths):
        raise ValueError("The canonical export order contains a duplicate page")
    if any(not path.resolve().is_relative_to(ROOT) or "Archive" in path.parts for path in paths):
        raise ValueError("The export may only read canonical workspace documentation")
    return paths


def headings(text: str) -> list[tuple[int, str]]:
    result = []
    fence = None
    for line in text.splitlines():
        hit = FENCE.match(line)
        if hit:
            marker = hit.group(1)[0]
            fence = None if marker == fence else marker if fence is None else fence
            continue
        if fence is None and (hit := HEADING.match(line)):
            result.append((len(hit.group(1)), hit.group(2)))
    return result


@dataclass
class Section:
    identifier: str
    title: str
    level: int
    body_line: int


class Compiler:
    def __init__(self, paths: list[Path]):
        self.paths = paths
        self.contents = {path: path.read_text(encoding="utf-8") for path in paths}
        self.page_ids = {}
        self.slugs = {}
        for path, content in self.contents.items():
            for _, title in headings(content):
                numbered = NUMBERED.match(title)
                if numbered:
                    self.page_ids.setdefault(path, numbered.group(1))
                    slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
                    self.slugs[(path, slug)] = numbered.group(1)
        self.external: dict[str, tuple[str, str]] = {}
        self.local: dict[str, str] = {}
        self.sections: list[Section] = []
        self.body: list[str] = []

    def reference(self, label: str, target: str, origin: Path) -> str:
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc:
            if target not in self.external:
                self.external[target] = (f"R{len(self.external) + 1:04d}", label)
            return self.add_identifier(label, self.external[target][0])
        fragment = unquote(parsed.fragment)
        destination = origin if not parsed.path else (origin.parent / unquote(parsed.path)).resolve()
        if destination == OUTPUT:
            return label + " (this text edition)"
        if destination == ROOT / "Resources/Section_Index.md" and fragment in ("", "1505"):
            return self.add_identifier(label, "99904")
        if destination in self.contents:
            identifier = fragment if fragment.isdecimal() else self.slugs.get((destination, fragment)) if fragment else self.page_ids.get(destination)
            if identifier:
                return self.add_identifier(label, identifier)
        try:
            local = destination.relative_to(ROOT).as_posix()
        except ValueError:
            raise ValueError(f"Local reference escapes the repository: {target}")
        if fragment:
            local += "#" + fragment
        if local not in self.local:
            self.local[local] = f"F{len(self.local) + 1:04d}"
        return self.add_identifier(label, self.local[local])

    @staticmethod
    def add_identifier(label: str, identifier: str) -> str:
        if label == identifier:
            return f"[{identifier}]"
        if label.startswith(identifier + " "):
            return f"[{identifier}]" + label[len(identifier):]
        if f"[{identifier}]" in label:
            return label
        return f"{label} [{identifier}]"

    @staticmethod
    def closing(text: str, start: int, opening: str, closing: str) -> int | None:
        depth = 1
        escaped = False
        for index in range(start + 1, len(text)):
            character = text[index]
            if escaped:
                escaped = False
            elif character == "\\":
                escaped = True
            elif character == opening:
                depth += 1
            elif character == closing:
                depth -= 1
                if depth == 0:
                    return index
        return None

    def inline(self, text: str, origin: Path, definitions: dict[str, str]) -> str:
        codes = []
        def protect(match):
            codes.append(match.group(2))
            return f"\x01{len(codes) - 1}\x02"
        text = re.sub(r"(`+)(.*?)\1", protect, text)
        text = re.sub(r"<br\s*/?>", " / ", text, flags=re.IGNORECASE)
        text = re.sub(r'<a\s+[^>]*href=[\'"]([^\'"]+)[\'"][^>]*>(.*?)</a>',
                      lambda m: self.reference(re.sub(r"<[^>]+>", "", m.group(2)), m.group(1), origin), text, flags=re.IGNORECASE)
        text = re.sub(r'<img\s+[^>]*>', lambda m: self.html_image(m.group(), origin), text, flags=re.IGNORECASE)
        text = re.sub(r"<((?:https?://|mailto:)[^>]+)>", lambda m: self.reference(m.group(1), m.group(1), origin), text)
        # Only real presentation tags are stripped. A comparison such as
        # "<32 GB or >128 GB" must retain its technical meaning.
        text = re.sub(
            r"</?(?:a|abbr|b|blockquote|br|caption|code|dd|details|div|dl|dt|em|figcaption|figure|hr|i|img|li|ol|p|pre|s|small|span|strong|sub|summary|sup|table|tbody|td|th|thead|tr|u|ul)(?:\s[^>]*)?\s*/?>",
            "", text, flags=re.IGNORECASE,
        )
        result = []
        index = 0
        while index < len(text):
            image = text.startswith("![", index)
            start = index + 1 if image else index
            if text[start:start + 1] != "[":
                result.append(text[index]); index += 1; continue
            end = self.closing(text, start, "[", "]")
            if end is None:
                result.append(text[index]); index += 1; continue
            label = text[start + 1:end]
            next_index = end + 1
            target = None
            if text[next_index:next_index + 1] == "(":
                target_end = self.closing(text, next_index, "(", ")")
                if target_end is not None:
                    target = text[next_index + 1:target_end].strip()
                    if target.startswith("<") and ">" in target:
                        target = target[1:target.index(">")]
                    else:
                        target = re.sub(r'\s+[\'"][^\'"]*[\'"]\s*$', "", target)
                    next_index = target_end + 1
            elif text[next_index:next_index + 1] == "[":
                ref_end = self.closing(text, next_index, "[", "]")
                if ref_end is not None:
                    name = text[next_index + 1:ref_end] or label
                    target = definitions.get(name.casefold())
                    if target:
                        next_index = ref_end + 1
            else:
                target = definitions.get(label.casefold())
            if target:
                result.append(("Image: " if image else "") + self.reference(label, html.unescape(target), origin))
                index = next_index
            else:
                result.append(text[index:end + 1]); index = end + 1
        text = "".join(result)
        text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
        text = re.sub(r"(?<!\w)__(.*?)__(?!\w)", r"\1", text)
        text = re.sub(r"(?<!\w)\*([^*\n]+)\*(?!\w)", r"\1", text)
        text = re.sub(r"\\([\\`*_{}\[\]()#+.!|>-])", r"\1", text)
        text = html.unescape(text)
        for number, code in enumerate(codes):
            text = text.replace(f"\x01{number}\x02", code)
        return readable_text(text)

    def html_image(self, markup: str, origin: Path) -> str:
        attrs = dict((key.lower(), html.unescape(value)) for key, _, value in re.findall(r'([\w-]+)\s*=\s*([\'"])(.*?)\2', markup))
        label = "Image: " + attrs.get("alt", "Illustration")
        return self.reference(label, attrs["src"], origin) if "src" in attrs else label

    def heading(self, title: str, level: int) -> None:
        numbered = NUMBERED.match(title)
        if numbered:
            self.sections.append(Section(numbered.group(1), numbered.group(2), level, len(self.body)))
        self.body.extend(framed([title], heavy=level == 1))
        self.body.append("")

    @staticmethod
    def cells(line: str) -> list[str]:
        cells = []
        current = []
        escaped = False
        code = False
        for character in line.strip().strip("|"):
            if escaped:
                current.extend(["\\", character]); escaped = False
            elif character == "\\":
                escaped = True
            elif character == "`":
                code = not code; current.append(character)
            elif character == "|" and not code:
                cells.append("".join(current).strip()); current = []
            else:
                current.append(character)
        if escaped:
            current.append("\\")
        cells.append("".join(current).strip())
        return cells

    def table(self, lines: list[str], origin: Path, definitions: dict[str, str]) -> None:
        headers = [self.inline(cell, origin, definitions) for cell in self.cells(lines[0])]
        rows = [[self.inline(cell, origin, definitions) for cell in self.cells(line)] for line in lines[2:]]
        columns = len(headers)
        if any(len(row) != columns for row in rows):
            raise ValueError(f"Malformed Markdown table in {origin.relative_to(ROOT)}")
        if columns > 3:
            # Field blocks retain every header/cell without microscopic columns.
            for row in rows:
                for index, (header, value) in enumerate(zip(headers, row)):
                    prefix = "" if index == 0 else "  "
                    self.body.extend(wrap(f"{header}: {value}", initial=prefix, following=prefix + "  "))
                self.body.append("")
            return
        widths = {1: [76], 2: [25, 48], 3: [25, 33, 12]}[columns]
        # Very long identifiers fit better in field blocks than broken cells.
        if any(any(len(word) > width for word in cell.split()) for row in [headers, *rows] for cell, width in zip(row, widths)):
            for row in rows:
                for index, (header, value) in enumerate(zip(headers, row)):
                    self.body.extend(wrap(f"{header}: {value}", initial="" if index == 0 else "  ", following="    "))
                self.body.append("")
            return
        border = "+" + "+".join("-" * (width + 2) for width in widths) + "+"
        self.body.append(border)
        for row in [headers, *rows]:
            pieces = [wrap(cell, width=width) for cell, width in zip(row, widths)]
            for number in range(max(map(len, pieces))):
                self.body.append("| " + " | ".join((cell[number] if number < len(cell) else "").ljust(width) for cell, width in zip(pieces, widths)) + " |")
            self.body.append(border)
        self.body.append("")

    def page(self, origin: Path) -> None:
        content = self.contents[origin]
        if origin == ROOT / "README.md":
            # Its original main artwork already leads the compiled edition.
            content = re.sub(r"<!-- banner:start -->.*?<!-- banner:end -->", "", content, flags=re.DOTALL)
        content = re.sub(r"<!--.*?-->", "", content, flags=re.DOTALL)
        definitions = {}
        for line in content.splitlines():
            if hit := REFERENCE.match(line):
                definitions[hit.group(1).casefold()] = hit.group(2) or hit.group(3)
        lines = content.splitlines()
        index = 0
        while index < len(lines):
            line = lines[index]
            if not line.strip() or REFERENCE.match(line) or re.fullmatch(r'\s*<a\s+(?:id|name)=[^>]+>\s*</a>\s*', line):
                if self.body and self.body[-1] != "":
                    self.body.append("")
                index += 1; continue
            if fence := FENCE.match(line):
                marker = fence.group(1)[0]
                index += 1
                while index < len(lines) and not (FENCE.match(lines[index]) and FENCE.match(lines[index]).group(1)[0] == marker):
                    self.body.append(readable_text(lines[index]))
                    index += 1
                if index == len(lines):
                    raise ValueError(f"Unclosed code fence in {origin.relative_to(ROOT)}")
                self.body.append(""); index += 1; continue
            if heading := HEADING.match(line):
                self.heading(self.inline(heading.group(2), origin, definitions), len(heading.group(1)))
                index += 1; continue
            if line.lstrip().startswith("|") and index + 1 < len(lines) and re.fullmatch(r"\s*\|?\s*:?-{3,}.*", lines[index + 1]):
                end = index + 2
                while end < len(lines) and lines[end].lstrip().startswith("|"):
                    end += 1
                self.table(lines[index:end], origin, definitions); index = end; continue
            if re.fullmatch(r"\s*(?:---+|___+|\*\*\*+)\s*", line):
                self.body.extend(["-" * WIDTH, ""]); index += 1; continue
            if item := LIST.match(line):
                indent, marker, text = item.groups()
                prefix = " " * len(indent) + ("-" if marker in "-+*" else marker) + " "
                self.body.extend(wrap(self.inline(text, origin, definitions), initial=prefix, following=" " * len(prefix)))
                index += 1; continue
            if line.lstrip().startswith(">"):
                self.body.extend(wrap(self.inline(line.lstrip()[1:].strip(), origin, definitions), initial="> "))
                index += 1; continue
            paragraph = [line.strip()]
            index += 1
            while index < len(lines):
                following = lines[index]
                if not following.strip() or HEADING.match(following) or FENCE.match(following) or LIST.match(following) or REFERENCE.match(following) or following.lstrip().startswith(("|", ">", "<a ")):
                    break
                paragraph.append(following.strip()); index += 1
            rendered = self.inline(" ".join(paragraph), origin, definitions)
            if rendered.strip():
                self.body.extend(wrap(rendered)); self.body.append("")
        if self.body and self.body[-1] != "":
            self.body.append("")

    def append_references(self) -> None:
        self.heading("[99900] Reference index for this text edition", 1)
        self.body.extend(wrap("R references identify external URLs. F references identify repository files or excluded navigation/research resources. URLs are preserved intact even when a line exceeds 80 columns."))
        self.body.append("")
        self.heading("[99901] External source and resource URLs", 2)
        for url, (identifier, label) in self.external.items():
            self.body.extend(wrap(f"[{identifier}] {readable_text(label)}"))
            self.body.extend([url, ""])
        self.heading("[99902] Local resource references", 2)
        for resource, identifier in self.local.items():
            self.body.extend(wrap(f"[{identifier}] {resource}")); self.body.append("")
        self.heading("[99903] Included canonical pages", 2)
        for path in self.paths:
            self.body.extend(wrap(path.relative_to(ROOT).as_posix(), initial="- ", following="  "))
        self.body.extend(["", "End of the compiled text edition."])

    def compile(self) -> str:
        for path in self.paths:
            self.page(path)
        self.append_references()
        identifiers = [section.identifier for section in self.sections]
        if len(set(identifiers)) != len(identifiers):
            raise ValueError("Duplicate searchable section identifier in text edition")
        if "99904" in identifiers:
            raise ValueError("Section 99904 is reserved for the text edition's complete contents")

        # Keep detailed navigation available without placing every subsection
        # before the first prose. This block has a fixed number of wrapped lines,
        # so both indexes can use final positions without a convergence loop.
        references = next(section for section in self.sections if section.identifier == "99900")
        insert_at = references.body_line
        complete = Section("99904", "Complete numerical contents", 1, insert_at)
        self.sections.insert(self.sections.index(references), complete)

        def entries(sections: list[Section], flat: bool = False) -> list[tuple[Section, list[str]]]:
            result = []
            for section in sections:
                indent = "  " if flat else "  " * min(section.level - 1, 2)
                label = f"{indent}[{section.identifier}] {section.title}"
                result.append((section, wrap(label, following=indent + "  ", width=WIDTH - 12)))
            return result

        full_entries = entries(self.sections)
        full_title = [*framed(["[99904] Complete numerical contents"], heavy=True), ""]
        inserted_count = len(full_title) + sum(len(parts) for _, parts in full_entries) + 2
        for section in self.sections:
            if section is not complete and section.body_line >= insert_at:
                section.body_line += inserted_count

        by_id = {section.identifier: section for section in self.sections}
        chapter_ids = [f"{number:02d}00" for number in range(1, 17)]
        model_ids = [str(model["id"]) for model in read_models()]
        community_ids = [self.page_ids[path] for path in self.paths
                         if path.parent == ROOT / "Resources/Community"]
        groups = [("CHAPTERS", chapter_ids), ("ACTUAL MODELS", model_ids),
                  ("COMMUNITY PAGES", community_ids),
                  ("COMPLETE INDEX AND REFERENCES", ["99904", "99900"])]
        quick_entries = [(title, entries([by_id[identifier] for identifier in selected], flat=True))
                         for title, selected in groups]
        art = (ROOT / "Assets/ASCII/main.txt").read_text(encoding="utf-8").splitlines()
        prefix = [*art, "", *framed([
            "CHIMERA EZ-FLASH GUIDE - PLAIN TEXT EDITION",
            "Compiled by: ChimeraGaming",
            f"Documentation review: {REVIEWED}",
            f"Actual models: {len(read_models())}; canonical pages: {len(self.paths)}",
            "Research gaps remain. No hardware testing is claimed.",
            "Search bracketed section numbers with Ctrl+F.",
            "Index line references point to the numbered title inside each box.",
        ]), "", *framed(["QUICK INDEX"], heavy=True), ""]
        quick_count = sum(3 + sum(len(parts) for _, parts in items)
                          for _, items in quick_entries)
        offset = len(prefix) + quick_count + 2

        def render_index(items: list[tuple[Section, list[str]]]) -> list[str]:
            result = []
            for section, parts in items:
                result.extend(parts[:-1])
                last = parts[-1]
                suffix = f"L{offset + section.body_line + 2:07d}"
                dots = "." * max(2, WIDTH - len(last) - len(suffix) - 2)
                result.append(f"{last} {dots} {suffix}")
            return result

        quick = []
        for title, items in quick_entries:
            quick.extend([title, "", *render_index(items), ""])
        self.body[insert_at:insert_at] = [*full_title, *render_index(full_entries), "", ""]
        lines = [*prefix, *quick, "", "=" * WIDTH, *self.body]
        output = "\n".join(lines).rstrip() + "\n"
        if any(not url.isascii() for url in self.external):
            # Source URLs retain their encoded characters verbatim.
            raise ValueError("Non-ASCII source URL must be percent-encoded in canonical Markdown")
        return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the existing export without changing files")
    args = parser.parse_args()
    compiler = Compiler(source_paths())
    text = compiler.compile()
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != text:
            print("Plain-text export is stale. Run python scripts/build_plain_text.py")
            return 1
    else:
        OUTPUT.write_text(text, encoding="utf-8")
    lines = text.splitlines()
    long_lines = sum(len(line) > WIDTH for line in lines)
    print(f"{'Checked' if args.check else 'Wrote'} {OUTPUT.relative_to(ROOT)}: {len(compiler.paths)} canonical pages, {len(read_models())} models, {len(compiler.sections)} sections, {len(lines)} lines.")
    print(f"External URLs: {len(compiler.external)}; local references: {len(compiler.local)}; lines over 80 columns (intact URLs/code): {long_lines}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
