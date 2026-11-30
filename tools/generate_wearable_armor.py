#!/usr/bin/env python3
"""Generate wearable Minecraft armour-layer UV textures (64x32 per frame).

These are actual player-model UV layouts, not inventory icons. The output still
needs item/material routing (CIT or an equivalent supported item-model loader)
to select the right set when a Hypixel item is equipped.
"""
from pathlib import Path
import hashlib
import json
import math
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
FRAME_COUNT = 8
FRAME_TIME = 3
PALETTES = {
    "infernal": ("#762235", "#210f19", "#ff693c", "#e3b15d"),
    "nether": ("#56313a", "#20232a", "#ed4b55", "#c18d79"),
    "storm": ("#799db9", "#263a58", "#54caff", "#e9f6ff"),
    "divine": ("#d4bd79", "#51452e", "#fff1bd", "#f7e9cf"),
    "aurora": ("#29243f", "#111629", "#56dbe8", "#c2a9ef"),
    "frost": ("#91c8e6", "#29465e", "#e6fbff", "#c3e9ff"),
    "wind": ("#66b8d5", "#24455f", "#d5f7ff", "#a7e4e8"),
    "ancient": ("#92734b", "#30251e", "#d7b979", "#d9c49a"),
    "arcane": ("#7253a0", "#211c39", "#65d9ef", "#d3a9ff"),
    "dragon": ("#a53c45", "#321b2c", "#f5bd64", "#e7d6a2"),
    "stone": ("#858b92", "#333b45", "#b9d9e5", "#d5c8ad"),
    "bone": ("#c5bda2", "#514b45", "#e8e0c9", "#958b79"),
    "undead": ("#657b67", "#202b2a", "#a8d66d", "#b6a58b"),
    "shadow": ("#373344", "#14131d", "#c44c78", "#9782ad"),
    "venom": ("#51406b", "#1c192b", "#8cdb65", "#bd8be2"),
    "earth": ("#98754c", "#3c2d24", "#d6ae70", "#b98c59"),
    "end": ("#554078", "#19172d", "#bb72ef", "#b5a1df"),
    "ghost": ("#5d8d8c", "#1e303a", "#9ce9e2", "#b8d9dc"),
    "mining": ("#758b91", "#283b45", "#66d4bd", "#d7bd77"),
    "nature": ("#648b4d", "#253b2b", "#a6d878", "#d8c18a"),
    "farm": ("#a88a4f", "#4b3a27", "#e4c86c", "#86a65b"),
    "ocean": ("#477f9e", "#1c3448", "#69d8e8", "#b3d4d8"),
    "formal": ("#39343c", "#17161c", "#e8d9cf", "#bd9c67"),
}

# Each cuboid is described by its six face rectangles in the standard 64x32
# Minecraft armour UV atlas. Rectangles are inclusive coordinates.
HEAD = [(8,0,15,7),(16,0,23,7),(0,8,7,15),(8,8,15,15),(16,8,23,15),(24,8,31,15)]
BODY = [(20,16,27,19),(28,16,35,19),(16,20,19,31),(20,20,27,31),(28,20,31,31),(32,20,39,31)]
RIGHT_ARM = [(44,16,47,19),(48,16,51,19),(40,20,43,31),(44,20,47,31),(48,20,51,31),(52,20,55,31)]
LEFT_ARM = [(36,0,39,3),(40,0,43,3),(32,4,35,15),(36,4,39,15),(40,4,43,15),(44,4,47,15)]
RIGHT_LEG = [(4,16,7,19),(8,16,11,19),(0,20,3,31),(4,20,7,31),(8,20,11,31),(12,20,15,31)]
LEFT_LEG = [(20,0,23,3),(24,0,27,3),(16,4,19,15),(20,4,23,15),(24,4,27,15),(28,4,31,15)]

def rgb(h):
    h=h.lstrip("#")
    return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)

def seed_for(slug):
    return int(hashlib.sha256(slug.encode()).hexdigest()[:8],16)

def draw_cube(draw, faces, palette, slug, part, frame, layer):
    base, shade, glow, trim = palette
    seed=seed_for(slug)
    for face_no,(x1,y1,x2,y2) in enumerate(faces):
        # Faces alternate subtly to keep the 3D shape readable when worn.
        fill = shade if face_no in (2,4) else base
        draw.rectangle((x1,y1,x2,y2), fill=rgb(fill))
        draw.rectangle((x1,y1,x2,y1), fill=rgb(trim))
        if y2-y1 >= 5:
            # Narrow seams and name-specific rune/contour accents.
            for yy in range(y1+3, y2, 5):
                xx=x1+1+((seed+part*3+face_no+yy)%max(1,x2-x1))
                if xx <= x2-1:
                    draw.point((xx,yy), fill=rgb(glow))
            if (face_no+part+layer)%3==0 and x2-x1>=3:
                draw.line((x1+1,y1+2,x2-1,y1+2),fill=rgb(shade))
        # Edge highlight at outer corners.
        draw.point((x1,y2),fill=rgb(trim))

def make_frame(slug, motif, layer, frame):
    palette=PALETTES[motif]
    im=Image.new("RGBA",(64,32),(0,0,0,0))
    d=ImageDraw.Draw(im)
    if layer==1:
        cubes=[(HEAD,0),(BODY,1),(RIGHT_ARM,2),(LEFT_ARM,3)]
    else:
        cubes=[(BODY,1),(RIGHT_LEG,2),(LEFT_LEG,3)]
    for faces,part in cubes:
        draw_cube(d,faces,palette,slug,part,frame,layer)
    # Add moving glints only inside UV islands. This remains a valid transparent UV map.
    base,shade,glow,trim=palette
    seed=seed_for(slug)
    islands=[r for faces,_ in cubes for r in faces]
    for i,(x1,y1,x2,y2) in enumerate(islands):
        if (i+frame+seed)%3==0:
            px=x1+1+((frame*2+seed+i)%(max(1,x2-x1)))
            py=y1+1+((frame+seed//7+i)%(max(1,y2-y1)))
            im.putpixel((px,py),rgb("#ffffff" if frame%4==0 else glow))
    if motif=="aurora":
        # Independent flowing contour bands across each UV island.
        for i,(x1,y1,x2,y2) in enumerate(islands):
            if x2-x1<3 or y2-y1<3: continue
            for x in range(x1+1,x2):
                y=y1+1+int((math.sin((x-x1)*0.9-frame*0.75+i*0.6)+1)*(y2-y1-2)/2)
                if y<y2:
                    im.putpixel((x,y),rgb(glow if (x+frame)%3 else trim))
    return im

def save_layer(path, slug, motif, layer):
    strip=Image.new("RGBA",(64,32*FRAME_COUNT),(0,0,0,0))
    for frame in range(FRAME_COUNT):
        strip.paste(make_frame(slug,motif,layer,frame),(0,frame*32))
    path.parent.mkdir(parents=True,exist_ok=True)
    strip.save(path)
    path.with_suffix(path.suffix+".mcmeta").write_text(json.dumps({
        "animation":{"width":64,"height":32,"frametime":FRAME_TIME,"interpolate":False}
    })+"\n",encoding="utf-8")

def main():
    catalogue=json.loads((ROOT/"data"/"armor_catalog.json").read_text(encoding="utf-8"))
    out=ROOT/"assets"/"minecraft"/"textures"/"models"/"armor"
    for slug,name,motif,description in catalogue["sets"]:
        if motif not in PALETTES:
            raise ValueError(f"Unknown motif {motif} for {slug}")
        save_layer(out/f"{slug}_layer_1.png",slug,motif,1)
        save_layer(out/f"{slug}_layer_2.png",slug,motif,2)
    print(f"Generated {len(catalogue['sets'])*2} animated wearable armour UV textures (64x32 per frame) for {len(catalogue['sets'])} catalogue entries.")

if __name__=="__main__":
    main()
