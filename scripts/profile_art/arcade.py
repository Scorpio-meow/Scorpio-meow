from .city import gradient
from .lettering import Lettering
from .mascot import INK

WIDTH, HEIGHT = 400, 500
SCREEN = (36, 98, 328, 270)
CABINETS = {
    "liquid-cipher": ("液體解鎖", ("#4f8dff", "#2450c8"), "#16307d", "#eef5ff"),
    "stardust-labyrinth": ("星塵迷宮", ("#9a6bff", "#5c34c9"), "#34197f", "#f6f0ff"),
    "quantum-duel": ("量子猜拳", ("#ff6a4a", "#d0302a"), "#7f1520", "#fff3e6"),
    "guess-the-number": ("猜數字", ("#ffc53a", "#e8920f"), "#7a4a05", "#fff6dc"),
}


def cabinet(key, layer):
    title, body, shadow, text = CABINETS[key]
    x, y, width, height = SCREEN
    ink = Lettering()
    defs = gradient("body", ((0, body[0]), (1, body[1])), 480, 0)
    if layer == "glass":
        defs += '<linearGradient id="shine" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset=".42" stop-color="#fff" stop-opacity=".05"/><stop offset=".43" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        defs += f'<radialGradient id="vignette" cx=".5" cy=".5" r=".75"><stop offset=".7" stop-color="{INK}" stop-opacity="0"/><stop offset="1" stop-color="{INK}" stop-opacity=".5"/></radialGradient>'
        drawn = "".join(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="12" fill="url(#{name})"/>' for name in ("vignette", "shine"))
    else:
        buttons = "".join(
            f'<ellipse cx="{bx}" cy="{by + 4}" rx="15" ry="11" fill="{INK}"/><ellipse cx="{bx}" cy="{by}" rx="15" ry="11" fill="{color}"/><ellipse cx="{bx - 4}" cy="{by - 4}" rx="5" ry="3" fill="#fff" opacity=".6"/>'
            for bx, by, color in ((236, 424, "#ff5a5f"), (276, 414, "#ffd23d"), (316, 408, "#35d0a5"), (250, 448, "#4f8dff"), (290, 438, "#f4f4f8"))
        )
        stick = f'<ellipse cx="112" cy="440" rx="34" ry="13" fill="{INK}"/><path d="M112 438L104 404" stroke="#c9cfdd" stroke-width="9" stroke-linecap="round"/><circle cx="102" cy="394" r="18" fill="#e52b30" stroke="{INK}" stroke-width="4"/><circle cx="96" cy="388" r="5.5" fill="#fff" opacity=".65"/>'
        drawn = (
            f'<path d="M30 484h52v12H30zM318 484h52v12H318z" fill="{INK}"/>'
            f'<path d="M22 20Q22 8 34 8H366Q378 8 378 20V372L396 470Q398 486 382 486H18Q2 486 4 470L22 372Z" fill="{shadow}"/>'
            f'<path d="M22 20Q22 8 34 8H366Q378 8 378 20V372L394 460Q396 474 380 474H20Q4 474 6 460L22 372Z" fill="url(#body)"/>'
            f'<rect x="34" y="18" width="332" height="62" rx="9" fill="{text}"/><rect x="34" y="18" width="332" height="62" rx="9" fill="none" stroke="{shadow}" stroke-width="4"/>'
            + ink.write(title, 200, 64, 43, 900, shadow, "middle", 6)
            + f'<rect x="{x - 10}" y="{y - 10}" width="{width + 20}" height="{height + 20}" rx="18" fill="#0b0c13"/><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="12" fill="#101418"/>'
            + f'<path d="M22 384H378L390 452Q391 462 381 462H19Q9 462 10 452Z" fill="{shadow}" opacity=".55"/>{stick}{buttons}'
        )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}"><defs>{defs}{ink.defs()}</defs>{drawn}</svg>'
