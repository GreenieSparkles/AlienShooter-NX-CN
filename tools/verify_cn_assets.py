import os,hashlib
nro=r"AlienShooter-NX-src\output\AlienShooter.nro"
d=open(nro,'rb').read(); print('NRO',len(d),hashlib.sha256(d).hexdigest())
for s in [b'fontcn',b'Alien Shooter',b'OpenGromada',b'0.2.0']:
    print(s,d.find(s))
# mapping header sanity
h=open(r"AlienShooter-NX-src\src\ui\gbk_font_glyphs.h",encoding='utf-8').read()
print('header chars',len(h))
# font TGA headers and frame values
from PIL import Image
for f in ['001font.tga','002font.tga','003font.tga']:
    p=os.path.join(r"AlienShooter-NX-src\chinese_fonts",f)
    im=Image.open(p); raw=open(p,'rb').read(18)
    print(f,im.mode,im.size,'bpp',raw[16],'bytes',os.path.getsize(p),'sha256',hashlib.sha256(open(p,'rb').read()).hexdigest()[:16])
