# Separate hand + phone from the smooth lilac background of Pexels 8217463 (crop used by the wellness cover).
import cv2, numpy as np, sys
im = cv2.imread('pexels-8217463-crop.jpg'); h, w = im.shape[:2]
lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
# fit a quadratic background model on a border band + known empty areas (top strip, left strip)
ys, xs = np.mgrid[0:h, 0:w]
samp = np.zeros((h, w), bool); samp[:120, :] = True; samp[:, :90] = True; samp[:300, 900:] = True
samp[:, 1150:] = False
A = np.stack([np.ones_like(xs), xs, ys, xs*xs, ys*ys, xs*ys], -1).reshape(-1, 6).astype(np.float64) / np.array([1, w, h, w*w, h*h, w*h])
bg = np.zeros_like(lab)
for c in range(3):
    coef, *_ = np.linalg.lstsq(A[samp.ravel()], lab[..., c].ravel()[samp.ravel()], rcond=None)
    bg[..., c] = (A @ coef).reshape(h, w)
d = np.sqrt(((lab - bg) ** 2).sum(-1))
fg = (d > 14).astype(np.uint8)
fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
n, lbl, st, _ = cv2.connectedComponentsWithStats(fg)
keep = np.zeros_like(fg)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 20000: keep[lbl == i] = 1
# fill holes (the white screen)
ff = keep.copy(); m = np.zeros((h+2, w+2), np.uint8); cv2.floodFill(ff, m, (5, 5), 1)
keep = keep | (1 - ff)
# grabcut refinement
gc = np.where(keep == 1, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8)
gc[cv2.erode(keep, np.ones((25, 25), np.uint8)) == 1] = cv2.GC_FGD
gc[cv2.dilate(keep, np.ones((25, 25), np.uint8)) == 0] = cv2.GC_BGD
bgm = np.zeros((1, 65)); fgm = np.zeros((1, 65))
cv2.grabCut(im, gc, None, bgm, fgm, 4, cv2.GC_INIT_WITH_MASK)
mask = np.where((gc == 1) | (gc == 3), 255, 0).astype(np.uint8)
mask = cv2.GaussianBlur(mask, (5, 5), 1.2)
rgba = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA); rgba[..., 3] = mask
cv2.imwrite('hand-phone-cutout.png', rgba)
prev = np.full_like(im, (255, 220, 200)); a = mask[..., None] / 255.0
cv2.imwrite('/tmp/cutout-preview.jpg', (im * a + prev * (1 - a)).astype(np.uint8))
print('ok', mask.mean() / 255)
