#!/usr/bin/env python3
"""Generate named, animated 16x16 SkyBlock armour and weapon item sprites.

Requires Pillow: python -m pip install -r requirements.txt
Run: python tools/generate_textures.py
Armour coverage is data-driven from data/armor_catalog.json. Each set receives
four separate piece sprites, an eight-frame animation, and .png.mcmeta.
"""
from pathlib import Path
from PIL import Image, ImageDraw
import json
import math
import hashlib

ROOT = Path(__file__).resolve().parents[1]
FRAME_COUNT = 8
FRAME_TIME = 3
PIECES = ("helmet", "chestplate", "leggings", "boots")
SPECIAL_PIECES = {
    "mender_fedora": ("helmet",),
    "mender_crown": ("helmet",),
    "reaper": ("helmet",),
    "rancher": ("boots",),
    "obsidian_chestplate": ("chestplate",),
    "tuxedo_cheap": ("chestplate", "leggings", "boots"),
    "tuxedo_fancy": ("chestplate", "leggings", "boots"),
    "tuxedo_elegant": ("chestplate", "leggings", "boots"),
}

WEAPONS = {
    "hyperion": ("#f5f0dc","#c99b45","#65d9ff","#57412a","rune"),
    "astraea": ("#e2bd61","#fff0b0","#56baff","#57401e","lightning"),
    "valkyrie": ("#fff2ce","#e2b34d","#ffb34d","#6d4427","flame"),
    "atomsplit": ("#a88bea","#59418f","#e5d6ff","#292044","stars"),
    "scylla": ("#66e5df","#9b79e8","#d5ffff","#302345","arcane"),
}

MOTIFS = {
 "infernal":("#762235","#210f19","#ff693c","#e3b15d"),
 "nether":("#56313a","#20232a","#ed4b55","#c18d79"),
 "storm":("#799db9","#263a58","#54caff","#e9f6ff"),
 "divine":("#d4bd79","#51452e","#fff1bd","#f7e9cf"),
 "aurora":("#29243f","#111629","#56dbe8","#c2a9ef"),
 "frost":("#91c8e6","#29465e","#e6fbff","#c3e9ff"),
 "wind":("#66b8d5","#24455f","#d5f7ff","#a7e4e8"),
 "ancient":("#92734b","#30251e","#d7b979","#d9c49a"),
 "arcane":("#7253a0","#211c39","#65d9ef","#d3a9ff"),
 "dragon":("#a53c45","#321b2c","#f5bd64","#e7d6a2"),
 "stone":("#858b92","#333b45","#b9d9e5","#d5c8ad"),
 "bone":("#c5bda2","#514b45","#e8e0c9","#958b79"),
 "undead":("#657b67","#202b2a","#a8d66d","#b6a58b"),
 "shadow":("#373344","#14131d","#c44c78","#9782ad"),
 "venom":("#51406b","#1c192b","#8cdb65","#bd8be2"),
 "earth":("#98754c","#3c2d24","#d6ae70","#b98c59"),
 "end":("#554078","#19172d","#bb72ef","#b5a1df"),
 "ghost":("#5d8d8c","#1e303a","#9ce9e2","#b8d9dc"),
 "mining":("#758b91","#283b45","#66d4bd","#d7bd77"),
 "nature":("#648b4d","#253b2b","#a6d878","#d8c18a"),
 "farm":("#a88a4f","#4b3a27","#e4c86c","#86a65b"),
 "ocean":("#477f9e","#1c3448","#69d8e8","#b3d4d8"),
 "formal":("#39343c","#17161c","#e8d9cf","#bd9c67"),
}
MOTIF_EFFECT = {
 "infernal":"embers","nether":"pulse","storm":"electric","divine":"radiance",
 "aurora":"topographic","frost":"frost","wind":"wind","ancient":"dust",
 "arcane":"runes","dragon":"scales","stone":"rivet","bone":"bones",
 "undead":"soul","shadow":"shade","venom":"venom","earth":"grain",
 "end":"portal","ghost":"wisp","mining":"ore","nature":"leaves",
 "farm":"harvest","ocean":"bubbles","formal":"glint"
}

def rgba(color, alpha=255):
    h=color.lstrip("#")
    return tuple(int(h[i:i+2],16) for i in (0,2,4))+(alpha,)

def set_seed(slug):
    return int(hashlib.sha256(slug.encode()).hexdigest()[:8],16)

def armour_base(colors, piece_index, slug):
    base,shadow,glow,trim=colors
    im=Image.new("RGBA",(16,16),(0,0,0,0))
    d=ImageDraw.Draw(im)
    if piece_index==0:
        d.polygon([(4,4),(5,1),(11,1),(12,4),(14,6),(13,11),(3,11),(2,6)],fill=rgba(base))
        d.rectangle((4,6,11,8),fill=rgba(shadow))
        d.line((5,3,10,3),fill=rgba(trim))
    elif piece_index==1:
        d.polygon([(4,2),(6,1),(10,1),(12,2),(15,5),(13,8),(12,7),(12,14),(4,14),(4,7),(3,8),(1,5)],fill=rgba(base))
        d.line((4,2,6,4,10,4,12,2),fill=rgba(trim))
        d.line((4,6,4,13),fill=rgba(shadow)); d.line((11,6,11,13),fill=rgba(shadow))
    elif piece_index==2:
        d.polygon([(3,1),(13,1),(12,7),(11,14),(9,14),(8,7),(7,14),(5,14),(4,7)],fill=rgba(base))
        d.line((8,3,8,8),fill=rgba(trim))
        d.line((4,8,6,8),fill=rgba(shadow)); d.line((10,8,12,8),fill=rgba(shadow))
    else:
        d.polygon([(3,2),(7,2),(7,10),(9,10),(10,12),(14,12),(14,15),(2,15),(2,12),(4,11)],fill=rgba(base))
        d.line((3,12,8,12,9,10),fill=rgba(trim))
    # Name-derived insignia makes sibling sets visually distinct.
    seed=set_seed(slug)
    cx=6+(seed%4); cy=5+((seed>>3)%5)
    d.point((cx,cy),fill=rgba(glow))
    d.point((cx+1,min(14,cy+1)),fill=rgba(trim))
    # A few motif-specific structural marks.
    if slug in ("aurora",):
        d.line((4,5,7,4,10,5),fill=rgba(trim))
    elif "dragon" in slug:
        d.line((5,5,8,3,11,5),fill=rgba(trim))
    elif "tuxedo" in slug:
        d.line((7,3,8,5,9,3),fill=rgba(trim))
    return im

def add_armour_effect(frame, colors, motif, slug, piece_index, index):
    base,shadow,glow,trim=colors
    effect=MOTIF_EFFECT.get(motif,"glint")
    phase=index/FRAME_COUNT*math.tau
    d=ImageDraw.Draw(frame)
    seed=set_seed(slug)
    visible=[(x,y) for y in range(16) for x in range(16) if frame.getpixel((x,y))[3]]
    if effect=="topographic":
        # Each Aurora piece has its own contour centre and phase offset.
        cx=(5,8,10,7)[piece_index]; cy=(5,7,6,10)[piece_index]
        for x,y in visible:
            radius=math.sqrt((x-cx)**2+(y-cy)**2)
            wave=math.sin(radius*1.35-phase+piece_index*.55)
            if abs(wave)>.82: frame.putpixel((x,y),rgba(glow))
            elif abs(wave)>.69: frame.putpixel((x,y),rgba(trim))
    else:
        # Each motif has a different movement signature.
        if effect in ("embers","harvest","ore","grain"):
            for x,y in visible:
                if (x*3+y*5+index*2+seed)%19==0: frame.putpixel((x,y),rgba(glow))
        elif effect in ("electric","wind","frost"):
            if index%2==0 and len(visible)>8:
                d.line((4,4,7,6,6,9),fill=rgba(glow))
                d.line((10,3,9,5,11,7),fill=rgba(trim))
        elif effect in ("pulse","soul","portal","wisp","venom"):
            if visible:
                x,y=visible[(index*3+seed)%len(visible)]
                frame.putpixel((x,y),rgba("#ffffff"))
        elif effect in ("radiance","glint"):
            for x,y in visible:
                if (x+y+index+seed)%23==0: frame.putpixel((x,y),rgba("#ffffff"))
        elif effect in ("runes","bones","scales","leaves","bubbles","dust","shade","rivet"):
            for x,y in visible:
                if (x*7+y*11+index+seed)%29==0: frame.putpixel((x,y),rgba(trim))
    # Moving glint along a name-derived path.
    if visible:
        x,y=visible[(index*2+seed//7)%len(visible)]
        frame.putpixel((x,y),rgba("#ffffff"))
    return frame

def weapon_base(palette, name):
    blade,edge,glow,dark,effect=palette
    im=Image.new("RGBA",(16,16),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i in range(8):
        x,y=12-i,2+i
        d.point((x,y),fill=rgba(blade))
        if x>0: d.point((x-1,y),fill=rgba(edge))
    d.line((4,10,10,4),fill=rgba(glow))
    d.line((3,9,7,13),fill=rgba(edge),width=2)
    d.line((2,11,5,14),fill=rgba(dark),width=2)
    d.point((1,14),fill=rgba(glow))
    jewel=(9,5) if name in ("hyperion","atomsplit") else (8,6)
    d.rectangle((jewel[0]-1,jewel[1]-1,jewel[0],jewel[1]),fill=rgba(glow))
    return im

def add_weapon_effect(frame, palette, name, index):
    blade,edge,glow,dark,effect=palette
    d=ImageDraw.Draw(frame)
    if effect=="lightning":
        d.line((10,2,8,4,10,5,7,8),fill=rgba(glow)) if index%2==0 else d.line((9,3,7,5,9,6,6,9),fill=rgba(glow))
    elif effect=="flame":
        for x,y in ((10,3),(11,4),(8,6),(9,7)):
            if (index+x)%3==0: d.point((x,y),fill=rgba(glow))
    elif effect=="stars":
        for x,y in ((10,3),(7,6),(11,7),(5,9)):
            if (index*3+x+y)%8==0: d.point((x,y),fill=rgba("#ffffff"))
    else:
        for x,y in ((8,3),(10,6),(6,8),(11,2)):
            if (index+x+y)%4==0: d.point((x,y),fill=rgba(glow))
    if index in (0,4): d.point((9,5),fill=rgba("#ffffff"))
    return frame

def save_animation(path, base, effect_fn):
    strip=Image.new("RGBA",(16,16*FRAME_COUNT),(0,0,0,0))
    for i in range(FRAME_COUNT):
        strip.paste(effect_fn(base.copy(),i),(0,i*16))
    path.parent.mkdir(parents=True,exist_ok=True)
    strip.save(path)
    path.with_suffix(path.suffix+".mcmeta").write_text(
        json.dumps({"animation":{"frametime":FRAME_TIME,"interpolate":False}})+"\n",
        encoding="utf-8"
    )

def main():
    data=json.loads((ROOT/"data"/"armor_catalog.json").read_text(encoding="utf-8"))
    item_root=ROOT/"assets"/"skyblock"/"textures"/"item"
    armour_count=0
    for entry in data["sets"]:
        slug,name,motif,description=entry
        if motif not in MOTIFS:
            raise ValueError(f"Unknown armour motif {motif!r} for {slug}")
        colors=MOTIFS[motif]
        actual_pieces=SPECIAL_PIECES.get(slug, tuple(data["pieces"]))
        for piece_index,piece in enumerate(actual_pieces):
            base=armour_base(colors,piece_index,slug)
            save_animation(item_root/"armor"/slug/(piece+".png"),base,
                lambda frame,index,c=colors,m=motif,s=slug,pi=piece_index:
                    add_armour_effect(frame,c,m,s,pi,index))
            armour_count+=1
    for name,palette in WEAPONS.items():
        base=weapon_base(palette,name)
        save_animation(item_root/"weapons"/(name+".png"),base,
            lambda frame,index,p=palette,n=name:add_weapon_effect(frame,p,n,index))
    print(f"Generated {armour_count} animated armour-piece textures across {len(data['sets'])} named sets, plus {len(WEAPONS)} animated weapons.")

if __name__=="__main__":
    main()
