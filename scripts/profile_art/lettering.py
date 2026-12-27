import json
import sys
from functools import cache
from pathlib import Path

DATA = Path(__file__).parent / "data"


@cache
def glyphs():
    return json.loads((DATA / "glyphs.json").read_text(encoding="utf-8"))


def glyph(char, weight):
    found = glyphs()[str(weight)].get(char)
    if not found:
        sys.exit(f"missing glyph: {char} (weight {weight}); add it to LETTERS in scripts/build_glyphs.py, then run that script")
    return found


def number(value):
    return f"{value:.1f}".rstrip("0").rstrip(".")


def measure(text, size, weight, tracking=0):
    return sum(glyph(char, weight)[0] for char in text) * size / 1000 + tracking * (len(text) - 1)


class Lettering:
    def __init__(self):
        self.used = {}

    def reference(self, char, weight):
        name = f"g{weight // 100}{ord(char):x}"
        self.used[name] = glyph(char, weight)[1]
        return name

    def write(self, text, x, y, size, weight, fill, anchor="start", tracking=0):
        width = measure(text, size, weight, tracking)
        left = x - {"start": 0, "middle": width / 2, "end": width}[anchor]
        scale = size / 1000
        pieces, cursor = [], 0
        for char in text:
            advance, outline = glyph(char, weight)
            if outline:
                pieces.append(f'<use href="#{self.reference(char, weight)}" x="{cursor:.0f}"/>')
            cursor += advance + tracking / scale
        return f'<g transform="translate({number(left)} {number(y)}) scale({scale:.4f})" fill="{fill}">{"".join(pieces)}</g>'

    def defs(self):
        return "".join(f'<path id="{name}" d="{outline}"/>' for name, outline in self.used.items())
