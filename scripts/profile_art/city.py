import json
import math
from dataclasses import dataclass
from functools import cache

from .lettering import DATA, number

SPINE = ("beta", "delta", "sigma", "alpha", "tau", "epsilon", "mu", "zeta", "eta", "theta", "iota", "kappa", "lambda")


@dataclass(frozen=True)
class Palette:
    name: str
    sky: tuple
    star: str
    dust: str
    thread: str
    antares: str
    moon: str
    crater: str
    moonlight: str
    moonlight_opacity: float
    far: tuple
    far_window: str
    letter: tuple
    letter_off: str
    letter_side: str
    letter_edge: str
    pane: str
    strip: str
    strip_side: str
    strip_text: str
    strut: str
    window: str
    line: str
    text: str
    muted: str
    page: str


NIGHT = Palette(
    name="night",
    sky=((0, "#0a0f26"), (0.36, "#1b1a47"), (0.64, "#472459"), (0.84, "#a23c50"), (1, "#ef8450")),
    star="#fff3dc", dust="#fff3dc", thread="#9a97d0", antares="#ff5a4d",
    moon="#fff0d6", crater="#f0d9b6", moonlight="#ffd9a0", moonlight_opacity=0.5,
    far=("#33204f", "#24193f"), far_window="#e39a60",
    letter=("#fff8ea", "#ffd48f"), letter_off="#8a6f7a", letter_side="#c2412f", letter_edge="#120a20", pane="#ffc062",
    strip="#d62833", strip_side="#8f1626", strip_text="#fff3df", strut="#140d26",
    window="#ffc062", line="#ffffff", text="#f0f6fc", muted="#9198a1", page="#0d1117",
)

DAWN = Palette(
    name="dawn",
    sky=((0, "#d8e6f6"), (0.36, "#f1e4ee"), (0.64, "#ffdccb"), (0.84, "#ffc09a"), (1, "#ff9f74")),
    star="#7c4a63", dust="#ffffff", thread="#b0788d", antares="#e0312f",
    moon="#fffaf0", crater="#ffe9cf", moonlight="#fff1d8", moonlight_opacity=0.95,
    far=("#efb3a2", "#e29a8f"), far_window="#fff0dc",
    letter=("#ea3d42", "#c81f31"), letter_off="#c81f31", letter_side="#64121f", letter_edge="#3a0f1c", pane="#ffe2a8",
    strip="#2c1531", strip_side="#160a19", strip_text="#fff3df", strut="#6a2a3a",
    window="#f2a35e", line="#7a2f3c", text="#1f2328", muted="#59636e", page="#ffffff",
)

THEMES = (NIGHT, DAWN)


def gradient(name, stops, bottom, top=0):
    drawn = "".join(f'<stop offset="{offset}" stop-color="{color}"/>' for offset, color in stops)
    return f'<linearGradient id="{name}" x1="0" y1="{top}" x2="0" y2="{bottom}" gradientUnits="userSpaceOnUse">{drawn}</linearGradient>'


def skyline(random, left, right, highest, lowest, base, widths):
    drawn, x = f"M{left} {base}", left
    while x < right:
        x = min(x + random.randint(*widths), right)
        drawn += f"V{random.randint(highest, lowest)}H{x}"
    return f"{drawn}V{base}Z"


def taipei101(x, base, scale, fill):
    half = [(-13, 0), (-13, -34), (-10, -46)]
    y = -46
    for tier in range(8):
        half += [(-(9.5 - tier * 0.35), y), (-(12.2 - tier * 0.45), y - 13)]
        y -= 13
    half += [(-7, y), (-7, y - 8), (-4, y - 8), (-4, y - 18), (-1.2, y - 18), (-0.8, y - 48)]
    points = half + [(-px, py) for px, py in reversed(half)]
    return f'<path d="M{"L".join(f"{number(x + px * scale)} {number(base + py * scale)}" for px, py in points)}Z" fill="{fill}"/>'


@cache
def catalogue():
    return json.loads((DATA / "scorpius.json").read_text(encoding="utf-8"))


def scorpius(center_x, center_y, width, rotation):
    ra0, dec0, turn = math.radians(252), math.radians(-32.5), math.radians(rotation)

    def project(ra, dec):
        a, d = math.radians(ra), math.radians(dec)
        depth = math.sin(dec0) * math.sin(d) + math.cos(dec0) * math.cos(d) * math.cos(a - ra0)
        x = -math.cos(d) * math.sin(a - ra0) / depth
        y = -(math.cos(dec0) * math.sin(d) - math.sin(dec0) * math.cos(d) * math.cos(a - ra0)) / depth
        return x * math.cos(turn) - y * math.sin(turn), x * math.sin(turn) + y * math.cos(turn)

    raw = {name: project(star["ra"], star["dec"]) for name, star in catalogue()["stars"].items()}
    xs, ys = [p[0] for p in raw.values()], [p[1] for p in raw.values()]
    scale = width / (max(xs) - min(xs))
    middle = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2

    def place(point):
        return center_x + (point[0] - middle[0]) * scale, center_y + (point[1] - middle[1]) * scale

    stars = {name: place(point) for name, point in raw.items()}
    field = [(*place(project(ra, dec)), magnitude) for ra, dec, magnitude in catalogue()["field"]]
    return stars, field


def constellation(palette, center_x, center_y, width, rotation, size=1):
    stars, field = scorpius(center_x, center_y, width, rotation)
    spine = "L".join(f"{number(stars[name][0])} {number(stars[name][1])}" for name in SPINE)
    claw = "L".join(f"{number(stars[name][0])} {number(stars[name][1])}" for name in ("delta", "pi"))
    drawn = f'<g fill="none" stroke="{palette.thread}" stroke-width="{number(2 * size)}" stroke-linejoin="round"><path class="thread" pathLength="1" d="M{spine}"/><path class="thread" pathLength="1" d="M{claw}"/></g>'
    for index, (name, (x, y)) in enumerate(stars.items()):
        magnitude = catalogue()["stars"][name]["mag"]
        if name == "alpha":
            drawn += f'<circle class="antares" cx="{number(x)}" cy="{number(y)}" r="{number(15 * size)}" fill="{palette.antares}" opacity=".3"/><circle cx="{number(x)}" cy="{number(y)}" r="{number(7 * size)}" fill="{palette.antares}"/>'
        else:
            radius = max(2.6, 7.2 - magnitude * 1.25) * size
            drawn += f'<circle class="twinkle w{index % 3}" cx="{number(x)}" cy="{number(y)}" r="{number(radius)}" fill="{palette.star}"/>'
    return drawn, stars, field


CONSTELLATION_CSS = (
    ".thread{stroke-dasharray:1;animation:thread 3.2s .3s cubic-bezier(.6,0,.3,1) both}@keyframes thread{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
    ".twinkle{animation:twinkle 4s ease-in-out infinite}.w1{animation-delay:-1.3s;animation-duration:5.2s}.w2{animation-delay:-2.6s;animation-duration:6.4s}"
    "@keyframes twinkle{0%,100%{opacity:1}50%{opacity:.25}}"
    ".antares{animation:antares 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"
    "@keyframes antares{0%,100%{transform:scale(1);opacity:.22}50%{transform:scale(1.4);opacity:.42}}"
)


def moon(palette, x, y, radius):
    ratio = 1 / 1.95
    stops = ((0, 1), (0.12, 0.72), (0.28, 0.44), (0.5, 0.2), (0.75, 0.06), (1, 0))
    glow = "".join(
        f'<stop offset="{ratio + (1 - ratio) * step:.3f}" stop-color="{palette.moonlight}" stop-opacity="{palette.moonlight_opacity * strength:.3f}"/>'
        for step, strength in stops
    )
    k = radius / 150
    craters = ((-76, -80, 26), (72, -102, 15), (110, 40, 34), (-104, 36, 17), (-4, 136, 30), (-28, -128, 10))
    pits = "".join(f'<circle cx="{number(x + dx * k)}" cy="{number(y + dy * k)}" r="{number(r * k)}"/>' for dx, dy, r in craters)
    defs = f'<radialGradient id="moonlight">{glow}</radialGradient><clipPath id="disc"><circle cx="{x}" cy="{y}" r="{radius}"/></clipPath>'
    drawn = f'<circle cx="{x}" cy="{y}" r="{number(radius / ratio)}" fill="url(#moonlight)"/><circle cx="{x}" cy="{y}" r="{radius}" fill="{palette.moon}"/><g clip-path="url(#disc)" fill="{palette.crater}">{pits}</g>'
    return defs, drawn
