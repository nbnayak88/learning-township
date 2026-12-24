#!/usr/bin/env python3
"""Makes the link preview pictures (1200 x 630). Needs Pillow, fonttools and brotli.  python3 share.py"""
import io, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
T=Path(__file__).resolve().parent; A=T.parent/'assets'; ROOT=T.parent.parent; OUT=A/'share'; OUT.mkdir(exist_ok=True)
src=next(ROOT.glob('01-HR*/HR06*/iskcon-gurugram-knowledge-engine/assets/fonts/comfortaa-latin-700-normal.woff2'))
f=TTFont(src); f.flavor=None; buf=io.BytesIO(); f.save(buf); raw=buf.getvalue()
font=lambda z: ImageFont.truetype(io.BytesIO(raw), z)
W,H=1200,630
small=Image.new('RGB',(W//8,H//8)); px=small.load()
stops=[(0,(79,138,27)),(.36,(35,71,9)),(.66,(15,25,10)),(1,(11,11,11))]
for y in range(H//8):
    for x in range(W//8):
        d=min(1,(((x*8-1100)/1080)**2+((y*8-50)/756)**2)**.5)
        for (p,c),(q,k) in zip(stops,stops[1:]):
            if d<=q: t=(d-p)/(q-p); px[x,y]=tuple(round(c[i]+(k[i]-c[i])*t) for i in range(3)); break
BG=small.resize((W,H),Image.BICUBIC)
logo=Image.open(A/'sla-logo-512.png').convert('RGBA').resize((370,370),Image.LANCZOS)
def wrap(d,s,ft,w):
    out,cur=[], ''
    for word in s.split():
        t=(cur+' '+word).strip()
        if d.textlength(t,font=ft)<=w: cur=t
        else: out.append(cur); cur=word
    return out+[cur]
for r in json.load(open(T/'share.json',encoding='utf-8')):
    im=BG.copy(); d=ImageDraw.Draw(im); im.paste(logo,(775,130),logo)
    for z in (64,58,52,46,40):
        ft=font(z); l1=wrap(d,r['h1'][0].replace("'",'’'),ft,680); l2=wrap(d,r['h1'][1].replace("'",'’'),ft,680); h=(len(l1)+len(l2))*z*1.2
        if h<=300: break
    t2=font(32); sub=wrap(d,r['t'],t2,680); total=h+28+len(sub)*42+34+58; y=(H-total)/2
    for ls,c in ((l1,'#fff'),(l2,'#C6EE74')):
        for l in ls: d.text((60,y),l,font=ft,fill=c); y+=z*1.2
    y+=28
    for l in sub: d.text((60,y),l,font=t2,fill='#fff'); y+=42
    y+=34; t3=font(24); w=d.textlength(r['s'],font=t3); d.rounded_rectangle((60,y,60+w+52,y+58),14,fill='#92D337'); d.text((86,y+15),r['s'],font=t3,fill='#0B0B0B')
    if r['id']=='intern-sales': im.save(ROOT/'sales-internship/share.png',optimize=True)
    else: im.save(OUT/(r['id']+'.jpg'),quality=84,optimize=True)
print('share pictures written')
