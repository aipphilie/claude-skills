"""Две сюжетные обложки рилса, с основным содержимым в центральной зоне."""
import argparse
from functools import lru_cache
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

from props import card

W, H = 1080, 1920
INK, GOLD, PAPER = "#19191c", "#ffd60a", "#fffcf6"
GRAY, LIGHT, WHITE = "#a9a49a", "#ece8df", "#ffffff"
FONT = Path(__file__).resolve().parents[1] / "avtokredit/kod/fonts/Oswald-Bold.ttf"


@lru_cache(maxsize=20)
def font(size):
    return ImageFont.truetype(str(FONT), size)


def paste(im, layer, x, y):
    im.paste(layer, (round(x-layer.width/2), round(y-layer.height/2)), layer)


def hero(im, sprite_root, pose, number, x, feet, height, mirror=False):
    with Image.open(sprite_root / pose / f"{number:03}.png") as sprite:
        sprite = sprite.convert("RGBA")
        sprite = sprite.crop(sprite.getbbox())
        sprite = sprite.resize((round(height*sprite.width/sprite.height), height), Image.Resampling.LANCZOS)
    if mirror:
        sprite = ImageOps.mirror(sprite)
    ImageDraw.Draw(im).ellipse((x-112,feet-37,x+112,feet+12), fill=LIGHT)
    paste(im, sprite, x, feet-height/2)


def title(im, lines):
    d = ImageDraw.Draw(im)
    for i, (line, size) in enumerate(lines):
        y = 520+i*175
        width = round(font(size).getlength(line))+81
        x = (W-width)//2
        d.rounded_rectangle((x+10,y-81,W-x+8,y+84), 22, fill=INK)
        d.rounded_rectangle((x,y-92,W-x,y+74), 22, fill=GOLD, outline=INK, width=6)
        d.text((W//2,y-9), line, font=font(size), fill=INK, anchor="mm")


def sparks(d, x, y):
    for (dx,dy),(ex,ey) in (
        ((25,-85),(66,-145)), ((84,-44),(159,-74)), ((99,25),(170,34))
    ):
        d.line((x+dx,y+dy,x+ex,y+ey),fill=GOLD,width=18)


def cover_a(root):
    im = Image.new("RGB",(W,H),PAPER)
    d = ImageDraw.Draw(im)
    # Герой подносит кредитку к терминалу.
    hero(im,root,"point",10,289,1478,684)
    d.rounded_rectangle((484,1243,938,1461), 28, fill=LIGHT, outline=INK, width=8)
    d.rectangle((500,1310,922,1326),fill=GRAY)
    terminal = Image.new("RGBA",(347,390))
    td = ImageDraw.Draw(terminal)
    td.rounded_rectangle((25,18,316,365), 47, fill=INK)
    td.rounded_rectangle((41,31,297,344), 31, fill="#514e4a")
    td.rounded_rectangle((61,56,279,172), 16, fill=LIGHT, outline=INK, width=6)
    for row in range(3):
        for col in range(3):
            x, y = 73+65*col,190+45*row
            td.rounded_rectangle((x,y,x+51,y+32), 6, fill=GOLD if row==2 and col==2 else GRAY)
    paste(im, terminal.rotate(-8, Image.Resampling.BICUBIC, expand=True), 741, 1205)
    piece = Image.new("RGBA",(710,540))
    card(piece,355,270,11)
    paste(im,piece.resize((402,306),Image.Resampling.LANCZOS),519,1083)
    sparks(ImageDraw.Draw(im),705,1030)
    title(im,(("ОПЯТЬ",134),("В ДОЛГ?",134)))
    return im


def cover_b(root):
    im = Image.new("RGB",(W,H),PAPER)
    d = ImageDraw.Draw(im)
    # Кошелёк открывается, а внутри остались чеки.
    hero(im,root,"shrug",10,761,1478,680)
    d.ellipse((135,1419,682,1489),fill=LIGHT)
    wallet = Image.new("RGBA",(580,500))
    wd = ImageDraw.Draw(wallet)
    wd.polygon([(43,195),(94,76),(516,76),(552,195)],fill=GRAY,outline=INK,width=10)
    for x,y in ((125,46),(254,17),(377,66)):
        wd.polygon([(x,y),(x+105,y),(x+105,y+271),(x+97,y+279),(x+86,y+270),(x+75,y+278),
                    (x+64,y+270),(x+49,y+278),(x+35,y+270),(x+21,y+278),(x,y+270)],
                   fill=WHITE,outline=INK,width=5)
        for k in range(4):
            wd.line((x+18,y+28+30*k,x+88,y+28+30*k),fill=GRAY,width=6)
    wd.rounded_rectangle((39,186,557,445),30,fill="#d0c8b9",outline=INK,width=12)
    wd.rounded_rectangle((52,221,541,429),24,fill="#a9a092",outline=INK,width=6)
    wd.rounded_rectangle((397,283,559,370),18,fill=GOLD,outline=INK,width=8)
    wd.ellipse((491,312,526,347),fill=INK)
    paste(im,wallet.rotate(9,Image.Resampling.BICUBIC,expand=True),362,1229)
    title(im,(("ЗАРПЛАТА",118),("УЖЕ УШЛА",118)))
    return im


def save_covers(out, poses, suffix=""):
    out.mkdir(parents=True,exist_ok=True)
    for label, draw in (("a",cover_a),("b",cover_b)):
        draw(poses).save(out / f"ne-tupi-dolgi-oblozhka-{label}{suffix}.jpg",
                         quality=94,subsampling=0,optimize=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    parser.add_argument("--suffix",default="")
    args=parser.parse_args()
    save_covers(args.out,Path(os.environ["NETUPI_POSES"]),args.suffix)
