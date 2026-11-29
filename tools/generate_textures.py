#!/usr/bin/env python3
"""Generate original animated 16x16 SkyBlock weapon and armour sprites.

Requires Pillow: python -m pip install -r requirements.txt
Run: python tools/generate_textures.py
Each PNG is an eight-frame vertical strip with a matching .png.mcmeta file.
"""
from pathlib import Path
from PIL import Image, ImageDraw
import math

ROOT = Path(__file__).resolve().parents[1]
FRAME_COUNT = 8
FRAME_TIME = 3
WEAPONS = {
    "hyperion": {"blade":"#f5f0dc","edge":"#c99b45","glow":"#65d9ff","dark":"#57412a","effect":"rune"},
    "astraea": {"blade":"#e2bd61","edge":"#fff0b0","glow":"#56baff","dark":"#57401e","effect":"lightning"},
    "valkyrie": {"blade":"#fff2ce","edge":"#e2b34d","glow":"#ffb34d","dark":"#6d4427","effect":"flame"},
    "atomsplit": {"blade":"#a88bea","edge":"#59418f","glow":"#e5d6ff","dark":"#292044","effect":"stars"},
    "scylla": {"blade":"#66e5df","edge":"#9b79e8","glow":"#d5ffff","dark":"#302345","effect":"arcane"},
}
ARMOUR = {
    "crimson": ("#7c1f31","#250f19","#e65a37","#c99a57","embers"),
    "necron": ("#63313a","#24242b","#d94a50","#a98d82","core"),
    "storm": ("#8da9bd","#293c58","#4bc8ff","#e4f4ff","electric"),
    "aurora": ("#25223e","#111629","#53d9e6","#c0a9ed","topographic"),
    "goldor": ("#d5bd78","#55452a","#fff0b4","#f4e8d0","radiance"),
}
PIECES = ("helmet", "chestplate", "leggings", "boots")

def rgba(color, alpha=255):
    h = color.lstrip("#")
    return tuple(int(h[i:i+2],16) for i in (0,2,4)) + (alpha,)

def mix(a, b, amount):
    aa, bb = rgba(a), rgba(b)
    return tuple(round(aa[i]*(1-amount)+bb[i]*amount) for i in range(3)) + (255,)

def weapon_base(palette, name):
    im = Image.new("RGBA",(16,16),(0,0,0,0))
    d = ImageDraw.Draw(im)
    # Short diagonal blade with a compact guard and grip.
    for i in range(8):
        x,y = 12-i,2+i
        d.point((x,y),fill=rgba(palette["blade"]))
        if x>0: d.point((x-1,y),fill=rgba(palette["edge"]))
    d.line((4,10,10,4),fill=rgba(palette["glow"]),width=1)
    d.line((3,9,7,13),fill=rgba(palette["edge"]),width=2)
    d.line((2,11,5,14),fill=rgba(palette["dark"]),width=2)
    d.point((1,14),fill=rgba(palette["glow"]))
    jewel={"hyperion":(9,5),"astraea":(8,6),"valkyrie":(10,4),
           "atomsplit":(9,5),"scylla":(8,6)}[name]
    d.rectangle((jewel[0]-1,jewel[1]-1,jewel[0],jewel[1]),fill=rgba(palette["glow"]))
    return im

def armour_base(colors, piece_index):
    base, shadow, glow, trim, _ = colors
    im=Image.new("RGBA",(16,16),(0,0,0,0))
    d=ImageDraw.Draw(im)
    if piece_index == 0:  # helmet
        d.polygon([(4,4),(5,1),(11,1),(12,4),(14,6),(13,11),(3,11),(2,6)],fill=rgba(base))
        d.rectangle((4,6,11,8),fill=rgba(shadow))
        d.line((5,3,10,3),fill=rgba(trim))
    elif piece_index == 1:  # chestplate
        d.polygon([(4,2),(6,1),(10,1),(12,2),(15,5),(13,8),(12,7),(12,14),(4,14),(4,7),(3,8),(1,5)],fill=rgba(base))
        d.line((4,2,6,4,10,4,12,2),fill=rgba(trim))
        d.line((4,6,4,13),fill=rgba(shadow))
        d.line((11,6,11,13),fill=rgba(shadow))
    elif piece_index == 2:  # leggings
        d.polygon([(3,1),(13,1),(12,7),(11,14),(9,14),(8,7),(7,14),(5,14),(4,7)],fill=rgba(base))
        d.line((8,3,8,8),fill=rgba(trim))
        d.line((4,8,6,8),fill=rgba(shadow))
        d.line((10,8,12,8),fill=rgba(shadow))
    else:  # boots
        d.polygon([(3,2),(7,2),(7,10),(9,10),(10,12),(14,12),(14,15),(2,15),(2,12),(4,11)],fill=rgba(base))
        d.line((3,12,8,12,9,10),fill=rgba(trim))
    d.point((7,7),fill=rgba(glow))
    d.point((8,8),fill=rgba(trim))
    return im

def add_weapon_effect(frame, name, palette, index):
    d=ImageDraw.Draw(frame)
    glow=rgba(palette["glow"])
    phase=index/FRAME_COUNT
    effect=palette["effect"]
    if effect=="rune":
        # Moving blue rune sparks around the celestial core.
        for x,y in ((8,3),(10,6),(6,8),(11,2)):
            if (index + x + y) % 4 == 0: d.point((x,y),fill=glow)
        d.point((9,5),fill=rgba("#ffffff" if index in (0,4) else palette["glow"]))
    elif effect=="lightning":
        if index%2==0:
            d.line((10,2,8,4,10,5,7,8),fill=glow)
        else:
            d.line((9,3,7,5,9,6,6,9),fill=glow)
    elif effect=="flame":
        for x,y in ((10,3),(11,4),(8,6),(9,7)):
            if (index+x)%3==0: d.point((x,y),fill=glow)
    elif effect=="stars":
        for x,y in ((10,3),(7,6),(11,7),(5,9)):
            if (index*3+x+y)%8==0:
                d.point((x,y),fill=rgba("#ffffff"))
    else:
        for x,y in ((9,3),(7,6),(10,7),(6,9)):
            if (index+x*2+y)%4==0: d.point((x,y),fill=glow)
        if index%2==0: d.point((8,5),fill=rgba("#ffffff"))
    return frame

def add_armour_effect(frame, colors, set_name, piece_index, index):
    base, shadow, glow, trim, effect=colors
    d=ImageDraw.Draw(frame)
    if effect=="topographic":
        # Distinct contour-map rings per armour piece, animated as a seamless ripple.
        cx=(5,8,10,7)[piece_index]
        cy=(5,7,6,10)[piece_index]
        phase=index/FRAME_COUNT*math.tau
        for y in range(16):
            for x in range(16):
                if frame.getpixel((x,y))[3] == 0: continue
                radius=math.sqrt((x-cx)**2+(y-cy)**2)
                wave=math.sin(radius*1.35-phase+piece_index*0.55)
                if abs(wave)>0.82:
                    frame.putpixel((x,y),rgba(glow,255))
                elif abs(wave)>0.69:
                    frame.putpixel((x,y),rgba(trim,255))
        # Moving bright point travels around the contour field.
        sx=round(cx+3*math.cos(phase+piece_index))
        sy=round(cy+3*math.sin(phase+piece_index))
        if 0<=sx<16 and 0<=sy<16 and frame.getpixel((sx,sy))[3]:
            frame.putpixel((sx,sy),rgba("#ffffff"))
    elif effect=="embers":
        for x,y in ((6,5),(9,7),(5,10),(11,9)):
            if (index+x+y)%3==0 and frame.getpixel((x,y))[3]:
                frame.putpixel((x,y),rgba(glow))
    elif effect=="core":
        pulse=1.0 if index in (0,1,7) else 0.55
        if frame.getpixel((7,7))[3]: frame.putpixel((7,7),rgba(glow if pulse>0.8 else trim))
    elif effect=="electric":
        if index%2==0:
            d.line((5,5,7,7,6,9),fill=rgba(glow))
            d.line((10,4,9,6,11,7),fill=rgba("#ffffff"))
    else:  # gold radiance
        if index in (0,4):
            for x,y in ((5,5),(10,5),(6,10),(9,10)):
                if frame.getpixel((x,y))[3]: frame.putpixel((x,y),rgba("#ffffff"))
    return frame

def save_animation(path, base, effect_fn):
    frames=[]
    for index in range(FRAME_COUNT):
        frame=base.copy()
        frames.append(effect_fn(frame,index))
    strip=Image.new("RGBA",(16,16*FRAME_COUNT),(0,0,0,0))
    for i,frame in enumerate(frames):
        strip.paste(frame,(0,i*16))
    path.parent.mkdir(parents=True,exist_ok=True)
    strip.save(path)
    path.with_suffix(path.suffix+".mcmeta").write_text(
        '{"animation":{"frametime":'+str(FRAME_TIME)+',"interpolate":false}}\n',
        encoding="utf-8"
    )

def main():
    root=ROOT/"assets"/"skyblock"/"textures"/"item"
    for name,palette in WEAPONS.items():
        base=weapon_base(palette,name)
        save_animation(root/"weapons"/(name+".png"),base,
            lambda frame,index,n=name,p=palette:add_weapon_effect(frame,n,p,index))
    for set_name,colors in ARMOUR.items():
        for piece_index,piece in enumerate(PIECES):
            base=armour_base(colors,piece_index)
            save_animation(root/"armor"/set_name/(piece+".png"),base,
                lambda frame,index,c=colors,s=set_name,pi=piece_index:
                    add_armour_effect(frame,c,s,pi,index))
    print("Generated 5 animated weapon textures and 20 animated armour textures (8 frames each).")

if __name__=="__main__":
    main()
