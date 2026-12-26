import os, re
from PIL import Image, ImageDraw, ImageFont

base = r"Alien.Shooter.v1.22"
font_path = r"D:\Downloads\STEAM.1.22.AlienShooter-V1\update\SourceHanSansHWSC-VF.ttf"
src_font_dir = os.path.join(base, "Font")
out = os.path.join(r"AlienShooter-NX-src", "chinese_fonts_fast")
os.makedirs(out, exist_ok=True)
header_path = os.path.join(r"AlienShooter-NX-src", r"src\ui\gbk_font_glyphs.h")

files = []
for b, ds, fs in os.walk(os.path.join(base, "Text")):
    for f in fs:
        files.append(os.path.join(b, f))
files.append(os.path.join(base, "strings.ini"))

pairs = set()
for p in files:
    data = open(p, "rb").read()
    i = 0
    while i < len(data):
        c = data[i]
        if c < 0x80:
            i += 1
        elif 0x81 <= c <= 0xFE and i + 1 < len(data):
            c2 = data[i + 1]
            if 0x40 <= c2 <= 0xFE and c2 != 0x7F:
                pairs.add(data[i:i + 2])
                i += 2
            else:
                i += 1
        else:
            i += 1
pairs = sorted(pairs)
grid_cols, grid_rows = 64, 15
glyph_base = 128
frames = grid_cols * grid_rows
assert glyph_base + len(pairs) <= frames
print("pairs", len(pairs), "frames", frames)

# GBK -> glyph frame table
table = [0] * (126 * 191)
for idx, pair in enumerate(pairs):
    b1, b2 = pair
    table[(b1 - 0x81) * 191 + (b2 - 0x40)] = glyph_base + idx
lines = []
lines.append("#pragma once\n")
lines.append("#include <cstdint>\n\n")
lines.append("namespace GBK_FONT {\n")
lines.append("inline constexpr int kTrailCount = 191;\n")
lines.append(f"inline constexpr int kGlyphBase = {glyph_base};\n")
lines.append(f"inline constexpr int kGlyphCount = {len(pairs)};\n")
lines.append(f"inline constexpr int kFrameCount = {frames};\n")
lines.append("inline constexpr std::uint16_t kGbkToGlyph[126 * 191] = {\n")
for i in range(0, len(table), 16):
    lines.append("    " + ", ".join(str(x) for x in table[i:i + 16]) + ",\n")
lines.append("};\n")
lines.append("}\n")
open(header_path, "w", encoding="utf-8", newline="\n").write("".join(lines))
print("header", header_path)

# Larger cell dimensions than the original 12x17 / 7x9 / 5x7.
specs = {
    "001font.tga": (15, 21),
    "002font.tga": (9, 12),
    "003font.tga": (7, 9),
}
for name, (cw, ch) in specs.items():
    src = Image.open(os.path.join(src_font_dir, name)).convert("RGB")
    sw, sh = src.size
    scw = sw // 16 - 1
    sch = sh // 16 - 1
    nw = grid_cols * (cw + 1)
    nh = grid_rows * (ch + 1)
    atlas = Image.new("RGB", (nw, nh), (0, 0, 0))
    # ASCII 0..127 from the original bitmap, scaled into the larger cell.
    for frame in range(128):
        sx = (frame % 16) * (scw + 1)
        sy = (frame // 16) * (sch + 1)
        cell = src.crop((sx, sy, sx + scw, sy + sch))
        if cell.size != (cw, ch):
            cell = cell.resize((cw, ch), Image.Resampling.LANCZOS)
        dx = (frame % grid_cols) * (cw + 1)
        dy = (frame // grid_cols) * (ch + 1)
        atlas.paste(cell, (dx, dy))
    # GBK glyphs 128+
    fsize = min(cw, ch)
    font = ImageFont.truetype(font_path, fsize)
    for idx, pair in enumerate(pairs):
        frame = glyph_base + idx
        text = pair.decode("gb18030")
        mask = Image.new("L", (cw, ch), 0)
        d = ImageDraw.Draw(mask)
        bbox = font.getbbox(text)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        x = (cw - tw) // 2 - bbox[0]
        y = (ch - th) // 2 - bbox[1]
        d.text((x, y), text, font=font, fill=255)
        cell = Image.new("RGB", (cw, ch), (0, 0, 0))
        cell.paste((255, 255, 255), mask=mask)
        dx = (frame % grid_cols) * (cw + 1)
        dy = (frame // grid_cols) * (ch + 1)
        atlas.paste(cell, (dx, dy))
    out_path = os.path.join(out, name)
    atlas.save(out_path, "TGA")
    print(name, "cell", cw, ch, "size", atlas.size, "bytes", os.path.getsize(out_path))

# preview of the large Chinese font, frames 128..255
im = Image.open(os.path.join(out, "001font.tga"))
cy = (glyph_base // grid_cols) * (21 + 1)
prev = im.crop((0, cy, im.width, min(im.height, cy + 6 * (21 + 1))))
prev.save(os.path.join(out, "preview_chinese.png"))
print("preview", os.path.join(out, "preview_chinese.png"))
