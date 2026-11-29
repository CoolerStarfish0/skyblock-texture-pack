#!/usr/bin/env python3
"""Generate the first original 16x SkyBlock item sprites.

Requires Pillow: python -m pip install Pillow
Run from the repository root: python tools/generate_textures.py
"""
from pathlib import Path
from PIL import Image, ImageDraw
import math

ROOT = Path(__file__).resolve().parents[1]
WEAPONS = {
    "hyperion": {"blade": "#f5f0dc", "edge": "#c99b45", "glow": "#65d9ff", "dark": "#57412a"},
    "astraea": {"blade": "#e2bd61", "edge": "#fff0b0", "glow": "#56baff", "dark": "#57401e"},
    "valkyrie": {"blade": "#fff2ce", "edge": "#e2b34d", "glow": "#ffb34d", "dark": "#6d4427"},
    "atomsplit": {"blade": "#a88bea", "edge": "#59418f", "glow": "#e5d6ff", "dark": "#292044"},
    "scylla": {"blade": "#66e5df", "edge": "#9b79e8", "glow": "#d5ffff", "dark": "#302345"},
}

ARMOUR = {
    "crimson": ("#7c1f31", "#250f19", "#e65a37", "#c99a57"),
    "necron": ("#63313a", "#24242b", "#d94a50", "#a98d82"),
    "storm": ("#8da9bd", "#293c58", "#4bc8ff", "#e4f4ff"),
    "aurora": ("#25223e", "#111629", "#53d9e6", "#c0a9ed"),
    "goldor": ("#d5bd78", "#55452a", "#fff0b4", "#f4e8d0"),
}

def rgba(hex_color, alpha=255):
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (alpha,)

def sword_sprite(palette, variant):
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # Compact diagonal short-sword silhouette.
    for i in range(8):
        x, y = 12 - i, 2 + i
        d.point((x, y), fill=rgba(palette["blade"]))
        if x > 0 and y < 15:
            d.point((x - 1, y), fill=rgba(palette["edge"]))
    d.line((4, 10, 10, 4), fill=rgba(palette["glow"]), width=1)
    # Guard, grip and pommel.
    d.line((3, 9, 7, 13), fill=rgba(palette["edge"]), width=2)
    d.line((2, 11, 5, 14), fill=rgba(palette["dark"]), width=2)
    d.point((1, 14), fill=rgba(palette["glow"] if variant in ("hyperion", "scylla") else palette["edge"]))
    # Signature jewel/core.
    jewel = {"hyperion": (9, 5), "astraea": (8, 6), "valkyrie": (10, 4),
             "atomsplit": (9, 5), "scylla": (8, 6)}[variant]
    d.point(jewel, fill=rgba(palette["glow"]))
    d.point((jewel[0] - 1, jewel[1] + 1), fill=rgba(palette["edge"]))
    return im

def armour_sprite(colors, piece_index):
    base, shadow, glow, trim = colors
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # Distinct compact chest/armour silhouette with transparent corners.
    d.polygon([(4, 2), (6, 1), (10, 1), (12, 2), (15, 5), (13, 8),
               (12, 7), (12, 14), (4, 14), (4, 7), (3, 8), (1, 5)],
              fill=rgba(base))
    d.line((4, 2, 6, 4, 10, 4, 12, 2), fill=rgba(trim), width=1)
    d.line((4, 6, 4, 13), fill=rgba(shadow), width=1)
    d.line((11, 6, 11, 13), fill=rgba(shadow), width=1)
    d.point((7 + (piece_index % 2), 7 + (piece_index // 2)), fill=rgba(glow))
    d.point((8, 9), fill=rgba(trim))
    return im

def aurora_frames():
    frames = []
    # Four phases of a looping contour ripple, rendered as a 16x16 tile.
    for frame in range(8):
        im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
        p = im.load()
        phase = frame / 8 * math.tau
        for y in range(16):
            for x in range(16):
                r = math.sqrt((x - 7.5) ** 2 + (y - 7.5) ** 2)
                wave = math.sin(r * 1.25 - phase)
                if abs(wave) > 0.84:
                    p[x, y] = rgba("#53d9e6", 220)
                elif abs(wave) > 0.70:
                    p[x, y] = rgba("#bda6ed", 150)
        frames.append(im)
    return frames

def main():
    item_root = ROOT / "assets" / "skyblock" / "textures" / "item"
    weapon_root = item_root / "weapons"
    armour_root = item_root / "armor"
    weapon_root.mkdir(parents=True, exist_ok=True)
    armour_root.mkdir(parents=True, exist_ok=True)

    for name, palette in WEAPONS.items():
        sword_sprite(palette, name).save(weapon_root / f"{name}.png")

    for set_name, colors in ARMOUR.items():
        target = armour_root / set_name
        target.mkdir(parents=True, exist_ok=True)
        for index, piece in enumerate(("helmet", "chestplate", "leggings", "boots")):
            armour_sprite(colors, index).save(target / f"{piece}.png")

    frames = aurora_frames()
    # Vertical animation strip: each frame is a 16x16 cell.
    strip = Image.new("RGBA", (16, 16 * len(frames)), (0, 0, 0, 0))
    for index, frame in enumerate(frames):
        strip.paste(frame, (0, index * 16))
    animation_dir = ROOT / "assets" / "skyblock" / "textures" / "animation"
    animation_dir.mkdir(parents=True, exist_ok=True)
    strip.save(animation_dir / "aurora_ripple.png")
    (animation_dir / "aurora_ripple.png.mcmeta").write_text(
        '{"animation":{"frametime":3,"interpolate":true}}\\n', encoding="utf-8"
    )
    print("Generated 5 weapon sprites, 20 armour sprites, and an 8-frame Aurora ripple strip.")

if __name__ == "__main__":
    main()
