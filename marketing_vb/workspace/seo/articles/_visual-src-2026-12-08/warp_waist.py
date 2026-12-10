"""Check-in figure for the fitness cover (2026-12-10 round): narrow the waist of fit-base.png a little.
Per row, the central torso segment of the alpha mask is resampled into a narrower segment around its
own centre; arms are untouched. Narrowing peaks at the waist line (y=665 in source px) and fades out
smoothly above and below, so the change is visible at feed size but stays small (no numbers, not a
before/after). Writes assets/fit-checkin.png."""
import numpy as np
from PIL import Image
K = 0.075                 # peak narrowing of the torso width at the waist line
Y_PEAK, Y_TOP, Y_BOT = 665, 575, 800
src = np.array(Image.open('assets/fit-base.png').convert('RGBA')).astype(float)
h, w, _ = src.shape
out = src.copy()
# premultiply for clean edge resampling
pm = src.copy(); pm[:, :, :3] *= pm[:, :, 3:4] / 255.0
res = pm.copy()
cx_img = w / 2
for y in range(Y_TOP, Y_BOT + 1):
    t = (y - Y_TOP) / (Y_PEAK - Y_TOP) if y <= Y_PEAK else (Y_BOT - y) / (Y_BOT - Y_PEAK)
    g = np.sin(np.clip(t, 0, 1) * np.pi / 2) ** 2
    s = 1 - K * g
    a = src[y, :, 3] > 8
    xs = np.where(a)[0]
    if len(xs) == 0: continue
    # segments
    segs = []; st = xs[0]
    for i in range(1, len(xs)):
        if xs[i] != xs[i - 1] + 1: segs.append((st, xs[i - 1])); st = xs[i]
    segs.append((st, xs[-1]))
    # torso = segment containing the image centre
    tor = [sg for sg in segs if sg[0] <= cx_img <= sg[1]]
    if not tor: continue
    L, R = tor[0]
    # neighbours (arms) bound the region we may rewrite
    left_lim = max([sg[1] for sg in segs if sg[1] < L], default=0) + 1
    right_lim = min([sg[0] for sg in segs if sg[0] > R], default=w - 1) - 1
    c = (L + R) / 2
    nL, nR = c - (c - L) * s, c + (R - c) * s
    row = np.zeros((w, 4))
    row[:] = pm[y]  # start from original (arms etc.)
    xd = np.arange(left_lim, right_lim + 1)
    xs_src = c + (xd - c) / s          # sample further out -> narrower torso
    inside = (xs_src >= L - 2) & (xs_src <= R + 2)
    for ch in range(4):
        vals = np.interp(xs_src, np.arange(w), pm[y, :, ch])
        row[xd, ch] = np.where(inside, vals, 0)
    res[y] = row
# un-premultiply
alpha = res[:, :, 3:4]
rgb = np.where(alpha > 0, res[:, :, :3] * 255.0 / np.maximum(alpha, 1e-6), 0)
outimg = np.concatenate([np.clip(rgb, 0, 255), np.clip(alpha, 0, 255)], axis=2).astype('uint8')
Image.fromarray(outimg, 'RGBA').save('assets/fit-checkin.png')
a2 = outimg[:, :, 3]
for y in (640, 665, 700, 740):
    xs = np.where(a2[y] > 128)[0]; print(y, 'alpha extents', xs.min(), xs.max())
