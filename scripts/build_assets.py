from pathlib import Path

from profile_art import cards, hero, signs, street
from profile_art.city import THEMES

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SHOTS = ASSETS / "shots"
COUNTER_SCREENS = ("lobby", "kiosk", "ticket")


def drawings():
    screens = {name: (SHOTS / f"callmiao-{name}.webp").read_bytes() for name in COUNTER_SCREENS}
    for palette in THEMES:
        theme = palette.name
        yield f"hero-{theme}", hero.wide(palette)
        yield f"hero-{theme}-narrow", hero.narrow(palette)
        yield f"street-{theme}", street.draw(palette, street.WIDE)
        yield f"street-{theme}-narrow", street.draw(palette, street.NARROW)
        for floor in signs.FLOORS:
            yield f"floors/{floor}-{theme}", signs.draw(palette, floor)
        for key in cards.SHOPS:
            yield f"shops/{key}-{theme}", cards.draw(palette, key, (SHOTS / f"{key}-{theme}.webp").read_bytes())
        yield f"shops/callmiao-{theme}", cards.counter(palette, True, screens)
        yield f"shops/callmiao-{theme}-narrow", cards.counter(palette, False, screens)


def main():
    for name, drawing in dict(drawings()).items():
        path = ASSETS / f"{name}.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(drawing, encoding="utf-8", newline="\n")
        print(f"{path.relative_to(ASSETS.parent).as_posix()} {path.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
