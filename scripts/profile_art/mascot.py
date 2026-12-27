import json
from functools import cache

from .lettering import DATA

INK = "#050507"
FUR = "#39383e"
SHADE = "#29282f"
SHEEN = "#5a5660"
TAIL = ("t1", "t2", "t3", "t4", "t5")

TORSO = "M112 278C114 326 138 360 180 374C216 388 262 389 302 377C346 376 388 362 399 326C408 298 403 268 384 246C362 217 320 213 290 220C262 227 240 234 224 236Z"
BELLY = "M124 300C132 338 154 362 192 374C230 386 270 386 302 377C340 376 376 366 392 340C360 362 322 360 286 364C236 368 180 352 124 300Z"
BACK = "M234 238C262 232 286 224 312 223C346 222 372 240 392 268C376 238 350 212 316 214C284 214 262 228 234 238Z"
CHEST = "M116 322L131 366 150 354 130 336Z"
LEGS = {
    "near-front": ((206, 346), "M0 0C2 40 -2 78 -12 110L-26 118"),
    "near-hind": ((352, 318), "M0 0C26 30 42 58 36 96C34 116 30 130 24 142L8 148"),
    "far-front": ((160, 350), "M0 0C2 38 -4 72 -16 102L-30 110"),
    "far-hind": ((318, 330), "M0 0C22 26 32 52 24 88C20 106 14 118 8 128L-8 134"),
}
STANCES = {
    "walk": {},
    "leap": {"near-front": 52, "far-front": 66, "near-hind": -46, "far-hind": -34},
    "stand": {"near-front": 0, "far-front": 0, "near-hind": 0, "far-hind": 0},
}


@cache
def mascot():
    return json.loads((DATA / "mascot.json").read_text(encoding="utf-8"))


def part(name, fill=FUR):
    shape = mascot()["parts"][name]
    if "outer" in shape:
        drawn = f'<path d="{shape["outer"]}" fill="{INK}"/><path d="{shape["base"]}" fill="{fill}"/>'
    else:
        drawn = f'<path class="ol" d="{shape["base"]}" fill="{fill}"/>'
    drawn += "".join(f'<path d="{d}" fill="{SHADE}"/>' for d in shape.get("shade", []))
    return drawn + "".join(f'<path d="{d}" fill="{SHEEN}"/>' for d in shape.get("light", []))


def sting():
    shape = mascot()["parts"]["sting"]
    drawn = f'<path d="{shape["outer"]}" fill="{INK}"/><path d="{shape["base"]}" fill="#e52b30"/>'
    drawn += "".join(f'<path d="{d}" fill="#9a1836"/>' for d in shape["deep"])
    return drawn + "".join(f'<path d="{d}" fill="#f8797a"/>' for d in shape["lit"])


def tail(glow=False):
    halo = '<circle class="halo" cx="292" cy="112" r="92" fill="url(#halo)"/>' if glow else ""
    drawn = f'<g class="tail t5">{part("t5")}<g class="tail t6">{halo}{sting()}</g></g>'
    drawn = f'<g class="tail t4">{part("t4")}{drawn}</g>'
    for name in ("t3", "t2", "t1"):
        drawn = f'<g class="tail {name}">{drawn}{part(name)}</g>'
    return drawn


def face(mood="wink"):
    parts = mascot()["parts"]
    mouth = f'<path d="{parts["mouth"]}" fill="{INK}"/>'
    if mood == "asleep":
        lids = '<path d="M80 190Q96 205 112 191M170 190Q186 205 201 189" fill="none" stroke="#050507" stroke-width="8" stroke-linecap="round"/>'
        return lids + mouth
    if mood == "open":
        return f'<g class="eye"><path d="{parts["eye"]}" fill="{INK}"/><path d="{parts["eye"]}" fill="{INK}" transform="translate(89 -1)"/></g>{mouth}'
    return f'<path class="eye" d="{parts["eye"]}" fill="{INK}"/><path d="{parts["wink"]}" fill="{INK}"/>{mouth}'


def head(mood="wink"):
    return f'<g class="head">{part("head")}{part("hornL")}{part("hornR")}{face(mood)}</g>'


def standing(mood="wink", glow=True):
    legs = part("legFF", SHADE) + part("legFH", SHADE)
    return f'<path d="{CHEST}" fill="{INK}"/>{legs}{tail(glow)}{part("body")}{head(mood)}'


def limb(name, stance, layer, fill=FUR):
    (x, y), d = LEGS[name]
    angle = STANCES[stance].get(name)
    turn = "" if angle is None else f' transform="rotate({angle})"'
    stroke, width = (INK, 64) if layer == "outline" else (fill, 42)
    return f'<g transform="translate({x} {y})"><g class="{stance}-{name}"{turn}><path d="{d}" stroke="{stroke}" stroke-width="{width}"/></g></g>'


def limbs(stance, side):
    if side == "far":
        drawn = "".join(limb(name, stance, layer, SHADE) for name in ("far-hind", "far-front") for layer in ("outline", "fill"))
        drawn += limb("near-hind", stance, "outline") + limb("near-front", stance, "outline")
    else:
        drawn = limb("near-hind", stance, "fill") + limb("near-front", stance, "fill")
    return f'<g class="{stance}" fill="none" stroke-linecap="round" stroke-linejoin="round">{drawn}</g>'


def moving(stances=("walk", "leap", "stand"), mood="wink"):
    torso = f'<path d="{TORSO}" fill="{FUR}" stroke="{INK}" stroke-width="22" stroke-linejoin="round" paint-order="stroke"/><path d="{BELLY}" fill="{SHADE}"/><path d="{BACK}" fill="{SHEEN}"/>'
    far = "".join(limbs(stance, "far") for stance in stances)
    near = "".join(limbs(stance, "near") for stance in stances)
    return tail() + far + torso + near + head(mood)


def rig_css(sway=5.6):
    joints = mascot()["joints"]
    pivots = zip((*TAIL, "t6"), (*TAIL, "sting"), (0, 0.35, 0.7, 1.05, 1.4, 1.75))
    hinges = "".join(f".{name}{{transform-origin:{joints[joint][0]}px {joints[joint][1]}px;animation-delay:-{delay}s}}" for name, joint, delay in pivots)
    neck = joints["head"]
    return (
        ".ol{stroke:#050507;stroke-width:20;stroke-linejoin:round;paint-order:stroke}"
        f".tail{{animation:sway {sway}s ease-in-out infinite}}{hinges}"
        "@keyframes sway{0%,100%{transform:rotate(-1.7deg)}50%{transform:rotate(2.3deg)}}"
        f".head{{transform-origin:{neck[0]}px {neck[1]}px;animation:nod 7s ease-in-out infinite}}"
        "@keyframes nod{0%,100%{transform:rotate(0)}50%{transform:rotate(-1.6deg)}}"
        ".eye{transform-origin:97px 192px;animation:blink 5.6s linear infinite}"
        "@keyframes blink{0%,93%,100%{transform:scaleY(1)}95.5%{transform:scaleY(.08)}}"
        ".halo{animation:glow 2.8s ease-in-out infinite}@keyframes glow{0%,100%{opacity:.35}50%{opacity:.95}}"
    )


def gait_css(cycle):
    delays = {"near-hind": 0, "far-front": 0.25, "far-hind": 0.5, "near-front": 0.75}
    steps = "".join(f".walk-{name}{{animation:step {cycle}s -{cycle * share:.3f}s linear infinite}}" for name, share in delays.items())
    return steps + (
        "@keyframes step{0%{transform:rotate(24deg)}58%{transform:rotate(-24deg)}66%{transform:translateY(-6px) rotate(-22deg)}"
        "82%{transform:translateY(-14px) rotate(8deg)}100%{transform:rotate(24deg)}}"
    )


HALO = '<radialGradient id="halo"><stop offset="0" stop-color="#ff3b3f" stop-opacity=".85"/><stop offset="1" stop-color="#ff3b3f" stop-opacity="0"/></radialGradient>'
STILL = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
