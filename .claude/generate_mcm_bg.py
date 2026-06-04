"""
G.A.M.M.A. MCM texture generator
==================================
Produces two DDS files:

1. ui_mcm_background_gamma.dds  (1024x512)
   Dark military green-grey two-zone background for the MCM panel.

2. ui_mcm_row_btn.dds  (256x128)
   Four sidebar row button states (each 194x22px) with a coloured LED strip
   on the left edge.  Referenced by textures_descr/ui_gamma_mcm.xml as
   gamma_mcm_row_e / _d / _h / _t.

Row button layout (within the 256x128 DDS):
   y=  0..21   _e  unselected   dark, dim LED
   y= 22..43   _d  disabled     same as _e
   y= 44..65   _h  hover        slightly lighter + brighter LED
   y= 66..87   _t  selected     medium green body + bright LED

LED indicator: 4px wide vertical stripe at x=0..3, spanning full row height.
Body: x=4..193 solid colour fill.
"""

import os, sys, struct
import numpy as np
from PIL import Image, ImageFilter

# ── Paths ──────────────────────────────────────────────────────────────────
SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
GAMMA_ROOT  = os.path.dirname(SCRIPT_DIR)
OUT_DIR     = os.path.join(GAMMA_ROOT, "mods", "G.A.M.M.A. MCM Groups",
                            "gamedata", "textures", "ui")
os.makedirs(OUT_DIR, exist_ok=True)

# ── DDS writer ─────────────────────────────────────────────────────────────
def write_dds(path, arr_u8):
    """Write uint8 RGB array as uncompressed 24-bit BGR DDS."""
    H, W = arr_u8.shape[:2]
    bgr   = arr_u8[:, :, ::-1]
    DDSD_CAPS=1; DDSD_HEIGHT=2; DDSD_WIDTH=4; DDSD_PITCH=8; DDSD_PF=0x1000
    DDPF_RGB=0x40; DDSCAPS_TEXTURE=0x1000
    def p(*v): return struct.pack(f"<{len(v)}I", *v)
    hdr = (p(124) + p(DDSD_CAPS|DDSD_HEIGHT|DDSD_WIDTH|DDSD_PITCH|DDSD_PF)
           + p(H, W, W*3, 0, 1) + b"\x00"*44
           + p(32) + p(DDPF_RGB) + p(0) + p(24)
           + p(0x00FF0000) + p(0x0000FF00) + p(0x000000FF) + p(0)
           + p(DDSCAPS_TEXTURE) + p(0,0,0,0))
    assert len(hdr) == 124
    with open(path, "wb") as f:
        f.write(b"DDS "); f.write(hdr); f.write(bgr.tobytes())
    print(f"DDS : {path}  ({os.path.getsize(path)//1024} KB)")


# ══════════════════════════════════════════════════════════════════════════
# 1.  BACKGROUND  (1024 x 512)
# ══════════════════════════════════════════════════════════════════════════
BW, BH      = 1024, 512
MCM_W, MCM_H = 923.0, 676.0
SX, SY       = BW/MCM_W, BH/MCM_H

# Sidebar / separator boundary
SEP_LEFT = int(220/MCM_W * BW)   # ~244
SEP_W    = 4

# -- colours (float 0..1) --
# Dark military green-grey palette matching STALKER's aesthetic
C_SIDEBAR  = np.array([ 7, 12,  7], np.float32)/255   # #070C07
C_CONTENT  = np.array([ 9, 15,  9], np.float32)/255   # #090F09
C_SEP      = np.array([40, 90, 25], np.float32)/255   # #285A19 olive glow
C_TOP_TINT = np.array([18, 38, 12], np.float32)/255   # top-edge brightening

CAP_Y_MCM = [44, 404]

bg = np.zeros((BH, BW, 3), np.float32)
bg[:, :SEP_LEFT]           = C_SIDEBAR
bg[:, SEP_LEFT + SEP_W:]   = C_CONTENT

# Separator glow (olive green)
for i in range(SEP_W):
    t    = i / max(SEP_W-1, 1)
    base = C_SIDEBAR*(1-t) + C_CONTENT*t
    glow = np.exp(-(i**2)/(SEP_W*1.5))
    bg[:, SEP_LEFT+i] = np.clip(base + C_SEP*glow*0.9, 0, 1)
for s in range(1, 12):
    fade = np.exp(-(s**2)/10.0)*0.28
    xl, xr = SEP_LEFT-s, SEP_LEFT+SEP_W+s
    if xl >= 0:  bg[:, xl] = np.clip(bg[:, xl] + C_SEP*fade, 0, 1)
    if xr < BW:  bg[:, xr] = np.clip(bg[:, xr] + C_SEP*fade, 0, 1)

# Vertical gradient + top tint
y_t = np.linspace(1.08, 0.92, BH, np.float32)[:, None, None]
bg  = np.clip(bg*y_t, 0, 1)
top = np.linspace(0.20, 0.0, 50, np.float32)[:, None, None]
bg[:50] = np.clip(bg[:50] + top*C_TOP_TINT, 0, 1)

# Diagonal hatch on sidebar
yx   = np.indices((BH, SEP_LEFT))
diag = (yx[0]+yx[1]) % 8
bg[:, :SEP_LEFT][diag==0] = np.clip(bg[:, :SEP_LEFT][diag==0] + 5/255, 0, 1)
bg[:, :SEP_LEFT][diag==4] = np.clip(bg[:, :SEP_LEFT][diag==4] - 3/255, 0, 1)

# Scan-lines + noise
bg[::4] = np.clip(bg[::4] - 3/255, 0, 1)
rng = np.random.default_rng(42)
bg  = np.clip(bg + rng.uniform(-9/255, 9/255, bg.shape).astype(np.float32), 0, 1)

# Cap divider lines
for cy in CAP_Y_MCM:
    ty = max(0, int(cy*SY)-1)
    bg[ty, :SEP_LEFT+SEP_W] = np.clip(bg[ty,:SEP_LEFT+SEP_W]*0.6 + C_SEP*0.25, 0, 1)

bg_u8 = (np.clip(bg, 0, 1)*255).astype(np.uint8)
Image.fromarray(bg_u8, "RGB").save(os.path.join(OUT_DIR, "ui_mcm_background_gamma.png"))
write_dds(os.path.join(OUT_DIR, "ui_mcm_background_gamma.dds"), bg_u8)


# ══════════════════════════════════════════════════════════════════════════
# 2.  ROW BUTTON STATES  (256 x 128)
#     Each state occupies rows y=0/22/44/66  height=22  width used=194
#     LED indicator: x=0..3 (4px wide), full row height
#     Body:          x=4..193 (190px)
# ══════════════════════════════════════════════════════════════════════════
RW, RH   = 256, 128
ROW_W    = 194   # content-area width (tree 208 - right_ident 14)
ROW_H    = 22    # matches btn_list height

# State definitions: (y_start, body_rgb, led_rgb)
STATES = [
    (  0, (18, 26, 15), ( 38,  72, 24)),   # _e  unselected  dark body / dim olive LED
    ( 22, (18, 26, 15), ( 38,  72, 24)),   # _d  disabled    same as _e
    ( 44, (30, 44, 22), ( 72, 130, 42)),   # _h  hover       lighter body / mid green LED
    ( 66, (50, 80, 35), (110, 200, 55)),   # _t  selected    green body / bright LED
]

row_img = np.zeros((RH, RW, 3), np.uint8)

for y0, body_rgb, led_rgb in STATES:
    y1 = y0 + ROW_H
    # Body fill
    row_img[y0:y1, 4:ROW_W] = body_rgb
    # LED (4px wide vertical stripe)
    row_img[y0:y1, 0:4] = led_rgb
    # 1px inner glow at LED right edge (blend LED into body)
    blend = tuple((l*6 + b*2)//8 for l, b in zip(led_rgb, body_rgb))
    row_img[y0:y1, 4:5] = blend
    # Subtle top highlight on body (1px lighter row at top)
    top_c = tuple(min(255, c+14) for c in body_rgb)
    row_img[y0:y0+1, 4:ROW_W] = top_c
    # Subtle bottom shadow (1px darker at bottom)
    bot_c = tuple(max(0, c-10) for c in body_rgb)
    row_img[y1-1:y1, 4:ROW_W] = bot_c

Image.fromarray(row_img, "RGB").save(os.path.join(OUT_DIR, "ui_mcm_row_btn.png"))
write_dds(os.path.join(OUT_DIR, "ui_mcm_row_btn.dds"), row_img)

print("Done.")
