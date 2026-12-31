#!/usr/bin/env python3
"""Paint everything (or just the named pieces) into ../assets/art.

    pip install numpy scipy pillow
    python3 _art/paint.py                    # all of it
    python3 _art/paint.py potato_gratin      # one piece
"""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from PIL import Image
import produce
from brush import Painting

OUT = Path(__file__).resolve().parent.parent / "assets" / "art"
DISHES = ["banana_blueberry_bread", "potato_gratin", "brussels_sprout_pomegranate_salad",
          "cranberry_upside_down_cake"]
SPRITES = ["lemons", "tomatoes", "artichoke", "pomegranate", "figs", "olive_branch", "carrots",
           "sardine", "oil", "eggplant", "recipe_box"]
SWATCHES = {"tomato": "#ee5a38", "leaf": "#7fb54c", "sea": "#5b9cdc", "sun": "#ffd02e", "rose": "#f58aa6", "fig": "#b48acb"}


def one(name):
    if name.startswith("swatch-"):
        c = name[7:]
        produce.swatch(SWATCHES[c], 40 + list(SWATCHES).index(c)).save(OUT / f"{name}.webp", 360, 80)
        return name, None
    if name == "field-edge":
        # lower edge of the yellow field: long sideways pulls of a wide, drying brush
        p = Painting(2400, 200, 60)
        for y in range(-20, 125, 14):
            for x in np.arange(-100, 2600, 170):
                p.stroke(x + p.r.normal() * 60, y + 16 * np.sin(x / 390 + 1) + p.r.normal() * 6, p.r.uniform(420, 760), 62,
                         p.r.normal() * 1.3, np.clip(np.array([255, 208, 46]) + p.r.normal() * 5, 0, 255), .97)
        p.a[:50] = 1  # solid along the top so it joins the flat colour above
        k = np.clip(np.arange(200) / 45, 0, 1)[:, None, None]
        p.col = np.array([255, 208, 46]) * (1 - k) + p.col * k
        im = np.dstack([np.clip(p.col, 0, 255), p.a.clip(0, 1) * 255]).astype(np.uint8)
        Image.fromarray(im, "RGBA").save(OUT / "field-edge.webp", quality=82, method=5)
        return name, None
    im = getattr(produce, name)().save(None)
    if name in DISHES or name == "olive_branch":
        w = im.copy()
        w.thumbnail((1200, 1200), Image.LANCZOS)
        w.save(OUT / f"{name.replace('_', '-')}.webp", quality=84, method=5)
        w.thumbnail((400, 400), Image.LANCZOS)
        w.save(OUT / f"{name.replace('_', '-')}-small.webp", quality=84, method=5)
    if name == "recipe_box":
        for size, field in ((64, None), (180, (255, 208, 46, 255))):  # browser tab, phone home screen
            icon = Image.new("RGBA", (size, size), field or (0, 0, 0, 0))
            box = im.copy()
            box.thumbnail((round(size * (.8 if field else 1)),) * 2, Image.LANCZOS)
            icon.alpha_composite(box, ((size - box.width) // 2, (size - box.height) // 2))
            icon.save(OUT / f"icon-{size}.png")
    return name, im


# still life along the foot of the yellow field: name, centre x, height, foot y, tilt
FRIEZE = [("eggplant", 110, 470, 640, -8), ("oil", 1010, 560, 640, 0), ("carrots", 370, 560, 655, 14),
          ("artichoke", 705, 510, 650, 0), ("recipe_box", 1275, 470, 652, 2), ("pomegranate", 1640, 360, 655, 0),
          ("lemons", 580, 310, 675, 0), ("figs", 1945, 340, 655, 0), ("tomatoes", 2290, 310, 660, 0),
          ("sardine", 965, 170, 690, -3)]


def frieze(ims):
    c = Image.new("RGBA", (2400, 720))
    for name, x, h, foot, tilt in FRIEZE:
        im = ims[name]
        im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS).rotate(tilt, expand=True, resample=Image.BICUBIC)
        layer = Image.new("RGBA", c.size)
        layer.paste(im, (x - im.width // 2, foot - im.height))
        c = Image.alpha_composite(c, layer)
    c.save(OUT / "still-life.webp", quality=84, method=5)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    everything = DISHES + SPRITES + [f"swatch-{c}" for c in SWATCHES] + ["field-edge"]
    names = sys.argv[1:] or everything
    with Pool() as pool:
        ims = dict(pool.imap_unordered(one, names))
    if set(SPRITES) <= set(names):
        frieze(ims)
