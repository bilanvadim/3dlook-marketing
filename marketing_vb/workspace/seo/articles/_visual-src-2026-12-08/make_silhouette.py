"""Flat 'body outline' figure for GLP-1 image 1 (2026-12-10 round, Asel minor note: a realistic 3D render
can read as FitXpress output; her brief asked for a silhouette). Uses only the alpha mask of
assets/glp-base2.png: translucent gradient fill, soft inner shading from the distance to the edge, and a
light rim. Writes assets/glp-silhouette.png (same size as the source, so gen_glpsites.py geometry holds)."""
import sys
import numpy as np
from PIL import Image, ImageFilter
src = Image.open('assets/glp-base2.png').convert('RGBA')
a = np.array(src)[:, :, 3].astype(float) / 255.0
h, w = a.shape
mask = Image.fromarray((a * 255).astype('uint8'))
# distance-to-edge proxy: blurred mask (inside values near 1 far from edges)
inner = np.array(mask.filter(ImageFilter.GaussianBlur(26))).astype(float) / 255.0
edge = np.clip((1 - inner) * a * 2.2, 0, 1)            # high near the outline, inside the body
rim = np.array(mask.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1.6))).astype(float) / 255.0
rim = np.clip(rim * 3.5, 0, 1)
y = np.linspace(0, 1, h)[:, None]
NEUTRAL = '--neutral' in sys.argv   # 2026-12-11 round 3 (Asel): white/light grey outline, rings carry the accent
top = np.array([246, 247, 250.]) if NEUTRAL else np.array([177, 189, 255.])
bot = np.array([205, 210, 222.]) if NEUTRAL else np.array([79, 109, 255.])
fill = top[None, None, :] * (1 - y[..., None]) + bot[None, None, :] * y[..., None]
fill = np.broadcast_to(fill, (h, w, 3)).copy()
# lighten towards the edge (glass rim feel)
fill = fill * (1 - edge[..., None] * 0.5) + 255 * edge[..., None] * 0.5
alpha = a * ((0.86 if NEUTRAL else 0.30) + (0.12 if NEUTRAL else 0.45) * edge) + rim * 0.9
alpha = np.clip(alpha, 0, 1)
rgb = fill * (1 - rim[..., None]) + np.array([236, 239, 255.]) * rim[..., None]
out = np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype('uint8')
Image.fromarray(out, 'RGBA').save('assets/glp-silhouette-neutral.png' if NEUTRAL else 'assets/glp-silhouette.png')
print('ok', out.shape)
