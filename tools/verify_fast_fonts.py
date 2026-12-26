import os,re,hashlib
from PIL import Image
base=r"Alien.Shooter.v1.22"
files=[]
for b,ds,fs in os.walk(os.path.join(base,'Text')):
    for f in fs: files.append(os.path.join(b,f))
files.append(os.path.join(base,'strings.ini'))
pairs=set()
for p in files:
    d=open(p,'rb').read(); i=0
    while i<len(d):
        c=d[i]
        if c<0x80: i+=1
        elif 0x81<=c<=0xFE and i+1<len(d):
            c2=d[i+1]
            if 0x40<=c2<=0xFE and c2!=0x7F: pairs.add(d[i:i+2]); i+=2
            else: i+=1
        else: i+=1
pairs=sorted(pairs)
h=open(r"AlienShooter-NX-src\src\ui\gbk_font_glyphs.h",encoding='utf-8').read()
start=h.find('kGbkToGlyph'); start=h.find('{',start); end=h.find('};',start)
table=[int(x) for x in re.findall(r'\d+',h[start+1:end])]
bad=0; maxf=0
for i,pair in enumerate(pairs):
    b1,b2=pair; idx=(b1-0x81)*191+(b2-0x40); v=table[idx]
    if v!=128+i: bad+=1
    maxf=max(maxf,v)
print('pairs',len(pairs),'mapping mismatches',bad,'maxframe',maxf,'table entries',len(table))
for name,cw,ch,gridrows in [('001font.tga',15,21,15),('002font.tga',9,12,15),('003font.tga',7,9,15)]:
    p=os.path.join(r"AlienShooter-NX-src\chinese_fonts_fast",name)
    im=Image.open(p).convert('L'); raw=open(p,'rb').read(18)
    print(name,im.size,'bpp',raw[16],'bytes',os.path.getsize(p))
    blank=0
    for i in range(len(pairs)):
        frame=128+i; sx=(frame%64)*(cw+1); sy=(frame//64)*(ch+1)
        if im.crop((sx,sy,sx+cw,sy+ch)).getbbox() is None: blank+=1
    print(' blank',blank)
nro=r"AlienShooter-NX-src\output\AlienShooter.nro"
d=open(nro,'rb').read(); print('NRO',len(d),hashlib.sha256(d).hexdigest())
