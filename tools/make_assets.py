#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, deterministic)."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def font(size,bold=False):
    paths=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        if os.path.exists(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
BG,AC,AC2=hx("#101a08"),hx("#bef264"),hx("#22d3ee")
KPIS=[('GOALS', '86%'), ('SPEND', '120600'), ('SAVINGS', '9050'), ('ON-TIME', '87.7%')]; BARS=[('Goal progress', 0.86), ('Budget adherence', 0.67), ('On-time delivery', 0.88)]
def frame(progress=1.0):
    img=Image.new("RGB",(1200,675),BG); d=ImageDraw.Draw(img,"RGBA")
    for i in range(90):
        d.ellipse([-220+i*3,-260+i*2,420+i*3,300+i*2],fill=AC+(3,))
        d.ellipse([760-i*2,-180+i*2,1320-i*2,300+i*2],fill=AC2+(3,))
    d.rounded_rectangle([48,40,1152,635],28,fill=(255,255,255,14),outline=(255,255,255,45),width=2)
    d.rounded_rectangle([76,68,150,142],20,fill=AC)
    d.text((113,105),"1242",font=font(25,True),fill=(16,16,24),anchor="mm")
    d.text((172,72),"ARA 1242 · Purchasing Panel",font=font(38,True),fill=(245,245,250))
    d.text((174,122),"Numbers & goals · lime panel",font=font(21),fill=(205,205,220))
    for j,(lab,val) in enumerate(KPIS):
        x=76+j*268
        d.rounded_rectangle([x,178,x+244,300],22,fill=(255,255,255,16),outline=(255,255,255,40))
        d.text((x+22,196),lab,font=font(18,True),fill=(200,200,215))
        d.text((x+22,228),val,font=font(40,True),fill=AC if j%2==0 else AC2)
    y=348
    for lab,pct in BARS:
        d.text((76,y),lab,font=font(20,True),fill=(235,235,245))
        d.rounded_rectangle([76,y+32,1124,y+54],11,fill=(255,255,255,28))
        w=int(1048*min(1,pct)*progress)
        if w>22: d.rounded_rectangle([76,y+32,76+w,y+54],11,fill=AC if y%3 else AC2)
        d.text((1124,y),str(int(pct*100))+"%",font=font(19,True),fill=(220,220,235),anchor="ra")
        y+=86
    d.text((76,608),"127.0.0.1:12420  ·  EN / PT / ES  ·  local & private",font=font(18),fill=(190,190,205))
    return img
def main():
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(1.0).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(p) for p in (0.15,0.35,0.55,0.75,0.92,1.0,1.0)]
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=420,loop=0)
    print("assets/print.png assets/demo.gif")
if __name__=="__main__": main()
