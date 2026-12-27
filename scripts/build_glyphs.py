import json
import os
import sys
from pathlib import Path

from fontTools import subset
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

TARGET = Path(__file__).resolve().parent / "profile_art" / "data" / "glyphs.json"
LETTERS = {
    900: "天蠍喵喵Scorpio-meow0123456789FZ, AskMiaoListenMiaoThreadkeepDrillMiaoCallMiao近個月次貢獻液體解鎖星塵迷宮量子猜拳猜數字謝謝光臨",
    700: "自架 AI 工具與 Agent Skills0123456789月少多企業知識庫對話系統在本機把錄音、影片轉成文字"
    "把 Threads 貼文存進瀏覽器線上練習與模擬考取號機、大廳看板、手機進度，一台伺服器就夠取號叫號，自己架一套",
}


def outlines(path, text, weight):
    options = subset.Options(layout_features=[], name_IDs=[], hinting=False)
    font = TTFont(path, lazy=True)
    subsetter = subset.Subsetter(options)
    subsetter.populate(text=text)
    subsetter.subset(font)
    font = instancer.instantiateVariableFont(font, {"wght": weight})
    shapes, names, scale = font.getGlyphSet(), font.getBestCmap(), 1000 / font["head"].unitsPerEm
    drawn = {}
    for char in dict.fromkeys(text):
        shape = shapes[names[ord(char)]]
        pen = SVGPathPen(shapes, ntos=lambda value: str(round(value)))
        shape.draw(TransformPen(pen, (scale, 0, 0, -scale, 0, 0)))
        drawn[char] = [round(shape.width * scale, 1), pen.getCommands()]
    return drawn


def main():
    path = os.environ.get("FONT_PATH")
    if not path:
        sys.exit("missing environment variable: FONT_PATH")
    drawn = {str(weight): outlines(path, text, weight) for weight, text in LETTERS.items()}
    TARGET.write_text(json.dumps(drawn, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
