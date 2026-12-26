import os, struct
from PIL import Image, ImageDraw, ImageFont
base=r"Alien.Shooter.v1.22"
font_path=r"D:\Downloads\STEAM.1.22.AlienShooter-V1\update\SourceHanSansHWSC-VF.ttf"
out=os.path.join(r"AlienShooter-NX-src","chinese_fonts")
os.makedirs(out, exist_ok=True)
source_font_dir=os.path.join(base,"Font")
# collect GBK pairs
files=[]
for b,ds,fs in os.walk(os.path.join(base,"Text")):
    for f in fs: files.append(os.path.join(b,f))
files.append(os.path.join(base,"strings.ini"))
pairs=set()
for p in files:
    data=open(p,'rb').read(); i=0
    while i<len(data):
        c=data[i]
        if c < 0x80:
            i += 1
        elif 0x81 <= c <= 0xFE and i+1 < len(data):
            c2=data[i+1]
            if 0x40 <= c2 <= 0xFE and c2 != 0x7F:
                pairs.add(data[i:i+2]); i += 2
            else:
                i += 1
        else:
            i += 1
pairs=sorted(pairs)
print('pairs',len(pairs),'frames',256+len(pairs))
# mapping header
base_frame=256
table=[0]*(126*191)
for idx,pair in enumerate(pairs):
    b1,b2=pair
    table[(b1-0x81)*191 + (b2-0x40)] = base_frame + idx
lines=[]
lines.append('#pragma once\n')
lines.append('#include <cstdint>\n\n')
lines.append('namespace GBK_FONT {\n')
lines.append('inline constexpr int kTrailCount = 191;\n')
lines.append('inline constexpr int kGlyphBase = 256;\n')
lines.append(f'inline constexpr int kGlyphCount = {len(pairs)};\n')
lines.append('inline constexpr int kFrameCount = 2048;\n')
lines.append('inline constexpr std::uint16_t kGbkToGlyph[126 * 191] = {\n')
for i in range(0,len(table),16):
    lines.append('    ' + ', '.join(str(x) for x in table[i:i+16]) + ',\n')
lines.append('};\n')
lines.append('}\n')
header=''.join(lines)
hpath=os.path.join(r"AlienShooter-NX-src\src\ui\gbk_font_glyphs.h")
open(hpath,'w',encoding='utf-8',newline='\n').write(header)
print('header',hpath,len(header))
# generate fonts
grid_cols, grid_rows = 64, 32
font_ttf=ImageFont.truetype(font_path, 12)
# Load glyphs for each size later
for name in ['001font.tga','002font.tga','003font.tga']:
    src=Image.open(os.path.join(source_font_dir,name)).convert('RGB')
    sw,sh=src.size
    cw=sw//16 - 1; ch=sh//16 - 1
    nw=grid_cols*(cw+1); nh=grid_rows*(ch+1)
    atlas=Image.new('RGB',(nw,nh),(0,0,0))
    # copy original 256 frames
    for frame in range(256):
        sx=(frame%16)*(cw+1); sy=(frame//16)*(ch+1)
        cell=src.crop((sx,sy,sx+cw,sy+ch))
        dx=(frame%grid_cols)*(cw+1); dy=(frame//grid_cols)*(ch+1)
        atlas.paste(cell,(dx,dy))
    # font for this cell size
    fsize=max(4, min(cw, ch)-0)
    font=ImageFont.truetype(font_path, fsize)
    for idx,pair in enumerate(pairs):
        frame=base_frame+idx
        ch_text=pair.decode('gb18030')
        cell=Image.new('RGB',(cw,ch),(0,0,0))
        mask=Image.new('L',(cw,ch),0)
        d=ImageDraw.Draw(mask)
        bbox=font.getbbox(ch_text)
        tw=bbox[2]-bbox[0]; th=bbox[3]-bbox[1]
        x=(cw-tw)//2 - bbox[0]; y=(ch-th)//2 - bbox[1]
        d.text((x,y),ch_text,font=font,fill=255)
        cell.paste((255,255,255), mask=mask)
        dx=(frame%grid_cols)*(cw+1); dy=(frame//grid_cols)*(ch+1)
        atlas.paste(cell,(dx,dy))
    outp=os.path.join(out,name)
    atlas.save(outp,'TGA')
    print(name,'cw,ch',cw,ch,'size',atlas.size,'bytes',os.path.getsize(outp))
# preview: first 16x8 cells of 001 font, highlight various
atlas=Image.open(os.path.join(out,'001font.tga'))
prev=atlas.crop((0,0,grid_cols*(12+1),grid_rows*(17+1)))
# crop region containing frames 256..767 (4 rows) and scale to inspect
cx=(256%grid_cols)*(12+1); cy=(256//grid_cols)*(17+1)
prev=atlas.crop((0,cy,atlas.width,min(atlas.height,cy+8*(17+1))))
prev.save(os.path.join(out,'preview_chinese.png'))
print('preview',os.path.join(out,'preview_chinese.png'))
