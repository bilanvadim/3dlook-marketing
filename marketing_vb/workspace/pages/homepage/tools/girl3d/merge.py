"""Kristina's girl as one 3D model: the Tripo body (from her full picture) with the Tripo head (from a 4x crop of her
head, which keeps her face). Both are placed by their front projection onto her picture; the head's neck is morphed onto
the body's neck over a band of picture rows, then the body is cut below the band's bottom and the head above it."""
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import glb, glbw

body = glb.read(sys.argv[1])[0]; head = glb.read(sys.argv[2])[0]; out = sys.argv[3]
R_TOP, R_BOT = float(sys.argv[4]) if len(sys.argv) > 4 else 330, float(sys.argv[5]) if len(sys.argv) > 5 else 355

# picture px = (-z*s + cx, -y*s + cy); Tripo fills its unit box with the subject, so the bbox gives the fit
Pb = body['P']; y0, y1, z0, z1 = Pb[:, 1].min(), Pb[:, 1].max(), Pb[:, 2].min(), Pb[:, 2].max()
sb = ((1605 - 101) / (y1 - y0) + (846 - 90) / (z1 - z0)) / 2; cxb = 90 + z1 * sb; cyb = 101 + y1 * sb
Ph = head['P']; hy0, hy1, hz0, hz1 = Ph[:, 1].min(), Ph[:, 1].max(), Ph[:, 2].min(), Ph[:, 2].max()
sh = 290 / (hz1 - hz0); cxh = 340 + hz1 * sh; cyh = 400 + hy0 * sh
k = sh / sb
print('body s %.1f (h %.1f w %.1f)  head s %.1f  k %.4f' % (sb, (1605 - 101) / (y1 - y0), (846 - 90) / (z1 - z0), sh, k))
H = np.empty_like(Ph)
H[:, 0] = Ph[:, 0] * k
H[:, 1] = (cyb - cyh + Ph[:, 1] * sh) / sb
H[:, 2] = (cxb - cxh + Ph[:, 2] * sh) / sb
ytop, ybot = (cyb - R_TOP) / sb, (cyb - R_BOT) / sb

def ring(P, y, h=.0015, nb=96):
    m = np.abs(P[:, 1] - y) < h; Q = P[m][:, [0, 2]]
    c = (Q.max(0) + Q.min(0)) / 2; d = Q - c; th = np.arctan2(d[:, 1], d[:, 0]); r = np.hypot(d[:, 0], d[:, 1])
    b = ((th + np.pi) / (2 * np.pi) * nb).astype(int) % nb; prof = np.zeros(nb)
    for i in range(nb):
        v = r[b == i]; prof[i] = np.percentile(v, 95) if len(v) else np.nan
    ok = ~np.isnan(prof); prof = np.interp(np.arange(nb), np.arange(nb)[ok], prof[ok], period=nb)
    prof = np.convolve(np.r_[prof[-3:], prof, prof[:3]], np.ones(7) / 7, 'valid')
    return c, prof, m.sum()

# depth: the head's neck centred on the body's neck over the band
ys = np.linspace(ybot, ytop, 6)
cb = np.array([ring(Pb, y)[0] for y in ys]); ch = np.array([ring(H, y)[0] for y in ys])
dx = (cb[:, 0] - ch[:, 0]).mean(); H[:, 0] += dx
print('neck centre diff x %.4f (shift)  z %s' % (dx, np.round(cb[:, 1] - ch[:, 1], 4)))
for y in ys:
    cB, pB, nB = ring(Pb, y); cH, pH, nH = ring(H, y)
    print('  y %.4f  body r %.4f..%.4f (%d)  head r %.4f..%.4f (%d)' % (y, pB.min(), pB.max(), nB, pH.min(), pH.max(), nH))

# morph: inside the band the head's neck goes onto the body's (centre and radius per angle), fully at the bottom
nb = 96; band = (H[:, 1] >= ybot - .002) & (H[:, 1] <= ytop)
idx = np.where(band)[0]
Ys = np.linspace(ybot - .002, ytop, 24); prof = [(ring(Pb, y), ring(H, y)) for y in Ys]
for i in idx:
    y = H[i, 1]; j = min(int((y - Ys[0]) / (Ys[1] - Ys[0])), len(Ys) - 2); t = (y - Ys[j]) / (Ys[1] - Ys[0])
    (cB0, pB0, _), (cH0, pH0, _) = prof[j]; (cB1, pB1, _), (cH1, pH1, _) = prof[j + 1]
    cB = cB0 * (1 - t) + cB1 * t; cH = cH0 * (1 - t) + cH1 * t
    d = H[i, [0, 2]] - cH; th = np.arctan2(d[1], d[0]); bi = int((th + np.pi) / (2 * np.pi) * nb) % nb
    rB = pB0[bi] * (1 - t) + pB1[bi] * t; rH = pH0[bi] * (1 - t) + pH1[bi] * t
    w = np.clip((ytop - y) / (ytop - ybot), 0, 1); w = w * w * (3 - 2 * w)
    tgt = cB + d * (rB / max(rH, 1e-6))
    H[i, [0, 2]] = H[i, [0, 2]] * (1 - w) + tgt * w

def keep(P, F, sel):
    m = sel[F].all(1); F = F[m]; used = np.unique(F); remap = -np.ones(len(P), np.int64); remap[used] = np.arange(len(used))
    return used, remap[F]
ub, Fb = keep(Pb, body['F'], Pb[:, 1] < ybot + .0006)
uh, Fh = keep(H, head['F'], H[:, 1] > ybot - .0006)
prims = [dict(P=Pb[ub], F=Fb, UV=body['UV'][ub], tex=body['tex'], name='body'), dict(P=H[uh], F=Fh, UV=head['UV'][uh], tex=head['tex'], name='head')]
print('body tris %d  head tris %d' % (len(Fb), len(Fh)))
glbw.write(out, prims)
np.savez(out + '.fit.npz', sb=sb, cxb=cxb, cyb=cyb, ybot=ybot, ytop=ytop)
