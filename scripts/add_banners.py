"""Add original, compact text-art title cards to the guide and model pages.

Run after build_reference.py if that script has regenerated the main README.
No fonts, pictures, game-logo artwork, or web services are used.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "Assets" / "ASCII"
WIDTH = 64
INNER = WIDTH - 4
START = "<!-- banner:start -->"
END = "<!-- banner:end -->"
START_PATTERN = r"<!--\s*banner\s*:\s*start\s*-->"
END_PATTERN = r"<!--\s*banner\s*:\s*end\s*-->"
REVIEWED = "2026-12-30"

# Hand-drawn conventional outline capitals. Exclamation marks below stand
# for backslashes so each letter's strokes remain easy to inspect in source.
GLYPHS = {
    "A": ["    _    ", "   / !   ", "  / _ !  ", " / ___ ! ", "/_/   !_!"],
    "B": [" ____  ", "| __ ) ", "|  _ ! ", "| |_) |", "|____/ "],
    "C": ["  ____ ", " / ___|", "| |    ", "| |___ ", " !____|"],
    "D": [" ____  ", "|  _ ! ", "| | | |", "| |_| |", "|____/ "],
    "E": [" ____ ", "| ___|", "| |_  ", "| |__ ", "|____|"],
    "F": [" ____ ", "| ___|", "| |_  ", "|  _| ", "|_|   "],
    "G": ["  ____ ", " / ___|", "| |  _ ", "| |_| |", " !____|"],
    "H": [" _   _ ", "| | | |", "| |_| |", "|  _  |", "|_| |_|"],
    "I": [" ___ ", "|_ _|", " | | ", " | | ", "|___|"],
    "J": ["     _ ", "    | |", " _  | |", "| |_| |", " !___/ "],
    "K": [" _  __ ", "| |/ / ", "| ' /  ", "| . !  ", "|_|!_! "],
    "L": [" _    ", "| |   ", "| |   ", "| |__ ", "|____|"],
    "M": [" __  __ ", "|  !/  |", "| |!/| |", "| |  | |", "|_|  |_|"],
    "N": [" _   _ ", "| ! | |", "|  !| |", "| |!  |", "|_| !_|"],
    "O": ["  ___  ", " / _ ! ", "| | | |", "| |_| |", " !___/ "],
    "P": [" ____  ", "|  _ ! ", "| |_) |", "|  __/ ", "|_|    "],
    "Q": ["  ___  ", " / _ ! ", "| | | |", "| |_| |", " !__!_!"],
    "R": [" ____  ", "|  _ ! ", "| |_) |", "|  _ < ", "|_| !_!"],
    "S": [" ____  ", "/ ___| ", "!___ ! ", " ___) |", "|____/ "],
    "T": [" _____ ", "|_   _|", "  | |  ", "  | |  ", "  |_|  "],
    "U": [" _   _ ", "| | | |", "| | | |", "| |_| |", " !___/ "],
    "V": ["__     __", "! !   / /", " ! ! / / ", "  ! V /  ", "   !_!   "],
    "W": ["__        __", "! !      / /", " ! ! /! / / ", "  ! V  V /  ", "   !_/!_/   "],
    "X": ["__  __", "! !/ /", " >  < ", "/ /! !", "/_/!_!"],
    "Y": ["__   __", "! ! / /", " ! V / ", "  | |  ", "  |_|  "],
    "Z": [" _____", "|__  /", "  / / ", " / /_ ", "/____|"],
    "1": [" _ ", "/ |", "| |", "| |", "|_|"],
    "3": [" _____ ", "|___ / ", "  |_ ! ", " ___) |", "|____/ "],
    "-": ["     ", "     ", " ___ ", "|___|", "     "],
    " ": ["   ", "   ", "   ", "   ", "   "],
}

# Full product names remain in ordinary type directly below the large word.
TITLES = {
    20100: "I", 20200: "II", 20300: "III", 20400: "IV",
    20500: "REFORM", 20600: "OMEGA", 20700: "OMEGA DE",
    20800: "AIR", 20900: "OMEGA B", 21000: "JUNIOR",
    21100: "PARALLEL", 21200: "3-IN-1", 21300: "V",
    21400: "V PLUS", 21500: "VI", 22000: "IV LITE",
    22100: "COMPACT", 22200: "DELUXE", 22300: "REDUX",
}

def lettering(label: str) -> list[str]:
    glyphs = []
    for letter in label:
        rows = [row.replace("!", chr(92)) for row in GLYPHS[letter]]
        if len(rows) != 5:
            raise ValueError("Each outlined letter must have five rows")
        glyph_width = max(map(len, rows))
        glyphs.append([row.ljust(glyph_width) for row in rows])
    return [" ".join(glyph[row] for glyph in glyphs) for row in range(5)]


def box(lines: list[str]) -> str:
    width = max(WIDTH, max(map(len, lines)) + 4)
    if width > 76:
        raise ValueError("Banner exceeds the 76-column limit")
    # Even widths make narrow wordmarks easier to center consistently.
    width += width % 2
    inner = width - 4
    border = "+" + "-" * (width - 2) + "+"
    art = "\n".join([border, *("| " + line.center(inner) + " |" for line in lines), border])
    if not art.isascii() or any(len(line) != width for line in art.splitlines()):
        raise ValueError("Banners must be ASCII with aligned borders")
    return art + "\n"


def main_art() -> str:
    return box([
        "C H I M E R A G A M I N G",
        "",
        *lettering("EZ-FLASH"),
        "",
        "C A R T R I D G E   F I E L D   G U I D E",
        "Compiled by ChimeraGaming",
        f"Documentary review: {REVIEWED}",
    ])


def device_art(model: dict) -> str:
    return box([
        "E Z - F L A S H",
        "",
        *lettering(TITLES[model["id"]]),
        "",
        model["name"].upper(),
        f"MODEL REFERENCE [{model['id']}]",
    ])


def insert_banner(text: str, art: str) -> str:
    if len(re.findall(START_PATTERN, text)) != len(re.findall(END_PATTERN, text)):
        raise ValueError("Unpaired banner markers")
    text = re.sub(
        rf"\n*{START_PATTERN}.*?{END_PATTERN}\n*",
        "\n\n",
        text,
        flags=re.DOTALL,
    )
    heading = re.search(r"^# .+$", text, flags=re.MULTILINE)
    if not heading:
        raise ValueError("A plain-text level-one title is required")
    block = f"{START}\n```text\n{art}```\n{END}"
    return text[:heading.end()] + "\n\n" + block + "\n\n" + text[heading.end():].lstrip("\n")


def model_records() -> list[dict]:
    models = []
    for family in ("legacy", "modern", "ds_gb", "additional"):
        models.extend(json.loads((ROOT / "Resources" / "Data" / f"{family}.json").read_text(encoding="utf-8")))
    identifiers = [model["id"] for model in models]
    if len(set(identifiers)) != len(identifiers):
        raise ValueError("Model IDs must be unique")
    if set(identifiers) != set(TITLES):
        raise ValueError("Update TITLES when adding or removing an actual model")
    return models


def run(check: bool = False) -> int:
    jobs = [(ROOT / "README.md", ART / "main.txt", main_art())]
    for model in model_records():
        path = (ROOT / model["path"]).resolve()
        if not path.is_relative_to(ROOT / "Models") or "Kernel_Updates" in path.parts:
            raise ValueError(f"Unexpected model target: {model['path']}")
        jobs.append((path, ART / f"{model['id']}.txt", device_art(model)))
    stale = []
    for page, original, art in jobs:
        text = page.read_text(encoding="utf-8")
        rendered = insert_banner(text, art)
        if text != rendered:
            stale.append(page.relative_to(ROOT).as_posix())
            if not check:
                page.write_text(rendered, encoding="utf-8")
        if not original.exists() or original.read_text(encoding="utf-8") != art:
            stale.append(original.relative_to(ROOT).as_posix())
            if not check:
                original.parent.mkdir(parents=True, exist_ok=True)
                original.write_text(art, encoding="utf-8")
    if check and stale:
        print("Run python scripts/add_banners.py to refresh:")
        print("\n".join(stale))
        return 1
    rows = [len(art.splitlines()) for _, _, art in jobs]
    widths = [len(art.splitlines()[0]) for _, _, art in jobs]
    print(f"{'Checked' if check else 'Wrote'} {len(jobs)} outlined banners: {min(widths)}-{max(widths)} columns, {min(rows)}-{max(rows)} rows; {len(jobs)-1} model titles.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check generated banners without writing files")
    raise SystemExit(run(parser.parse_args().check))
