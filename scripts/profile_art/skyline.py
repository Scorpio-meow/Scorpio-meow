import math
from dataclasses import dataclass
from datetime import date, timedelta
from random import Random

from .city import gradient, skyline, taipei101
from .lettering import Lettering, number
from .mascot import STILL, gait_css, moving, rig_css

LEVELS = (1, 5, 10, 20)
FLOOR_UNITS = (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000)
MOST_FLOORS = 14
CAT_FEET = (275, 484)


@dataclass(frozen=True)
class Street:
    sky: tuple
    far: tuple
    walls: tuple
    roof: str
    fixture: str
    edge: str
    dark_window: str
    windows: tuple
    today: str
    floor: str
    star: str
    title: str
    aura: float


STREETS = {
    "night": Street(
        sky=((0, "#0a0f26"), (0.34, "#231c50"), (0.58, "#5a2a60"), (0.78, "#b0444f"), (1, "#f08a52")),
        far=("#3f2350", "#2d1b43"), walls=("#1b1e40", "#212550", "#171a37"), roof="#0f1126", fixture="#121429", edge="#3b4178",
        dark_window="#2c315f", windows=("#7d4a2f", "#c07a2c", "#ffb83f", "#fff3c4"), today="#ffffff", floor="#ffffff",
        star="#fff3dc", title="#fff3df", aura=0.5,
    ),
    "dawn": Street(
        sky=((0, "#d8e6f6"), (0.34, "#efe6f0"), (0.58, "#ffdfcf"), (0.78, "#ffc49f"), (1, "#ffa678")),
        far=("#f3bcaa", "#eaa797"), walls=("#fffaf4", "#fbf1ea", "#fff5ec"), roof="#c98f84", fixture="#a56a62", edge="#d9a99c",
        dark_window="#eadfda", windows=("#ffc58a", "#f58a45", "#d9441f", "#8f1a14"), today="#1f2328", floor="#7a2f3c",
        star="#ffffff", title="#3a0f1c", aura=0,
    ),
}


@dataclass(frozen=True)
class Layout:
    width: int
    height: int
    ground: int
    headroom: int
    months: int
    stars: int
    title_y: int
    lettering: tuple
    legend: tuple
    numerals: int
    captions: int


WIDE = Layout(1280, 502, 436, 164, 12, 44, 58, (20, 74), (1246, 56, 21), 25, 20)
NARROW = Layout(640, 518, 442, 170, 6, 26, 62, (22, 76), (610, 60, 24), 29, 25)
MARGIN, GAP, CAT_SCALE = 20, 13, 0.145


@dataclass(frozen=True)
class Month:
    year: int
    month: int
    days: tuple

    @property
    def total(self):
        return sum(count or 0 for _, count in self.days)


def recent_months(counts, today, amount):
    found, year, month = [], today.year, today.month
    for _ in range(amount):
        first = date(year, month, 1)
        following = date(year + month // 12, month % 12 + 1, 1)
        days = [first + timedelta(offset) for offset in range((following - first).days)]
        found.append(Month(year, month, tuple((day, counts.get(day, 0) if day <= today else None) for day in days)))
        year, month = (year, month - 1) if month > 1 else (year - 1, 12)
    return found[::-1]


def floor_unit(months):
    busiest = max(month.total for month in months)
    return next((unit for unit in FLOOR_UNITS if busiest / unit <= MOST_FLOORS), FLOOR_UNITS[-1])


def brightness(count):
    return sum(count >= level for level in LEVELS)


@dataclass(frozen=True)
class Building:
    x: float
    y: float
    width: float
    month: Month


def fixture(building, street, unit):
    random = Random(building.month.year * 12 + building.month.month)
    kind = random.random()
    x, y = building.x + building.width * (0.18 if random.random() < 0.5 else 0.66), building.y
    if kind < 0.34:
        tank = f"M{number(x)} {number(y)}v{number(-9 * unit)}h{number(3 * unit)}v{number(9 * unit)}z"
        tank += f"M{number(x + 13 * unit)} {number(y)}v{number(-9 * unit)}h{number(3 * unit)}v{number(9 * unit)}z"
        tank += f"M{number(x - 3 * unit)} {number(y - 8 * unit)}v{number(-17 * unit)}l{number(11 * unit)} {number(-5 * unit)}l{number(11 * unit)} {number(5 * unit)}v{number(17 * unit)}z"
        return f'<path d="{tank}" fill="{street.fixture}"/>'
    if kind < 0.62:
        antenna = f"M{number(x + 8 * unit)} {number(y)}v{number(-34 * unit)}M{number(x)} {number(y - 29 * unit)}h{number(16 * unit)}M{number(x + 2.5 * unit)} {number(y - 23 * unit)}h{number(11 * unit)}"
        return f'<path d="{antenna}" stroke="{street.fixture}" stroke-width="{number(2.2 * unit)}" fill="none"/>'
    if kind < 0.8:
        return f'<rect x="{number(x)}" y="{number(y - 15 * unit)}" width="{number(24 * unit)}" height="{number(16 * unit)}" rx="2" fill="{street.fixture}"/>'
    return ""


def air_conditioner(x, y, street):
    return (
        f'<g transform="translate({number(x)} {number(y)})"><rect x="-17" width="34" height="19" rx="2.5" fill="{street.fixture}"/>'
        f'<circle cx="-5" cy="9.5" r="6.4" fill="none" stroke="{street.edge}" stroke-width="1.6"/>'
        f'<path d="M6 5h7M6 9.5h7M6 14h7" stroke="{street.edge}" stroke-width="1.6"/></g>'
    )


class Route:
    REACH = 86
    PAWS = 22
    PACE = 44

    def __init__(self, buildings, width):
        self.moves, self.steps, self.clock = [], [], 0
        self.x, self.y = -100, buildings[0].y + 30
        self.walk(-46)
        for index, building in enumerate(buildings):
            if index:
                self.climb(building)
            self.leap(building.x + self.PAWS, building.y, 26)
            if not index:
                self.entrance = self.clock
            far_edge = building.x + building.width - self.PAWS
            if building is buildings[-1]:
                self.walk(building.x + building.width / 2 + 4)
                self.rest = self.x, self.y
                self.go("rest", self.x, self.y, 5.2)
            self.walk(far_edge)
        self.go("leap", width + 100, self.y + 90, 0.8, self.y - 26)

    def go(self, kind, x, y, seconds, peak=None):
        self.moves.append((self.clock, self.clock + seconds, kind, x, y, peak))
        self.clock += seconds
        self.x, self.y = x, y

    def walk(self, x):
        self.go("walk", x, self.y, max(0.2, (x - self.x) / self.PACE))

    def leap(self, x, y, lift):
        peak = min(self.y, y) - lift
        effort = math.sqrt(abs(self.y - peak)) + math.sqrt(abs(y - peak))
        self.go("leap", x, y, max(0.42, min(0.8, 0.045 * effort)), peak)

    def climb(self, building):
        height = self.y - building.y
        ledges = math.ceil(height / self.REACH) - 1 if height > self.REACH else 0
        start = self.y
        for index in range(1, ledges + 1):
            x, y = building.x - 7, start - height * index / (ledges + 1)
            self.steps.append((x, y))
            self.leap(x, y, 16)
            self.go("hold", x, y, 0.14)


def keyframes(name, frames, total):
    return f"@keyframes {name}{{" + "".join(f"{moment / total * 100:.2f}%{{{style}}}" for moment, style in frames) + "}"


def choreography(route):
    total = route.clock
    across, along, tilt, poses = [], [], [(0, "transform:rotate(0)")], []
    x, y = route.moves[0][3:5]
    for start, end, kind, next_x, next_y, peak in route.moves:
        across.append((start, f"transform:translateX({number(x)}px)"))
        if kind == "leap":
            rise, fall = math.sqrt(max(1, y - peak)), math.sqrt(max(1, next_y - peak))
            span = end - start
            top = start + span * rise / (rise + fall)
            along.append((start, f"transform:translateY({number(y)}px);animation-timing-function:cubic-bezier(.2,.6,.45,1)"))
            along.append((top, f"transform:translateY({number(peak)}px);animation-timing-function:cubic-bezier(.55,0,.8,.4)"))
            tilt += [
                (start, "transform:rotate(0)"),
                (start + span * 0.18, "transform:rotate(-16deg)"),
                (end - span * 0.2, "transform:rotate(13deg)"),
                (end, "transform:rotate(0) scaleY(.9)"),
                (min(total, end + 0.12), "transform:rotate(0)"),
            ]
        else:
            along.append((start, f"transform:translateY({number(y)}px)"))
        poses.append((start, {"leap": "leap", "walk": "walk"}.get(kind, "stand")))
        x, y = next_x, next_y
    across.append((total, f"transform:translateX({number(x)}px)"))
    along.append((total, f"transform:translateY({number(y)}px)"))
    tilt.append((total, "transform:rotate(0)"))
    loop, begin = f"{total:.2f}s", f"{-route.entrance:.2f}s"
    css = f".across{{transform:translateX({number(route.rest[0])}px);animation:across {loop} linear {begin} infinite}}"
    css += f".along{{transform:translateY({number(route.rest[1])}px);animation:along {loop} linear {begin} infinite}}"
    css += f".tilt{{animation:tilt {loop} linear {begin} infinite}}"
    css += keyframes("across", across, total) + keyframes("along", along, total) + keyframes("tilt", tilt, total)
    for pose in ("walk", "leap", "stand"):
        frames, last = [], None
        for moment, current in poses:
            shown = int(current == pose)
            if shown != last:
                frames.append((moment, f"opacity:{shown}"))
                last = shown
        frames.append((total, frames[0][1]))
        css += f".{pose}{{opacity:{int(pose == 'stand')};animation:show-{pose} {loop} step-end {begin} infinite}}" + keyframes(f"show-{pose}", frames, total)
    return css


def panes(spots, width, height):
    return "".join(f"M{number(x)} {number(y)}h{number(width)}v{number(height)}h{number(-width)}z" for x, y in spots)


def legend(layout, street, ink):
    right, y, size = layout.legend
    swatch, step, space = size * 0.66, size * 0.9, size * 0.4
    colors = (street.dark_window, *street.windows)
    more = right - size
    swatches = more - space - swatch - step * (len(colors) - 1)
    drawn = "".join(
        f'<rect x="{number(swatches + index * step)}" y="{number(y - size * 0.72)}" width="{number(swatch)}" height="{number(size * 0.72)}" fill="{color}" stroke="{street.edge}"/>'
        for index, color in enumerate(colors)
    )
    return ink.write("少", swatches - space - size, y, size, 700, street.title) + drawn + ink.write("多", more, y, size, 700, street.title)


def starfield(random, layout, street):
    dots = []
    while len(dots) < layout.stars:
        x, y = random.uniform(10, layout.width - 10), random.uniform(8, layout.ground * 0.45)
        if layout.lettering[0] < y < layout.lettering[1]:
            continue
        dots.append(f'<circle cx="{number(x)}" cy="{number(y)}" r="{random.choice((0.9, 1.2, 1.5))}" opacity="{number(random.uniform(0.25, 0.8))}"/>')
    return f'<g fill="{street.star}">{"".join(dots)}</g>'


def draw(palette, layout, counts, today):
    street = STREETS[palette.name]
    months = recent_months(counts, today, layout.months)
    random, ink = Random(5), Lettering()
    width, ground = layout.width, layout.ground
    pitch = (width - 2 * MARGIN) / len(months)
    wall = pitch - GAP
    column = wall / 7.7
    row = column * 1.1
    pane_width, pane_height = column * 0.72, row * 0.7
    calendar = row * 7.15
    unit = floor_unit(months)
    floor = (ground - layout.headroom - calendar - row * 0.4) / max(1, max(month.total for month in months) / unit)
    buildings = []
    for index, month in enumerate(months):
        height = calendar + row * 0.4 + floor * month.total / unit
        buildings.append(Building(MARGIN + GAP / 2 + index * pitch, ground - height, wall, month))
    route = Route(buildings, width)

    lit, future, ring, ledges, facades = [[] for _ in range(5)], [], None, "", ""
    for building in buildings:
        month = building.month
        color = street.walls[(month.year * 12 + month.month) % 3]
        if building is not buildings[-1]:
            facades += fixture(building, street, wall / 88)
        facades += f'<path d="M{number(building.x)} {ground}V{number(building.y)}h{number(wall)}V{ground}Z" fill="{color}"/>'
        facades += f'<path d="M{number(building.x - 2)} {number(building.y)}h{number(wall + 4)}v4.5h{number(-wall - 4)}z" fill="{street.roof}"/>'
        left = building.x + (wall - 7 * column) / 2 + (column - pane_width) / 2
        top = building.y + row * 0.95
        offset = (month.days[0][0].weekday() + 1) % 7
        for index, (day, count) in enumerate(month.days):
            place = offset + index
            spot = left + place % 7 * column, top + place // 7 * row
            if count is None:
                future.append(spot)
                continue
            lit[brightness(count)].append(spot)
            if day == today:
                ring = spot
        for level in range(1, math.ceil(month.total / unit)):
            ledges += f"M{number(building.x + 4)} {number(ground - level * floor)}h{number(wall - 8)}"
    windows = "".join(
        f'<path d="{panes(spots, pane_width, pane_height)}" fill="{color}"/>'
        for spots, color in zip(lit, (street.dark_window, *street.windows))
        if spots
    )
    if future:
        windows += f'<path d="{panes(future, pane_width, pane_height)}" fill="none" stroke="{street.edge}"/>'
    if ring:
        windows += f'<rect class="today" x="{number(ring[0] - 2)}" y="{number(ring[1] - 2)}" width="{number(pane_width + 4)}" height="{number(pane_height + 4)}" fill="none" stroke="{street.today}" stroke-width="1.8"/>'

    stars = starfield(random, layout, street)
    city = (
        f'<path d="{skyline(random, -4, width + 4, ground - 176, ground - 112, ground, (36, 90))}" fill="{street.far[0]}"/>'
        + taipei101(width * 0.335, ground, 1.35, street.far[0])
        + f'<path d="{skyline(random, -4, width + 4, ground - 112, ground - 66, ground, (30, 66))}" fill="{street.far[1]}"/>'
    )
    aura = f'<circle cx="0" cy="-34" r="86" fill="url(#aura)"/>' if street.aura else ""
    cat = f'<g class="across"><g class="along">{aura}<g class="tilt"><g transform="scale({-CAT_SCALE} {CAT_SCALE}) translate({-CAT_FEET[0]} {-CAT_FEET[1]})">{moving()}</g></g></g></g>'
    total = sum(month.total for month in months)
    title = ink.write(f"近 {len(months)} 個月 {total:,} 次貢獻", 30, layout.title_y, 36, 900, street.title)
    labels = "".join(
        ink.write(str(b.month.total), b.x + wall / 2, ground + layout.numerals + 9, layout.numerals, 900, palette.text, "middle")
        + ink.write(f"{b.month.month}月", b.x + wall / 2, ground + layout.numerals + layout.captions + 13, layout.captions, 700, palette.muted, "middle")
        for b in buildings
    )
    labels = f'<g stroke="{palette.page}" stroke-width="150" stroke-linejoin="round" paint-order="stroke">{labels}</g>'
    defs = gradient("sky", street.sky, ground) + f'<clipPath id="frame"><path d="M0 26Q0 0 26 0H{width - 26}Q{width} 0 {width} 26V{ground}H0Z"/></clipPath>'
    defs += f'<radialGradient id="aura"><stop offset="0" stop-color="#ffb066" stop-opacity="{street.aura}"/><stop offset="1" stop-color="#ffb066" stop-opacity="0"/></radialGradient>'
    css = rig_css() + gait_css(0.5) + choreography(route)
    css += ".today{animation:today 1.8s ease-in-out infinite}@keyframes today{0%,100%{opacity:1}50%{opacity:.25}}" + STILL
    scene = (
        f'<g clip-path="url(#frame)"><rect width="{width}" height="{ground}" fill="url(#sky)"/>{stars}{city}{facades}'
        f'<path d="{ledges}" stroke="{street.floor}" stroke-opacity=".13" stroke-width="1.5"/>{windows}'
        + "".join(air_conditioner(x, y, street) for x, y in route.steps)
        + f"{title}{legend(layout, street, ink)}{cat}</g>"
    )
    base = f'<path d="M0 {ground}H{width}" stroke="{street.edge}" stroke-width="3"/>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {layout.height}" width="{width}" height="{layout.height}">'
        f"<defs>{defs}{ink.defs()}</defs><style>{css}</style>{scene}{base}{labels}</svg>"
    )
