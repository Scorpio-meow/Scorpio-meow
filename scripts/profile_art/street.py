from .city import gradient
from .lettering import Lettering, number
from .mascot import FUR, INK, SHADE, SHEEN, STILL, head, rig_css, sting

WIDE = (1280, 334, 40)
NARROW = (640, 334, 0)
LOOK = {
    "night": dict(ground="#3b4178", dash="#2a2f5c", pole="#4a5185", bulb="#ffe3a3", beam=0.5, sign=("#fff6dc", "#ffd98a"), sign_text="#c81f31", frame="#2f3566", leaf=("#2f8f63", "#1d6a48"), pot="#b4532a", sleep="#ffd98a"),
    "dawn": dict(ground="#7a2f3c", dash="#d9a99c", pole="#7a4a55", bulb="#fff8ec", beam=0, sign=("#fffaf0", "#ffe9c9"), sign_text="#c81f31", frame="#4a1826", leaf=("#3da676", "#26795a"), pot="#c8622f", sleep="#7a2f3c"),
}
LINE = f'stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
GLOSS, SHINE, PLASTIC, FACET, DEEP = "#23242c", "#747a8e", "#3a3c47", "#50535f", "#292a33"
YELLOW, PALE, AMBER, LENS, METAL = "#ffc220", "#ffe58a", "#ff9430", "#e8f2ff", "#c6ccda"


def panel(d, fill):
    return f'<path d="{d}" fill="{fill}" {LINE}/>'


def mark(d, fill):
    return f'<path d="{d}" fill="{fill}"/>'


def stripe(d, color, width=3):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def tube(d, color, width):
    return stripe(d, INK, width + 6) + stripe(d, color, width)


def wheel(x):
    spokes = "".join(f"M{x} 222l{dx} {dy}" for dx, dy in ((0, -23), (21.9, -7.1), (13.5, 18.6), (-13.5, 18.6), (-21.9, -7.1)))
    return (
        f'<circle cx="{x}" cy="222" r="42" fill="{PLASTIC}" {LINE}/><circle cx="{x}" cy="222" r="29" fill="{INK}"/>'
        f'{stripe(spokes, YELLOW, 5.5)}<circle cx="{x}" cy="222" r="26" fill="none" stroke="{YELLOW}" stroke-width="6"/>'
    )


def front_end():
    disc = f'<circle cx="92" cy="222" r="15" fill="{INK}"/><circle cx="92" cy="222" r="10.5" fill="none" stroke="{METAL}" stroke-width="5.5" stroke-dasharray="6.9 1.35"/>'
    fork = tube("M105 184L87 228", FACET, 9) + tube("M117 154L107 182", PLASTIC, 11) + "".join(stripe(f"M{x} {y}l11 4", SHINE, 2) for x, y in ((109, 164), (106.5, 171), (104, 178)))
    fender = (
        panel("M45 199C49 176 72 158 103 151L112 156L100 189C98 194 94 195 89 192C78 186 63 188 50 201C47 203 44 202 45 199Z", YELLOW)
        + stripe("M56 186C63 174 78 165 94 160", PALE, 4)
        + mark("M77 180L95 168L109 163L106 170L95 174L85 180Z", INK)
    )
    return disc + fork + fender


def rear_end():
    return (
        panel("M356 136L382 150L405 194L394 200L372 170L350 158Z", PLASTIC)
        + panel("M326 180C350 168 378 178 390 204L381 208C370 192 350 186 330 192Z", PLASTIC)
        + tube("M347 190L353 210", METAL, 7)
        + tube("M336 152L346 187", DEEP, 11)
        + "".join(stripe(f"M{x} {y}l11 -5", METAL, 3) for x, y in ((332.5, 163), (334.5, 170), (336.5, 177), (338.5, 184), (340.5, 191)))
        + panel("M258 212L300 204L336 206C350 208 355 222 349 232C341 243 322 243 312 238L262 232Z", DEEP)
        + f'<circle cx="330" cy="222" r="12" fill="{FACET}" {LINE}/>'
        + panel("M270 190L294 168L326 165C335 167 339 176 337 188L328 201L284 206C274 204 269 198 270 190Z", PLASTIC)
        + stripe("M282 192L298 178L324 176", FACET)
    )


def frame():
    return (
        panel("M213 140L219 172C219 188 213 197 205 204L240 212L272 190L320 154L300 138Z", PLASTIC)
        + stripe("M224 152L229 177L250 187", FACET)
        + panel("M132 199L166 205L178 213L232 209L266 186L272 204L248 239L148 241C140 229 135 214 132 199Z", PLASTIC)
        + stripe("M150 216L180 224L238 219", FACET)
        + tube("M249 203L272 191", METAL, 4)
        + panel("M158 90L174 116L176 128L157 157L178 205L162 206L118 163L148 122Z", PLASTIC)
        + stripe("M166 128L147 157L160 188", FACET)
        + panel("M118 163L128 157L144 186L165 205L142 204C133 194 125 180 118 163Z", YELLOW)
        + panel("M128 93L157 81L167 92L150 124L121 165L87 161C84 160 83 157 85 154C97 131 112 110 128 93Z", GLOSS)
        + stripe("M95 151C104 134 114 120 126 107", SHINE)
        + mark("M101 152L112 134L106 134L121 116L118 127L127 125L113 143L120 142L109 156Z", YELLOW)
        + panel("M145 96L163 90L157 109L138 129L129 125L132 111Z", LENS)
        + mark("M140 109L156 103L151 113L138 123L133 121Z", AMBER)
    )


def tail_panel():
    return (
        panel("M234 188C242 166 262 147 290 134L346 112L371 104L363 129L342 150L308 155C282 161 258 173 234 188Z", YELLOW)
        + mark("M262 163L298 145L336 130L306 150Z", INK)
        + panel("M353 111L372 103L364 127L350 130Z", "#ff4a50")
        + mark("M360 112L369 108L365 119L358 121Z", LENS)
        + f'<circle cx="353" cy="143" r="9" fill="{INK}"/><circle cx="353" cy="143" r="5.5" fill="{AMBER}"/>'
    )


def seat():
    return (
        panel("M211 142C205 129 212 113 227 111C248 108 266 114 284 108C300 102 314 94 330 92L348 91C355 92 356 98 352 103L304 131C294 138 286 143 276 143Z", FACET)
        + mark("M290 109C302 104 316 97 331 95L347 94C352 95 352 98 349 101L303 128L298 131Z", PLASTIC)
        + stripe("M287 109L297 133", "#ff4a50", 2.5)
        + mark("M336 118L350 101L354 92L367 93L352 112Z", INK)
        + tube("M318 129L348 112C356 107 362 101 368 92", PLASTIC, 6)
    )


def cockpit():
    return (
        tube("M141 48L139 34L130 20", PLASTIC, 3)
        + panel("M112 3L125 0L137 14L133 25L120 21Z", PLASTIC)
        + panel("M146 80L177 72L166 97L147 95Z", GLOSS)
        + tube("M172 62L194 66", PLASTIC, 7)
        + tube("M168 50L168 34L179 17", PLASTIC, 3)
        + panel("M130 57C136 48 144 44 153 45L177 53L187 63L181 74L160 82L146 86L129 78Z", GLOSS)
        + stripe("M158 52L176 60", SHINE)
        + panel("M130 57L156 54L147 78L136 86L126 78C125 70 127 63 130 57Z", LENS)
        + mark("M133 61L147 59L136 72Z", "#ffffff")
        + panel("M171 14L182 -3L199 -6L204 4L189 17Z", PLASTIC)
        + stripe("M183 6L195 0", SHINE)
    )


def scooter():
    stand = tube("M262 236L255 262H278", FACET, 4)
    return stand + wheel(340) + wheel(92) + rear_end() + front_end() + frame() + tail_panel() + cockpit() + seat()


def hanging_tail():
    links = ((371, 66, 28), (391, 77, 52), (403, 96, 78), (405, 118, 98), (398, 139, 118))
    drawn = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="15.5" ry="12" transform="rotate({angle} {x} {y})" fill="{FUR}" {LINE}/><path d="M{x - 5} {y - 6}l7 -2" stroke="{SHEEN}" stroke-width="3.5" stroke-linecap="round" transform="rotate({angle - 90} {x} {y})"/>'
        for x, y, angle in links
    )
    return f'<g class="droop"><g transform="translate(388 155) rotate(24) scale(.33) translate(-314 -77)">{sting()}</g>{drawn}</g>'


def sleeper():
    body = (
        f'<g class="breathe"><path d="M238 108C228 72 266 40 308 38C352 36 378 58 369 87C364 94 344 92 326 97C306 102 290 110 268 113C254 114 242 115 238 108Z" fill="{FUR}" {LINE}/>'
        f'<path d="M290 48C318 38 347 44 359 62C341 52 318 48 290 48Z" fill="{SHEEN}"/><path d="M246 107C274 107 302 93 326 88C342 85 356 85 364 81C364 89 346 89 326 94C306 99 290 107 268 110C256 111 250 111 246 107Z" fill="{SHADE}"/>{stripe("M306 92C300 74 312 60 330 60C344 60 352 68 354 78", INK, 4)}</g>'
    )
    paws = f'<path d="M222 92C209 104 201 124 206 138C210 146 222 147 226 139L236 108Z" fill="{FUR}" {LINE}/>{stripe("M212.5 140l1 -5M218.5 140l1 -5", INK, 2.5)}'
    return f'{hanging_tail()}{body}{paws}<g transform="translate(194 24) rotate(-6) scale(.335)">{head("asleep")}</g>'


def snores(ink, look):
    spots = ((258, 40, 17), (276, 27, 22), (298, 14, 26))
    return "".join(f'<g class="snore z{index}">{ink.write("Z", x, y, size, 900, look["sleep"])}</g>' for index, (x, y, size) in enumerate(spots))


def lamp(x, base, look):
    beam = f'<path d="M{x + 66} 44L{max(0, x - 60)} {base}H{x + 330}L{x + 112} 44Z" fill="url(#beam)"/>' if look["beam"] else ""
    return (
        f'{beam}<path d="M{x} {base - 5}V44Q{x} 20 {x + 26} 20H{x + 70}" fill="none" stroke="{look["pole"]}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M{x - 12} {base}v-26h24v26z" fill="{look["pole"]}"/><path d="M{x + 56} 34L{x + 66} 14H{x + 112}L{x + 122} 34Z" fill="{look["pole"]}"/><path d="M{x + 60} 34h58q-6 14-29 14t-29-14z" fill="{look["bulb"]}"/>'
    )


def goodbye(x, base, ink, look):
    return (
        f'<path d="M{x + 18} {base}v-14M{x + 122} {base}v-14" stroke="{look["frame"]}" stroke-width="10"/><rect x="{x}" y="{base - 172}" width="140" height="160" rx="12" fill="{look["frame"]}"/>'
        f'<rect x="{x + 9}" y="{base - 163}" width="122" height="142" rx="7" fill="url(#lightbox)"/>'
        + ink.write("謝謝", x + 70, base - 102, 52, 900, look["sign_text"], "middle", 2)
        + ink.write("光臨", x + 70, base - 42, 52, 900, look["sign_text"], "middle", 2)
    )


def plant(x, base, look, scale=1):
    light, dark = look["leaf"]
    leaves = "".join(
        f'<path d="M0 -46C{side * 10} -70 {side * reach} -{height} {side * (reach + 8)} -{height + 14}C{side * (reach + 6)} -{height - 22} {side * 22} -50 0 -46Z" fill="{fill}"/>'
        for side, reach, height, fill in ((-1, 34, 84, dark), (1, 34, 84, dark), (-1, 16, 112, light), (1, 18, 108, light))
    )
    return f'<g transform="translate({x} {base}) scale({scale})">{leaves}<path d="M-28 -48H28L21 0H-21Z" fill="{look["pot"]}"/><path d="M-32 -52H32V-38H-32Z" fill="{look["pot"]}"/><path d="M-26.5 -38H26.5L25.7 -32H-25.7Z" fill="{INK}" opacity=".25"/></g>'


def stool(x, base):
    return f'<path d="M{x + 8} {base - 54}h52l10 54h-14l-4-22h-36l-4 22h-14z" fill="#d62833"/><path d="M{x + 4} {base - 62}h60a5 5 0 0 1 5 5v7h-70v-7a5 5 0 0 1 5-5z" fill="#ff5a5f"/><path d="M{x + 18} {base - 30}h32l-2-14h-28z" fill="{INK}" opacity=".28"/>'


def draw(palette, layout):
    width, height, inset = layout
    look, ink, base = LOOK[palette.name], Lettering(), height - 26
    wide = width > 900
    lamp_x, ride_x, sign_x = (396, 420, 908) if wide else (14, 31, 496)
    defs = gradient("lightbox", ((0, look["sign"][0]), (1, look["sign"][1])), base, base - 172)
    if look["beam"]:
        defs += f'<linearGradient id="beam" x1="0" y1="44" x2="0" y2="{base}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffd98a" stop-opacity="{look["beam"]}"/><stop offset="1" stop-color="#ffb25c" stop-opacity=".06"/></linearGradient>'
    css = rig_css() + (
        ".head{animation:none}.breathe{transform-box:fill-box;transform-origin:50% 100%;animation:breathe 3.8s ease-in-out infinite}@keyframes breathe{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.045)}}"
        ".droop{transform-origin:366px 72px;animation:droop 4.6s ease-in-out infinite}@keyframes droop{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(4deg)}}"
        ".snore{animation:snore 3.8s ease-in-out infinite backwards}.z1{animation-delay:.5s}.z2{animation-delay:1s}@keyframes snore{0%{opacity:0;transform:translate(8px,14px)}35%,65%{opacity:1;transform:translate(0,0)}100%{opacity:0;transform:translate(-8px,-14px)}}"
    )
    ground = f'<path d="M{inset} {base}H{width - inset}" stroke="{look["ground"]}" stroke-width="5" stroke-linecap="round"/><path d="M{inset + 30} {base + 15}H{width - inset - 30}" stroke="{look["dash"]}" stroke-width="4" stroke-dasharray="46 34" stroke-linecap="round"/>'
    extras = plant(330, base, look) + plant(274, base, look, 0.72) + stool(1080, base) + plant(1190, base, look, 0.85) if wide else ""
    ride = f'<g transform="translate({ride_x} {number(base - 267 * 1.08)}) scale(1.08)">{scooter()}{snores(ink, look)}{sleeper()}</g>'
    body = f"{lamp(lamp_x, base, look)}{ground}{extras}{goodbye(sign_x, base, ink, look)}{ride}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">'
        f"<defs>{defs}{ink.defs()}</defs><style>{css}{STILL}</style>{body}</svg>"
    )
