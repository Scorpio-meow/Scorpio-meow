import math
from random import Random

from .city import CONSTELLATION_CSS, constellation, gradient, moon, skyline, taipei101
from .lettering import Lettering, glyph, number
from .mascot import HALO, STILL, rig_css, standing

NAME = "天蠍喵喵"
HANDLE = "Scorpio-meow"
TAGLINE = "自架 AI 工具與 Agent Skills"
PANE = "M533-333h268v281H533z"
FLICKER = (
    ".lit{animation:lit 1.1s both}.l1{animation-delay:.35s}.l2{animation-delay:.7s}.l3{animation-delay:1.05s}"
    "@keyframes lit{0%,18%{opacity:0}19%,30%{opacity:.8}31%,46%{opacity:.1}47%,62%{opacity:.9}63%,72%{opacity:.35}73%,100%{opacity:1}}"
)


def sign_letters(palette, ink, x, baseline, size, tracking, depth):
    scale = size / 1000
    shadows, faces, cursor = [], [], x
    for index, char in enumerate(NAME):
        advance = glyph(char, 900)[0]
        name = ink.reference(char, 900)
        shadows.append(
            f'<g transform="translate({number(cursor + depth)} {number(baseline + depth)}) scale({scale:.4f})">'
            f'<use href="#{name}" fill="{palette.letter_side}" stroke="{palette.letter_edge}" stroke-width="{(depth + 1) / scale:.0f}" stroke-linejoin="round" paint-order="stroke"/></g>'
        )
        pane = f'<path d="{PANE}" fill="{palette.pane}"/>' if char == "喵" else ""
        lit = f'{pane}<use href="#{name}" fill="url(#letter)"/>'
        if palette.name == "night":
            lit = f'<use href="#{name}" fill="{palette.letter_off}"/><g class="lit l{index}">{lit}</g>'
        faces.append(f'<g transform="translate({number(cursor)} {number(baseline)}) scale({scale:.4f})">{lit}</g>')
        cursor += advance * scale + tracking
    return "".join(shadows + faces), cursor - tracking - x


def name_strip(palette, ink, x, y, width, height, handle_size, tagline_size, padding):
    baseline = y + height * 0.74
    return (
        f'<rect x="{number(x)}" y="{y + 4}" width="{number(width)}" height="{height}" rx="6" fill="{palette.strip_side}"/>'
        f'<rect x="{number(x)}" y="{y}" width="{number(width)}" height="{height}" rx="6" fill="{palette.strip}"/>'
        + ink.write(HANDLE, x + padding, baseline, handle_size, 900, palette.strip_text)
        + ink.write(TAGLINE, x + width - padding, baseline - 1, tagline_size, 700, palette.strip_text, "end")
    )


def scattered_stars(palette, random, field, blocked, width, floor, extra):
    dots = []
    for x, y, magnitude in field:
        if 14 < x < width - 14 and 12 < y < floor and not blocked(x, y, 7):
            dots.append((x, y, max(0.9, 2.7 - magnitude * 0.36), max(0.4, 1.1 - magnitude * 0.12)))
    for _ in range(extra):
        x, y = random.uniform(16, width - 16), random.uniform(10, floor)
        if not blocked(x, y, 3):
            dots.append((x, y, random.choice((0.8, 1, 1.2)), random.uniform(0.25, 0.6)))
    circles = "".join(f'<circle cx="{number(x)}" cy="{number(y)}" r="{number(r)}" opacity="{number(o)}"/>' for x, y, r, o in dots)
    return f'<g fill="{palette.dust}">{circles}</g>'


def distant_windows(palette, random, count, width, top, bottom):
    spots = [(random.randint(4, width - 10), random.randint(top, bottom)) for _ in range(count)]
    return "".join(
        f'<path d="{"".join(f"M{x} {y}h4v5h-4z" for x, y in spots[::step])}" fill="{palette.far_window}" opacity="{opacity}"/>'
        for step, opacity in ((2, 0.35), (3, 0.7))
    )


def night_sky(palette, random, width, disc, stars_at, floor, extra):
    x, y, radius = disc
    figure, stars, field = constellation(palette, *stars_at)

    def blocked(px, py, margin):
        return math.hypot(px - x, py - y) < radius + 8 or any(math.hypot(px - sx, py - sy) < margin for sx, sy in stars.values())

    defs, disc_drawing = moon(palette, x, y, radius)
    return defs, scattered_stars(palette, random, field, blocked, width, floor, extra) + figure + disc_drawing


def document(width, height, defs, css, body, ink):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">'
        f"<defs>{defs}{ink.defs()}</defs><style>{css}{STILL}</style>{body}</svg>"
    )


def shared_defs(palette, floor, cut):
    return (
        gradient("sky", palette.sky, floor)
        + gradient("letter", ((0, palette.letter[0]), (1, palette.letter[1])), 80, -850)
        + HALO
        + f'<clipPath id="cut"><path clip-rule="evenodd" d="{cut}"/></clipPath>'
    )


def shared_css(palette):
    return rig_css() + CONSTELLATION_CSS + (FLICKER if palette.name == "night" else "")


def wide(palette):
    width, height, roof = 1280, 500, 446
    random, ink = Random(7), Lettering()
    silhouette = (
        f"M0 26Q0 0 26 0H{width - 26}Q{width} 0 {width} 26V452H1266V438H1262V396H1268V338Q1268 330 1262 328L1236 316L1210 328"
        f"Q1204 330 1204 338V396H1210V430H1196V374H1206V364H892V374H902V{roof}H58V430H22V456H0Z"
        "M40 430V300H43V430ZM20 318H63V321H20ZM26 334H57V337H26ZM31 350H52V353H31ZM1222 396H1225V430H1222ZM1247 396H1250V430H1247Z"
    )
    letters_x, letters_y = 88, 368
    letters, letters_width = sign_letters(palette, ink, letters_x, letters_y, 184, 7, 8)
    moon_defs, sky = night_sky(palette, random, width, (1050, 206, 150), (416, 112, 540, 37), 330, 64)
    bay = letters_width / 10
    truss = f"M{letters_x - 10} 388H{number(letters_x + letters_width + 10)}"
    truss += "".join(f"M{number(letters_x + i * bay)} 388V{roof}" for i in range(11))
    truss += "".join(f"M{number(letters_x + i * bay)} {roof}L{number(letters_x + (i + 1) * bay)} 388" for i in range(10))
    city = (
        f'<path d="{skyline(random, -4, width + 4, 322, 404, 470, (34, 86))}" fill="{palette.far[0]}"/>'
        + taipei101(864, 440, 1.02, palette.far[0])
        + f'<path d="{skyline(random, -4, width + 4, 372, 424, 470, (26, 60))}" fill="{palette.far[1]}"/>'
        + distant_windows(palette, random, 95, width, 380, 440)
    )
    backdrop = (
        f'<g clip-path="url(#cut)"><rect width="{width}" height="{height}" fill="url(#sky)"/>{sky}{city}'
        f'<path d="{truss}" fill="none" stroke="{palette.strut}" stroke-width="4"/></g>'
    )
    strip = name_strip(palette, ink, letters_x - 6, 394, letters_width + 12, 42, 31, 24, 20)
    cat = f'<g transform="translate(900 95.5) scale(.56)">{standing()}</g>'
    hoops = f'<path d="M1204 350H1268M1204 366H1268M1204 382H1268" stroke="{palette.line}" stroke-opacity=".16" stroke-width="2"/>'
    windows = f'<rect x="930" y="396" width="26" height="30" rx="2" opacity=".95"/><rect x="960" y="396" width="26" height="30" rx="2" opacity=".55"/>'
    for x in range(34, width - 40, 46):
        for y in (466, 484):
            if random.random() > 0.6:
                windows += f'<rect x="{x}" y="{y}" width="18" height="10" rx="1.5" opacity="{number(random.uniform(0.45, 1))}"/>'
    body = f'{backdrop}{letters}{strip}{cat}{hoops}<g fill="{palette.window}">{windows}</g>'
    return document(width, height, shared_defs(palette, roof, silhouette) + moon_defs, shared_css(palette), body, ink)


def narrow(palette):
    width, height, roof = 640, 596, 356
    random, ink = Random(11), Lettering()
    silhouette = (
        f"M0 26Q0 0 26 0H{width - 26}Q{width} 0 {width} 26V{roof + 8}H626V{roof}H286V{roof + 8}H296V{roof + 24}H92V{roof + 14}H88V{roof - 24}H94V{roof - 70}"
        f"Q94 {roof - 78} 88 {roof - 80}L64 {roof - 92}L40 {roof - 80}Q34 {roof - 78} 34 {roof - 70}V{roof - 24}H40V{roof + 14}H28V{roof + 24}H0Z"
        f"M52 {roof - 24}H55V{roof + 14}H52ZM73 {roof - 24}H76V{roof + 14}H73Z"
    )
    size, tracking = 148, 4
    letters, letters_width = sign_letters(palette, ink, 0, 0, size, tracking, 7)
    letters_x = (width - letters_width - 7) / 2
    moon_defs, sky = night_sky(palette, random, width, (462, 176, 128), (182, 104, 290, 37, 0.86), 230, 40)
    city = (
        f'<path d="{skyline(random, -4, width + 4, 256, 318, 390, (24, 60))}" fill="{palette.far[0]}"/>'
        + taipei101(238, roof, 0.92, palette.far[0])
        + f'<path d="{skyline(random, -4, width + 4, 300, 344, 390, (20, 46))}" fill="{palette.far[1]}"/>'
        + distant_windows(palette, random, 54, width, 304, 350)
    )
    backdrop = f'<g clip-path="url(#cut)"><rect width="{width}" height="{height}" fill="url(#sky)"/>{sky}{city}</g>'
    cat = f'<g transform="translate(333 125) scale(.482)">{standing()}</g>'
    hoops = f'<path d="M34 {roof - 62}H94M34 {roof - 48}H94M34 {roof - 34}H94" stroke="{palette.line}" stroke-opacity=".16" stroke-width="2"/>'
    strip = name_strip(palette, ink, 14, 540, width - 28, 48, 34, 24.5, 18)
    body = f'{backdrop}{hoops}<g transform="translate({number(letters_x)} 510)">{letters}</g>{strip}{cat}'
    return document(width, height, shared_defs(palette, roof, silhouette) + moon_defs, shared_css(palette), body, ink)
