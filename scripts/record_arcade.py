import base64
import os
import sys
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
from typing import Callable

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from profile_art import arcade

TARGET = Path(__file__).resolve().parent.parent / "assets" / "arcade"
VIEWPORT = {"width": 420, "height": 560}
SCALE = 0.8
FPS = 8
LAST_FRAME_MS = 900
ARROWS = {"up": "ArrowUp", "down": "ArrowDown", "left": "ArrowLeft", "right": "ArrowRight", "wait": "Space"}
SEEDED_RANDOM = """(() => {
  let state = %d;
  Math.random = () => {
    state = (state + 0x6D2B79F5) | 0;
    let mixed = Math.imul(state ^ (state >>> 15), 1 | state);
    mixed = (mixed + Math.imul(mixed ^ (mixed >>> 7), 61 | mixed)) ^ mixed;
    return ((mixed ^ (mixed >>> 14)) >>> 0) / 4294967296;
  };
})()"""
MAZE_STEP = """async () => {
  const { session } = window.__app;
  if (session.state.status !== 'playing') return null;
  const player = await import('./src/core/player.js');
  const { createPRNG } = await import('./src/core/prng.js');
  return player.chooseAction(session.level, session.map, session.state, player.PLAYERS.skilled, createPRNG(7));
}"""


class Recorder:
    def __init__(self, page):
        self.page, self.frames = page, []
        self.channel = page.context.new_cdp_session(page)
        self.channel.on("Page.screencastFrame", self.keep)

    def keep(self, event):
        self.frames.append((event["metadata"]["timestamp"], event["data"]))
        self.channel.send("Page.screencastFrameAck", {"sessionId": event["sessionId"]})

    def now(self):
        return self.page.evaluate("Date.now() / 1000")

    def start(self):
        self.channel.send("Page.startScreencast", {"format": "png", "everyNthFrame": 1})
        self.page.wait_for_timeout(350)
        self.begin = self.now()

    def stop(self, trim=0):
        self.end = self.now() - trim
        self.page.wait_for_timeout(120)
        self.channel.send("Page.stopScreencast")

    def sampled(self):
        index = 0
        for step in range(int((self.end - self.begin) * FPS)):
            while index + 1 < len(self.frames) and self.frames[index + 1][0] <= self.begin + step / FPS:
                index += 1
            yield Image.open(BytesIO(base64.b64decode(self.frames[index][1]))).convert("RGB")


def pour(page, recorder):
    page.click("#btn-help-start")
    page.wait_for_timeout(400)
    page.evaluate("() => window.__app.stage.openNext()")
    page.wait_for_timeout(900)
    moves = page.evaluate("() => window.__app.session.levelDef.optimalPath")
    page.keyboard.press("Escape")
    recorder.start()
    page.wait_for_timeout(300)
    for move in moves:
        page.keyboard.press(str(move["from"] + 1))
        page.wait_for_timeout(170)
        page.keyboard.press(str(move["to"] + 1))
        page.wait_for_timeout(760)
    page.wait_for_timeout(250)
    recorder.stop()


def explore(page, recorder):
    page.click("#btn-start")
    page.wait_for_timeout(300)
    page.add_style_tag(content="#toast-region, .toast, .toast-region { display: none !important }")
    page.wait_for_timeout(400)
    recorder.start()
    while action := page.evaluate(MAZE_STEP):
        page.keyboard.press(ARROWS[action])
        page.wait_for_timeout(190)
    page.wait_for_timeout(350)
    recorder.stop()


def duel(page, recorder):
    page.click("#btn-start")
    page.wait_for_timeout(900)
    recorder.start()
    for move in "cabca":
        page.wait_for_function("() => document.querySelector('.action').getAttribute('aria-disabled') !== 'true'")
        page.wait_for_timeout(330)
        page.keyboard.press(move)
        page.wait_for_timeout(420)
    page.wait_for_function("() => document.querySelector('dialog[open]')")
    recorder.stop(trim=0.08)


def guess(page, recorder):
    low, high = 1, 100
    recorder.start()
    while low <= high:
        middle = (low + high) // 2
        page.fill("#guess-input", "")
        for digit in str(middle):
            page.keyboard.type(digit)
            page.wait_for_timeout(150)
        page.wait_for_timeout(200)
        page.keyboard.press("Enter")
        page.wait_for_timeout(750)
        verdict = page.evaluate("() => document.body.innerText").split("猜測紀錄")[0]
        if "太大" in verdict:
            high = middle - 1
        elif "太小" in verdict:
            low = middle + 1
        else:
            break
    page.wait_for_timeout(700)
    recorder.stop()


@dataclass(frozen=True)
class Game:
    repository: str
    seed: int
    play: Callable
    crop: tuple
    still: float


GAMES = {
    "liquid-cipher": Game("Liquid-Cipher", 2, pour, (16, 152, 404, 472), 0.5),
    "stardust-labyrinth": Game("Stardust-Labyrinth", 1, explore, (25, 132, 394, 436), 0.3),
    "quantum-duel": Game("Quantum-Duel", 1, duel, (8, 95, 412, 428), 0.6),
    "guess-the-number": Game("Guess-the-number", 5, guess, (0, 108, 405, 441), 0.62),
}


def expose_internals(route):
    response = route.fetch()
    source = response.text().replace("new App().init();", "(window.__app = new App()).init();")
    route.fulfill(response=response, body=source.replace("\nfunction chooseAction(", "\nexport function chooseAction("))


def record(browser, address, game):
    context = browser.new_context(viewport=VIEWPORT, locale="zh-TW", timezone_id="Asia/Taipei", service_workers="block")
    page = context.new_page()
    page.set_default_timeout(8000)
    page.route("**/src/main.js*", expose_internals)
    page.route("**/src/core/player.js*", expose_internals)
    page.add_init_script(SEEDED_RANDOM % game.seed)
    page.goto(f"{address}/{game.repository}/", wait_until="load")
    page.wait_for_timeout(900)
    recorder = Recorder(page)
    game.play(page, recorder)
    frames = list(recorder.sampled())
    context.close()
    return frames


def cabinet_layer(browser, key, layer):
    page = browser.new_page(viewport={"width": arcade.WIDTH, "height": arcade.HEIGHT}, device_scale_factor=SCALE)
    page.set_content(f'<body style="margin:0;background:transparent">{arcade.cabinet(key, layer)}</body>')
    picture = Image.open(BytesIO(page.screenshot(omit_background=True))).convert("RGBA")
    page.close()
    return picture


def compose(body, glass, crop, frames):
    left, top, width, height = (round(value * SCALE) for value in arcade.SCREEN)
    mask = Image.new("L", (width * 4, height * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, width * 4 - 1, height * 4 - 1), 48 * SCALE, fill=255)
    mask = mask.resize((width, height), Image.LANCZOS)
    pictures, durations, previous = [], [], None
    for frame in frames:
        screen = frame.crop(crop).resize((width, height), Image.LANCZOS)
        if screen.tobytes() == previous:
            durations[-1] += 1000 // FPS
            continue
        previous = screen.tobytes()
        picture = body.copy()
        picture.paste(screen, (left, top), mask)
        picture.alpha_composite(glass)
        pictures.append(picture)
        durations.append(1000 // FPS)
    durations[-1] += LAST_FRAME_MS
    return pictures, durations


def main():
    address = os.environ.get("GAMES_URL")
    if not address:
        sys.exit("missing environment variable: GAMES_URL")
    TARGET.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="msedge")
        for key in sys.argv[1:] or GAMES:
            game = GAMES[key]
            frames = record(browser, address.rstrip("/"), game)
            pictures, durations = compose(cabinet_layer(browser, key, "body"), cabinet_layer(browser, key, "glass"), game.crop, frames)
            moving, still = TARGET / f"{key}.webp", TARGET / f"{key}-still.webp"
            pictures[0].save(moving, save_all=True, append_images=pictures[1:], duration=durations, loop=0, quality=62, method=6, alpha_quality=60, kmin=40, kmax=80)
            pictures[int(len(pictures) * game.still)].save(still, quality=82, method=6)
            print(f"{key}: {len(pictures)} frames, {sum(durations) / 1000:.1f} s, {moving.stat().st_size // 1024} KB")
        browser.close()


if __name__ == "__main__":
    main()
