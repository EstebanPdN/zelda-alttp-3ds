import sys, os, json
from hud_tables import ITEMS, G

sys.path.insert(0, '.')
import util
from util import get_words
import sprite_sheets, tables
from PIL import Image
import numpy as np

util.load_rom(sys.argv[1])
OUT = sys.argv[2]

# --- decode HUD 2bpp tile sheets: sets 106,107,105 -> tile ids 0x000-0x17F, pixel values 0..3
sheets = []
for s in (106, 107, 105):
    data = sprite_sheets.decode_2bit_tileset(s, height=64, base=0)
    sheets.append(np.frombuffer(bytes(data), np.uint8).reshape(64,128))
tiles_img = np.concatenate(sheets, axis=0)   # 192x128 = 24 rows x 16 cols of 8x8
def tile_px(idx):
    r, c = idx // 16, idx % 16
    return tiles_img[r*8:(r+1)*8, c*8:(c+1)*8]

hud_pal = get_words(0x9BD660, 64)  # 16 groups of 4 (entry 0 unused/transparent)
def col(group, pix):
    w = hud_pal[group*4 + pix]
    r, g, b = w & 31, (w>>5)&31, (w>>10)&31
    return ((r<<3)|(r>>2), (g<<3)|(g>>2), (b<<3)|(b>>2), 255)

def draw_tile(canvas, x, y, v):
    t = tile_px(v & 0x3ff).copy()
    if v & 0x4000: t = t[:, ::-1]
    if v & 0x8000: t = t[::-1, :]
    p = (v >> 10) & 7
    for yy in range(8):
        for xx in range(8):
            pix = t[yy,xx]
            if pix: canvas[y+yy, x+xx] = col(p, pix)

def strip_bg(c):
    # remove near-black background connected to the icon border
    dark = (c[...,3] > 0) & (c[...,:3].astype(int).sum(axis=2) < 60)
    seen = np.zeros((16,16), bool)
    stack = [(y,x) for y in range(16) for x in (0,15)] + [(y,x) for y in (0,15) for x in range(16)]
    while stack:
        y,x = stack.pop()
        if y<0 or y>15 or x<0 or x>15 or seen[y,x] or not dark[y,x]: continue
        seen[y,x] = True
        stack += [(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    c[seen] = 0
    return c

def icon16(vs):   # 4 tilemap words: TL,TR,BL,BR
    c = np.zeros((16,16,4), np.uint8)
    draw_tile(c, 0,0, vs[0]); draw_tile(c, 8,0, vs[1])
    draw_tile(c, 0,8, vs[2]); draw_tile(c, 8,8, vs[3])
    return strip_bg(c)

# pack icons16 sheet
keys = []
for name, lv in ITEMS.items():
    for i, vs in enumerate(lv):
        keys.append((f'{name}_{i}', vs))
COLS = 10
rows = (len(keys)+COLS-1)//COLS
sheet = np.zeros((rows*16, COLS*16, 4), np.uint8)
manifest = {}
for i,(k,vs) in enumerate(keys):
    r,c = i//COLS, i%COLS
    sheet[r*16:(r+1)*16, c*16:(c+1)*16] = icon16(vs)
    manifest[k] = [c, r]
Image.fromarray(sheet).save(os.path.join(OUT,'icons.png'))
json.dump({'cols':COLS,'cell':16,'map':manifest}, open(os.path.join(OUT,'icons.json'),'w'))

gk = list(G.keys())
COLS2 = 12
rows2 = (len(gk)+COLS2-1)//COLS2
gs = np.zeros((rows2*8, COLS2*8, 4), np.uint8)
gman = {}
for i,k in enumerate(gk):
    r,c = i//COLS2, i%COLS2
    draw_tile(gs, c*8, r*8, G[k])
    gman[k] = [c, r]
Image.fromarray(gs).save(os.path.join(OUT,'glyphs.png'))
json.dump({'cols':COLS2,'cell':8,'map':gman}, open(os.path.join(OUT,'glyphs.json'),'w'))
print('icons:', len(keys), 'glyphs:', len(gk))
