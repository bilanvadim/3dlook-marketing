# Screen content: front and side 3D figures from the body fat percentage article
# (Seedream 5.5 base image f-25, body-fat-percentage-merge-refresh/images/src/ai-v2/raw/f-25.webp),
# cut out of their grey studio background and set on a light grey screen inside the blank phone of the cutout.
import cv2, numpy as np
from PIL import Image, ImageFilter
# 1) cut the two figures out of the raw image
im = cv2.imread('bf-f-25-raw.webp'); h, w = im.shape[:2]
lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
ys, xs = np.mgrid[0:h, 0:w]
samp = np.zeros((h, w), bool); samp[:50, :] = True; samp[:, :120] = True; samp[:, -120:] = True; samp[:, 680:960] = True
A = np.stack([np.ones_like(xs), xs, ys, xs*xs, ys*ys, xs*ys], -1).reshape(-1, 6).astype(np.float64) / np.array([1, w, h, w*w, h*h, w*h])
bg = np.zeros_like(lab)
for c in range(3):
    coef, *_ = np.linalg.lstsq(A[samp.ravel()], lab[..., c].ravel()[samp.ravel()], rcond=None)
    bg[..., c] = (A @ coef).reshape(h, w)
d = np.sqrt(((lab - bg) ** 2).sum(-1))
fg = (d > 9).astype(np.uint8)
fg[(ys > 860) & (d < 30)] = 0  # floor shadows around the feet
fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
n, lbl, st, _ = cv2.connectedComponentsWithStats(fg)
keep = np.zeros_like(fg)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 15000: keep[lbl == i] = 1
holes = (1 - keep).astype(np.uint8); n2, l2, s2, _ = cv2.connectedComponentsWithStats(holes)
for i in range(1, n2):
    if s2[i, cv2.CC_STAT_AREA] < 2500: keep[l2 == i] = 1  # fill small holes only, keep the gap between the legs
gc = np.where(keep == 1, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8)
gc[cv2.erode(keep, np.ones((15, 15), np.uint8)) == 1] = cv2.GC_FGD
gc[cv2.dilate(keep, np.ones((21, 21), np.uint8)) == 0] = cv2.GC_BGD
cv2.grabCut(im, gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
mask = np.where((gc == 1) | (gc == 3), 255, 0).astype(np.uint8)
mask = cv2.GaussianBlur(mask, (3, 3), 0.8)
rgba = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA); rgba[..., 3] = mask
cv2.imwrite('bf-figures-cutout.png', rgba)
fig = Image.open('bf-figures-cutout.png')
front = fig.crop((150, 40, 680, 1000)); front = front.crop(front.getbbox())
side = fig.crop((960, 40, 1300, 1000)); side = side.crop(side.getbbox())
# 2) phone photo and its screen region (near-white, low-chroma pixels inside the screen box; finger and notch stay on top)
ph = Image.open('hand-phone-cutout.png').convert('RGBA'); P = np.array(ph).astype(np.int16)
x0, y0, x1, y1 = 380, 336, 760, 1118
r, g, b = P[..., 0], P[..., 1], P[..., 2]
scr = ((r > 215) & (g > 215) & (b > 215) & (np.abs(r - b) < 18)).astype(np.uint8)
box = np.zeros_like(scr); box[y0:y1, x0:x1] = 1; scr &= box
n, lbl, st, _ = cv2.connectedComponentsWithStats(scr); big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); scr = (lbl == big).astype(np.uint8)
scr = cv2.morphologyEx(scr, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
smask = Image.fromarray(scr * 255).filter(ImageFilter.GaussianBlur(0.8))
# 3) screen content: light grey studio gradient + figures + soft floor shadows
W, H = ph.size; layer = Image.new('RGBA', (W, H))
grad = np.zeros((H, W, 3), np.uint8)
t = np.clip((np.arange(H) - y0) / (y1 - y0), 0, 1)[:, None]
grad[:] = (np.array([236, 236, 238]) * (1 - t) + np.array([214, 214, 217]) * t)[:, None, :].astype(np.uint8)
layer = Image.fromarray(grad).convert('RGBA')
FH = 455; top = 505
def sc(im): return im.resize((round(im.width * FH / im.height), FH), Image.LANCZOS)
f, s = sc(front), sc(side)
gap = 10; total = f.width + gap + s.width; fx = 568 - total // 2
sh = Image.new('L', (W, H), 0)
from PIL import ImageDraw
dd = ImageDraw.Draw(sh)
for (xx, ww) in ((fx, f.width), (fx + f.width + gap, s.width)):
    dd.ellipse((xx + ww * 0.12, top + FH - 12, xx + ww * 0.88, top + FH + 12), fill=70)
sh = sh.filter(ImageFilter.GaussianBlur(7))
dark = Image.new('RGBA', (W, H), (60, 60, 66, 255)); dark.putalpha(sh)
layer.alpha_composite(dark)
layer.alpha_composite(f, (fx, top)); layer.alpha_composite(s, (fx + f.width + gap, top))
layer.putalpha(smask)
out = ph.copy(); out.alpha_composite(layer)
out.save('hand-phone-figures.png'); print('fig widths', f.width, s.width, 'total', total, 'x', fx)
