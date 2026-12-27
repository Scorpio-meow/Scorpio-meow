from .city import gradient
from .lettering import Lettering
from .mascot import HALO, INK, STILL, gait_css, head, mascot, moving, rig_css, standing

FLOORS = {
    "7f": ("7F", "peeking"),
    "6f": ("6F", "sting"),
    "5f": ("5F", "laptop"),
    "4f": ("4F", "box"),
    "3f": ("3F", "stroll"),
    "2f": ("2F", "arcade"),
    "1f": ("1F", "letter"),
}
WIDTH, HEIGHT = 284, 112
GLASS = (10, 10, 152, 92)
LOOK = {
    "night": dict(glass=("#ffe09a", "#ff9a4c"), frame="#2f3566", sill="#444c86", plate="#d62833", plate_side="#8f1626", text="#fff3df", dim=("#1a1440", "#3a1b56")),
    "dawn": dict(glass=("#cfe3f6", "#ffe9d2"), frame="#4a1826", sill="#7a2f3c", plate="#e0353c", plate_side="#8f1626", text="#fff8ec", dim=("#2a1b4a", "#5a2a60")),
}


def paw(x, y):
    return f'<path d="M{x - 13} {y + 12}V{y}a13 11 0 0 1 26 0V{y + 12}Z" fill="#39383e" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'


def portrait(x, y, scale, mood):
    return f'<g transform="translate({x} {y}) scale({scale})">{head(mood)}</g>'


def peeking(look):
    css = ".peek{animation:peek 9s cubic-bezier(.4,0,.2,1) infinite}@keyframes peek{0%,72%,100%{transform:translateY(0)}80%,88%{transform:translateY(46px)}}"
    return f'<g class="peek">{portrait(26, -18, 0.43, "open")}</g>{paw(58, 92)}{paw(116, 92)}', css


def sting(look):
    return f'<g transform="translate(-66 0) scale(.41)">{standing()}</g>', ""


def laptop(look):
    screen = f'<path d="M50 60h72a6 6 0 0 1 6 6v36H44V66a6 6 0 0 1 6-6z" fill="#c9cfdd" stroke="{INK}" stroke-width="4"/><circle cx="86" cy="82" r="6" fill="#e0353c"/>'
    css = ".type{animation:type .5s steps(2) infinite}.type.b{animation-delay:-.25s}@keyframes type{50%{transform:translateY(-4px)}}"
    hands = f'<g class="type">{paw(34, 94)}</g><g class="type b">{paw(138, 94)}</g>'
    return portrait(31, -20, 0.42, "open") + screen + hands, css


def box(look):
    front = f'<path d="M30 62h112v44H30z" fill="#d79a55" stroke="{INK}" stroke-width="4"/><path d="M30 62L12 76l10 8 16-14zM142 62l18 14-10 8-16-14z" fill="#e9b877" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M80 62h12v18H80z" fill="#f3d3a0"/>'
    css = ".hide{animation:hide 7s ease-in-out infinite}@keyframes hide{0%,58%,100%{transform:translateY(0)}66%,84%{transform:translateY(17px)}}"
    return f'<g class="hide">{portrait(33, -15, 0.4, "open")}</g>{front}', css


def stroll(look):
    css = gait_css(0.6) + ".pass{animation:pass 7s linear -3s infinite}@keyframes pass{from{transform:translateX(-114px)}to{transform:translateX(114px)}}"
    return f'<g class="pass"><g transform="translate(86 101) scale(-.17 .17) translate(-275 -484)">{moving(("walk",))}</g></g>', css


def arcade(look):
    glow = "".join(f'<rect class="tube c{index}" x="10" y="10" width="152" height="92" fill="{color}"/>' for index, color in enumerate(("#ff3d6e", "#2fd6d0", "#ffc23d")))
    parts = mascot()["parts"]
    shape = "".join(f'<path d="{parts[name]["base"]}"/>' for name in ("head", "hornL", "hornR"))
    eyes = f'<g class="eye" fill="#ffe08a"><path d="{parts["eye"]}"/><path d="{parts["eye"]}" transform="translate(89 -1)"/></g>'
    silhouette = f'<g transform="translate(26 -13) scale(.42)"><g fill="#160d2b" stroke="#160d2b" stroke-width="18" stroke-linejoin="round">{shape}</g>{eyes}</g>'
    css = (
        ".tube{opacity:0;animation:tube 6s linear infinite}.c0{opacity:.55}.c1{animation-delay:-2s}.c2{animation-delay:-4s}"
        "@keyframes tube{0%,30%{opacity:.6}36%,94%{opacity:0}100%{opacity:.6}}"
    )
    return glow + silhouette, css


def letter(look):
    envelope = f'<g class="post"><path d="M54 74h66v40H54z" fill="#fffaf0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M55 76l32 21 32-21" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><circle cx="87" cy="96" r="6" fill="#e0353c"/></g>'
    css = ".post{transform-origin:87px 70px;animation:post 3.4s ease-in-out infinite}@keyframes post{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}"
    return portrait(29, -19, 0.42, "wink") + envelope, css


POSES = {"peeking": peeking, "sting": sting, "laptop": laptop, "box": box, "stroll": stroll, "arcade": arcade, "letter": letter}


def draw(palette, floor):
    label, pose = FLOORS[floor]
    look, ink = LOOK[palette.name], Lettering()
    x, y, width, height = GLASS
    scene, css = POSES[pose](look)
    glass = look["dim"] if pose == "arcade" else look["glass"]
    defs = gradient("glass", ((0, glass[0]), (1, glass[1])), y + height, y) + HALO
    defs += f'<clipPath id="pane"><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="3"/></clipPath>'
    window = (
        f'<rect x="2" y="2" width="168" height="108" rx="9" fill="{look["frame"]}"/><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="3" fill="url(#glass)"/>'
        f'<g clip-path="url(#pane)">{scene}</g><rect x="0" y="101" width="172" height="11" rx="3" fill="{look["sill"]}"/>'
    )
    plate = (
        f'<rect x="184" y="30" width="76" height="60" rx="8" fill="{look["plate_side"]}"/><rect x="184" y="25" width="76" height="60" rx="8" fill="{look["plate"]}"/>'
        + ink.write(label, 222, 70, 42, 900, look["text"], "middle")
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH // 2}" height="{HEIGHT // 2}">'
        f"<defs>{defs}{ink.defs()}</defs><style>{rig_css()}{css}{STILL}</style>{window}{plate}</svg>"
    )
