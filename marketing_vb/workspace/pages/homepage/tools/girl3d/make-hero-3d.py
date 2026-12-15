#!/usr/bin/env python3
"""Homepage hero v5.5: Kristina's girl as a real 3D model on the page.

Takes the 3D girl (girl-3d-2026-12-14/girl-3d.glb: Tripo3D body + her own head, see merge.py), puts it in the page's
model space (her Figma picture's px / 1000 around the picture centre, facing the viewer: at rest the model covers her
picture), decimates it for the page (UVs and textures kept, decim_uv.py), compresses it with gltfpack (meshopt), and
measures it: tape rings (convex hull of each section, as a tape lies), wrist and ring-finger rings, card anchors, girths,
weight from volume. Also lays the surface dots for the assemble-in and the cursor.

usage: make-hero-3d.py <girl-3d.glb> <page dir> [body tris] [head tris]      env GLTFPACK = path to gltfpack (npm gltfpack@1.3.0)
writes <page dir>/hero-girl-3d.glb and <page dir>/hero-girl-3d.json
"""
import sys, os, json, base64, subprocess
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import glb, glbw, slicing
from decim_uv import decim

SB, CXB, CYB = 1533.904, 467.4806, 853.1786            # the body's fit onto her picture (merge.py): col = -z*SB + CXB, row = -y*SB + CYB
W, H = 941, 1672                                        # her Figma picture (src/girl-figma-5837-5853.png)
HEIGHT_CM, AGE, RHO, FAT = 167, 30, 1.01, .26           # the example woman on the cards; body fat % is illustrative
page = lambda P: np.c_[-P[:, 2] * SB + CXB, -P[:, 1] * SB + CYB, P[:, 0] * SB]       # col, row (px), depth toward the viewer (px)
model = lambda Q: np.c_[(Q[:, 0] - W / 2) / 1000, -(Q[:, 1] - H / 2) / 1000, Q[:, 2] / 1000]

src, out = sys.argv[1], sys.argv[2]
TB = int(sys.argv[3]) if len(sys.argv) > 3 else 150000
TH = int(sys.argv[4]) if len(sys.argv) > 4 else 50000
parts = glb.read(src)
body, head = decim(parts[0], TB, 'body'), decim(parts[1], TH, 'head')
head['tex'] = head['tex'].resize((2048, 2048), Image.LANCZOS)          # the face is never zoomed; the hands are (body texture stays 4096)
for m in (body, head): m['Q'] = page(m['P'])
raw = os.path.join(out, '.hero-girl-3d.raw.glb')
glbw.write(raw, [dict(P=model(m['Q']), F=m['F'], UV=m['UV'], tex=m['tex'], name=m['name']) for m in (body, head)], quality=82, webp=True)
subprocess.run([os.environ.get('GLTFPACK', 'gltfpack'), '-i', raw, '-o', os.path.join(out, 'hero-girl-3d.glb'), '-cc', '-vt', '14', '-km', '-kn'], check=True)
os.remove(raw)

# ---------- measuring: sections of the welded meshes (the glTF mesh is split along its UV seams) ----------
Pb, Fb = slicing.weld(body['Q'], body['F'], 1e-3); Ph, Fh = slicing.weld(head['Q'], head['F'], 1e-3)
CM = HEIGHT_CM / (Pb[:, 1].max() - Ph[:, 1].min())     # cm per picture px at her height
UP = np.array([0, 1., 0])
def hsec(row, near=None, clip=None, M=(Pb, Fb)):
    L = slicing.section(*M, np.array([0, row, 0.]), UP)
    if clip is None: return slicing.nearest(L, np.array(near, float))
    l = np.concatenate(L); return l[(l[:, 0] > clip[0]) & (l[:, 0] < clip[1])]
inch = lambda l, n=UP: slicing.tape(l, n) * CM / 2.54
rings, meas = {}, {}
def ring(k, l, n, unit='in'):
    rings[k] = {'pts': np.round(slicing.resample(slicing.hull_loop(l, n), 160), 1).tolist(), 'c': np.round(l.mean(0), 1).tolist()}
    v = slicing.tape(l, n) * CM; meas[k] = round(v / 2.54, 1) if unit == 'in' else round(v * 10 * 2) / 2

torso = hsec(552, near=[470, 552, 0]); clip = (torso[:, 0].min() - 3, torso[:, 0].max() + 3)
rows = np.arange(470, 561, 5); b = rows[np.argmax([inch(hsec(r, clip=clip)) for r in rows])]
ring('bust', hsec(b, clip=clip), UP); ring('underbust', hsec(b + 70, near=[470, b + 70, 0]), UP)
rows = np.arange(600, 761, 5); w = rows[np.argmin([inch(hsec(r, near=[470, r, 0])) for r in rows])]; ring('waist', hsec(w, near=[470, w, 0]), UP)
rows = np.arange(800, 896, 5); hp = rows[np.argmax([inch(hsec(r, near=[470, r, 0])) for r in rows])]; ring('hips', hsec(hp, near=[470, hp, 0]), UP)
ring('neck', hsec(335, near=[476, 335, -7], M=(Ph, Fh)), UP)
crotch = next(r for r in range(880, 960, 2) if len([l for l in slicing.section(Pb, Fb, np.array([0, r, 0.]), UP) if abs(l.mean(0)[0] - 470) < 150 and len(l) > 100]) >= 2)
ring('thigh', hsec(crotch + 12, near=[558, crotch + 12, 0]), UP)
rows = np.arange(1150, 1251, 5); kn = rows[np.argmin([inch(hsec(r, near=[556, r, -30])) for r in rows])]; ring('knee', hsec(kn, near=[556, kn, -30]), UP)
rows = np.arange(1430, 1511, 5); an = rows[np.argmin([inch(hsec(r, near=[571, r, -45])) for r in rows])]; ring('ankle', hsec(an, near=[571, an, -45]), UP)

def arm(A, B):
    """Centres along an arm (planes across it), then sections across the arm's own local direction."""
    A, B = np.array(A, float), np.array(B, float); d0 = (B - A) / np.linalg.norm(B - A)
    ts = np.round(np.arange(-.05, 1.3, .01), 2); C = {}
    for t in ts:
        p = A + t * (B - A); L = [l for l in slicing.section(Pb, Fb, p, d0) if np.linalg.norm(l.mean(0) - p) < 60]
        if L: C[t] = slicing.nearest(L, p).mean(0)
    def at(t):
        t = round(t, 2); d = C[round(t + .05, 2)] - C[round(t - .05, 2)]; d /= np.linalg.norm(d)
        L = slicing.section(Pb, Fb, C[t], d); return slicing.nearest(L, C[t]), d
    return at, (A, B, d0)
armL, _ = arm([639, 540, -39], [804, 880, 18])          # her left arm, on the right of the screen: the Mobile Tailor rings
ring('upper_arm', *armL(.12))
te = max(np.arange(.32, .45, .01), key=lambda t: slicing.tape(*armL(t))); ring('elbow', *armL(te))
armR, (A, B, d0) = arm([299, 540, -30], [133, 880, 35])  # her right arm, on the left of the screen: AI Wrist and Finger
tw = min(np.arange(.72, .91, .01), key=lambda t: slicing.tape(*armR(t))); ring('wrist', *armR(tw), unit='mm')
# the ring finger: just past the webbing the hand splits into fingers; sorted back (little finger) to front (index), it is the second
def fingers(t, d=d0, c=None):
    p = A + t * (B - A) if c is None else c
    L = [l for l in slicing.section(Pb, Fb, p, d) if np.linalg.norm(l.mean(0) - p) < 60 and len(l) > 12]
    return sorted(L, key=lambda l: l.mean(0)[2])
f1 = fingers(1.15)[1].mean(0)                           # further down the little finger ends: follow the ring finger by position
f2 = min((l.mean(0) for l in fingers(1.21)), key=lambda c: np.linalg.norm(c - f1)); fd = (f2 - f1) / np.linalg.norm(f2 - f1)
fc = f1 + (f2 - f1) * .55                                # on the base phalanx, where a ring sits
L = [l for l in slicing.section(Pb, Fb, fc, fd) if len(l) > 12]; ring('finger', slicing.nearest(L, fc), fd, unit='mm')
rings['wrist']['axis'] = np.round(-armR(tw)[1], 4).tolist(); rings['finger']['axis'] = np.round(-fd, 4).tolist()   # toward the shoulder
print('ring finger', np.round(f1, 1), np.round(f2, 1), 'tape mm', meas['finger'])
print('rows bust %d waist %d hips %d crotch %d knee %d ankle %d · arm t elbow %.2f wrist %.2f' % (b, w, hp, crotch, kn, an, te, tw))

# weight from the volume (both parts; their open necks face each other and cancel), BMI, BMR (Mifflin-St Jeor)
vol = lambda P, F: abs(np.einsum('ij,ij->i', P[F[:, 0]], np.cross(P[F[:, 1]], P[F[:, 2]])).sum() / 6)
kg = (vol(Pb, Fb) + vol(Ph, Fh)) * CM ** 3 * RHO / 1000
meas.update(height_cm=HEIGHT_CM, kg=round(kg, 1), bmi=round(kg / (HEIGHT_CM / 100) ** 2, 1), bmr=round(10 * kg + 6.25 * HEIGHT_CM - 5 * AGE - 161),
            fat_pct=FAT * 100, fat_lb=round(kg * FAT * 2.20462, 1), lean_lb=round(kg * (1 - FAT) * 2.20462, 1))
print(json.dumps(meas))

# ---------- card anchors (picture px + depth) ----------
def front(col, row, r=4):
    m = (abs(Pb[:, 0] - col) < r) & (abs(Pb[:, 1] - row) < r); return [round(float(col), 1), round(float(row), 1), round(float(Pb[m, 2].max()), 1)]
bl = hsec(b, clip=clip); apex = bl[bl[:, 0] < 460][np.argmax(bl[bl[:, 0] < 460][:, 2])]
hl = hsec(872, near=[470, 872, 0])
anchors = {'sternum': front(470, 560), 'navel': front(470, 705), 'hips': front(hl[:, 0].max() - 25, 872), 'bust': front(apex[0], b),
           'upper_arm': rings['upper_arm']['c'], 'wrist': rings['wrist']['c'], 'finger': rings['finger']['c']}

# ---------- surface dots: the texture's own brightness, a little off the surface ----------
rng = np.random.default_rng(7)
def dots(m, n):
    Q, F = m['Q'], m['F']; a = np.linalg.norm(np.cross(Q[F[:, 1]] - Q[F[:, 0]], Q[F[:, 2]] - Q[F[:, 0]]), axis=1) / 2
    tri = rng.choice(len(F), n, p=a / a.sum()); s, r2 = np.sqrt(rng.random(n)), rng.random(n); wb = np.c_[1 - s, s * (1 - r2), s * r2]
    pos = (Q[F[tri]] * wb[:, :, None]).sum(1); uv = (m['UV'][F[tri]] * wb[:, :, None]).sum(1)
    nrm = -glbw.vnormals(Q, F)[F[tri]].sum(1); nrm /= np.maximum(np.linalg.norm(nrm, axis=1), 1e-9)[:, None]   # page() mirrors: flip
    tex = np.asarray(m['tex'].convert('L'), np.float32) / 255; th, tw_ = tex.shape
    br = tex[np.clip((uv[:, 1] * th).astype(int), 0, th - 1), np.clip((uv[:, 0] * tw_).astype(int), 0, tw_ - 1)]
    return pos + nrm * 1.2, br
pa, ba = dots(body, 22000); pb, bb = dots(head, 4000)
pos, br = np.vstack([pa, pb]), np.r_[ba, bb]
zr = [float(np.floor(pos[:, 2].min())), float(np.ceil(pos[:, 2].max()))]
q = np.c_[pos[:, 0] / W, pos[:, 1] / H, (pos[:, 2] - zr[0]) / (zr[1] - zr[0])]
q = np.round(np.clip(q, 0, 1) * 65535 - 32768).astype('<i2')
bright = np.round(np.clip(br ** .8 * 1.15, 0, 1) * 255).astype(np.uint8)
J = {'girl': {'w': W, 'h': H, 'count': len(pos), 'zr': zr, 'dots': base64.b64encode(q.tobytes()).decode(), 'bright': base64.b64encode(bright.tobytes()).decode(),
              'anchors': anchors, 'rings': rings, 'meas': meas,
              'source': 'Tripo3D image-to-3D from Kristina Figma picture (body) + 4x head crop (head), merged; tools/girl3d/make-hero-3d.py'}}
json.dump(J, open(os.path.join(out, 'hero-girl-3d.json'), 'w'), separators=(',', ':'))
print('glb', os.path.getsize(os.path.join(out, 'hero-girl-3d.glb')), 'json', os.path.getsize(os.path.join(out, 'hero-girl-3d.json')))
