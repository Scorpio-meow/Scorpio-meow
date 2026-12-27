from base64 import b64encode
from dataclasses import dataclass

from .city import gradient
from .lettering import Lettering
from .mascot import HALO, INK, STILL, rig_css, standing
from .signs import LOOK

WIDTH, HEIGHT = 840, 676
PICTURE = (20, 144, 800, 500)


@dataclass(frozen=True)
class Shop:
    name: str
    tagline: str
    face: tuple
    side: str
    text: str


SHOPS = {
    "askmiao": Shop("AskMiao", "企業知識庫對話系統", ("#e03a40", "#c01c2a"), "#861523", "#fff6e6"),
    "listenmiao": Shop("ListenMiao", "在本機把錄音、影片轉成文字", ("#138f84", "#0a6c65"), "#064a46", "#f2fffb"),
    "threadkeep": Shop("Threadkeep", "把 Threads 貼文存進瀏覽器", ("#ffcb52", "#f2a81d"), "#9a5f0a", "#2b1606"),
    "drillmiao": Shop("DrillMiao", "線上練習與模擬考", ("#25905a", "#146a3f"), "#0b4427", "#f4fff6"),
}
COUNTER = ("CallMiao", ("#3576ea", "#1c50c8"), "#12307f", "#f3f8ff")
WALL = {"night": ("#ffe09a", "#ff9a4c", "#8a3d2a"), "dawn": ("#e3eefa", "#ffe9d2", "#d9a184")}


def signboard(width, name, tagline, side, text, ink, size=31):
    return (
        f'<rect x="14" y="14" width="{width - 28}" height="102" rx="14" fill="{side}"/><rect x="14" y="6" width="{width - 28}" height="102" rx="14" fill="url(#face)"/>'
        f'<rect x="23" y="15" width="{width - 46}" height="84" rx="8" fill="none" stroke="{text}" stroke-opacity=".55" stroke-width="2.5"/>'
        + ink.write(name, 46, 78, 58, 900, text)
        + ink.write(tagline, width - 44, 73, size, 700, text, "end")
    )


def embedded(picture, x, y, width, height, radius, name):
    data = b64encode(picture).decode()
    return (
        f'<clipPath id="{name}"><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}"/></clipPath>'
        f'<image x="{x}" y="{y}" width="{width}" height="{height}" clip-path="url(#{name})" preserveAspectRatio="xMidYMid slice" href="data:image/webp;base64,{data}"/>'
    )


def television(picture, x, y, width, height):
    mount = f'<path d="M{x + width * 0.3} 100V{y}M{x + width * 0.7} 100V{y}" stroke="{INK}" stroke-width="9"/>'
    return f'{mount}<rect x="{x - 12}" y="{y - 12}" width="{width + 24}" height="{height + 24}" rx="12" fill="{INK}"/>{embedded(picture, x, y, width, height, 3, "tv")}'


def kiosk(picture, x, y, width, height, floor):
    middle = x + width / 2
    return (
        f'<path d="M{middle - 34} {y + height}h68l10 {floor - y - height - 14}h-88z" fill="#c9cfdd" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
        f'<rect x="{middle - 96}" y="{floor - 20}" width="192" height="20" rx="8" fill="#9aa3b8" stroke="{INK}" stroke-width="7"/>'
        f'<rect x="{x - 13}" y="{y - 13}" width="{width + 26}" height="{height + 26}" rx="18" fill="#f2f4fa" stroke="{INK}" stroke-width="7"/>{embedded(picture, x, y, width, height, 6, "kiosk")}'
    )


def phone(picture, x, y, width, height, tilt):
    middle = f"{x + width / 2} {y + height / 2}"
    return (
        f'<g transform="rotate({tilt} {middle})"><rect x="{x - 10}" y="{y - 14}" width="{width + 20}" height="{height + 28}" rx="26" fill="{INK}"/>'
        f'{embedded(picture, x, y, width, height, 16, "phone")}</g>'
    )


def counter(palette, wide, pictures):
    name, face, side, text = COUNTER
    look, ink = LOOK[palette.name], Lettering()
    width, height = (1680, 616) if wide else (WIDTH, HEIGHT)
    left, top, right, floor = 20, 144, width - 20, height - 32
    light, warm, ground = WALL[palette.name]
    defs = gradient("face", ((0, face[0]), (1, face[1])), 108, 8) + gradient("wall", ((0, light), (1, warm)), floor, top) + HALO
    defs += f'<clipPath id="room"><rect x="{left}" y="{top}" width="{right - left}" height="{floor - top}" rx="4"/></clipPath>'
    if wide:
        tagline = "取號機、大廳看板、手機進度，一台伺服器就夠"
        room = television(pictures["lobby"], 66, 186, 608, 342) + kiosk(pictures["kiosk"], 778, 172, 248, 310, floor - 8) + phone(pictures["ticket"], 1098, 184, 188, 337, -4)
        cat = f'<g transform="translate(1496 {floor - 8}) scale(.72) translate(-275 -484)">{standing("open")}</g>'
    else:
        tagline = "取號叫號，自己架一套"
        room = television(pictures["lobby"], 56, 188, 480, 270) + phone(pictures["ticket"], 572, 184, 208, 373, 4)
        cat = f'<g transform="translate(292 {floor - 6}) scale(-.36 .36) translate(-275 -484)">{standing("open")}</g>'
    brackets = "".join(f'<path d="M{x} 104v40" stroke="{look["frame"]}" stroke-width="14"/>' for x in (150, width - 150))
    window = (
        f'<rect x="{left - 14}" y="{top - 14}" width="{right - left + 28}" height="{floor - top + 28}" rx="12" fill="{look["frame"]}"/>'
        f'<g clip-path="url(#room)"><rect x="{left}" y="{top}" width="{right - left}" height="{floor - top}" fill="url(#wall)"/><rect x="{left}" y="{floor - 26}" width="{right - left}" height="26" fill="{ground}"/>{room}{cat}</g>'
        f'<rect y="{floor + 8}" width="{width}" height="20" rx="5" fill="{look["sill"]}"/>'
    )
    sign = signboard(width, name, tagline, side, text, ink)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width // 2}" height="{height // 2}">'
        f"<defs>{defs}{ink.defs()}</defs><style>{rig_css()}{STILL}</style>{brackets}{window}{sign}</svg>"
    )


def draw(palette, key, screenshot):
    shop, look, ink = SHOPS[key], LOOK[palette.name], Lettering()
    x, y, width, height = PICTURE
    picture = b64encode(screenshot).decode()
    defs = gradient("face", ((0, shop.face[0]), (1, shop.face[1])), 108, 8)
    defs += f'<clipPath id="pane"><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="4"/></clipPath>'
    brackets = f'<path d="M150 104v40M690 104v40" stroke="{look["frame"]}" stroke-width="14"/>'
    sign = signboard(WIDTH, shop.name, shop.tagline, shop.side, shop.text, ink)
    window = (
        f'<rect x="{x - 14}" y="{y - 14}" width="{width + 28}" height="{height + 28}" rx="12" fill="{look["frame"]}"/>'
        f'<image x="{x}" y="{y}" width="{width}" height="{height}" clip-path="url(#pane)" preserveAspectRatio="xMidYMid slice" href="data:image/webp;base64,{picture}"/>'
        f'<rect y="{y + height + 8}" width="{WIDTH}" height="20" rx="5" fill="{look["sill"]}"/>'
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH // 2}" height="{HEIGHT // 2}">'
        f"<defs>{defs}{ink.defs()}</defs>{brackets}{window}{sign}</svg>"
    )
