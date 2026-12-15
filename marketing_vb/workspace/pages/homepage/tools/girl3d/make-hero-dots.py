#!/usr/bin/env python3
"""Homepage hero v5.6: Kristina's girl made of dots, as in her Figma picture (a black body, white dots in rows that follow
the body, finer on the face and the hand).

The dots are cut from the full-resolution 3D girl (Tripo3D body + her own head, merge.py): rows are plane sections of the
mesh (horizontal through the torso, legs and head; across each arm along the arm), and along each section a dot every
`pitch` of arc length, counted from the section's front-most point, so the dots also line up in columns. Where rows leave
gaps (tops of shoulders, head, feet, fingertips, where the arm meets the shoulder) a gap pass adds dots at the same spacing.

Her right hand is what AI Wrist and Finger fly in to, so the right forearm and hand carry finer rows: level 1 (half the
spacing) and level 2 (a quarter), nested in the level-0 grid; the page shows them only as the camera comes in, so the dots
keep the same size and spacing on screen at every stop. The face rows run at half the body spacing (as in her picture).

Also writes a dark occluder (the body, decimated, shrunk a little inside the dots): the page draws it first, so dots on the
far side are hidden and the logos behind her stay behind her.

usage: make-hero-dots.py <full-res girl glb> <page dir> <measures json from make-hero-3d.py> <tag> <pitch px> <occ body> <occ hand> <occ head>
       e.g. ... '' 3.5 60000 12000 10000   (desktop)   ... -m 4.5 26000 6000 5000   (phones)
writes <page dir>/hero-girl-dots<tag>.glb, and with tag '' also <page dir>/hero-girl-dots.json (measures, rings, anchors)
env GLTFPACK = path to gltfpack (npm gltfpack@1.3.0)
"""
import sys, os, json, struct, subprocess, time
import numpy as np
from PIL import Image, ImageFilter
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import fast_simplification
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import glb

SB, CXB, CYB = 1533.904, 467.4806, 853.1786
W, H = 941, 1672
page = lambda P: np.c_[-P[:, 2] * SB + CXB, -P[:, 1] * SB + CYB, P[:, 0] * SB]
model = lambda Q: np.c_[(Q[:, 0] - W / 2) / 1000, -(Q[:, 1] - H / 2) / 1000, Q[:, 2] / 1000]
ARM_R = (np.array([299, 540, -30.]), np.array([133, 880, 35.]))      # her right arm (screen left): AI Wrist and Finger
ARM_L = (np.array([639, 540, -39.]), np.array([804, 880, 18.]))      # her left arm (screen right)
T1, T2 = .40, .70                                                     # right arm: forearm from T1 (level 1), hand from T2 (level 2)

src, out, measj, tag = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
H0 = float(sys.argv[5]); OB, OHAND, OHEAD = int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
rng = np.random.default_rng(5)
t00 = time.time()
log = lambda *a: print('%5.0fs' % (time.time() - t00), *a, flush=True)

def weld(P, F, tol=1e-3):
    k = np.round(P / tol).astype(np.int64)
    _, first, inv = np.unique(k, axis=0, return_index=True, return_inverse=True)
    return first, inv.reshape(-1)

def vnormals(M, F):
    fn = np.cross(M[F[:, 1]] - M[F[:, 0]], M[F[:, 2]] - M[F[:, 0]]); N = np.zeros_like(M)
    for k in range(3): np.add.at(N, F[:, k], fn)
    return N / np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]

def prep(part, name):
    """Welded mesh in picture px, with model-space vertex normals and the texture's (blurred) brightness per vertex."""
    Q = page(part['P']); first, inv = weld(Q, part['F'])
    tex = np.asarray(part['tex'].convert('L').filter(ImageFilter.GaussianBlur(2.5)), np.float32) / 255; th, tw = tex.shape
    uv = part['UV']; x = np.clip(uv[:, 0] * tw - .5, 0, tw - 1.001); y = np.clip(uv[:, 1] * th - .5, 0, th - 1.001)
    x0, y0 = x.astype(int), y.astype(int); fx, fy = x - x0, y - y0
    lum = (tex[y0, x0] * (1 - fx) * (1 - fy) + tex[y0, x0 + 1] * fx * (1 - fy) + tex[y0 + 1, x0] * (1 - fx) * fy + tex[y0 + 1, x0 + 1] * fx * fy)
    n = len(first); L = np.bincount(inv, lum, n) / np.maximum(np.bincount(inv, None, n), 1)
    P = Q[first]; F = inv[part['F']]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
    N = vnormals(model(P), F)
    log(name, len(P), 'verts', len(F), 'tris')
    return dict(P=P, F=F, N=N, L=L, name=name)

parts = glb.read(src); body, head = prep(parts[0], 'body'), prep(parts[1], 'head'); del parts
# outward normals? the sternum's front faces the viewer (+z in model space)
k = np.argmin(np.linalg.norm(body['P'][:, :2] - [470, 560], axis=1) - body['P'][:, 2] * .01)
assert body['N'][k, 2] > .5, 'normals point inward'

def arm_axis(arm):
    A, B = arm; L = np.linalg.norm(B - A); return A, (B - A) / L, L

def sections(m, d, cand):
    """Plane sections: d = signed distance of each vertex to the plane, cand = triangles that cross it.
    Returns chains: (edge vertex a, edge vertex b, closed)."""
    F = m['F'][cand]; s = d[F] > 0
    E = []
    for a, b in ((0, 1), (1, 2), (2, 0)):
        x = s[:, a] != s[:, b]; va, vb = F[:, a], F[:, b]
        E.append(np.where(x, np.minimum(va, vb) * 4000000 + np.maximum(va, vb), -1))
    E = np.stack(E, 1); E.sort(1); E = E[:, 1:]                      # the two crossing edges of each triangle
    E = E[(E >= 0).all(1)]
    adj = {}
    for e1, e2 in E.tolist():
        adj.setdefault(e1, []).append(e2); adj.setdefault(e2, []).append(e1)
    chains, seen = [], set()
    starts = [k for k, v in adj.items() if len(v) == 1] + list(adj)
    for k0 in starts:
        if k0 in seen: continue
        ch, prev, cur = [k0], None, k0; seen.add(k0)
        while True:
            nxt = [k for k in adj[cur] if k != prev and k not in seen]
            if not nxt: break
            prev, cur = cur, nxt[0]; seen.add(cur); ch.append(cur)
        if len(ch) < 4: continue
        closed = len(ch) > 2 and k0 in adj[cur]
        ch = np.array(ch, np.int64); chains.append((ch // 4000000, ch % 4000000, closed))
    return chains

def interp(m, d, a, b):
    t = (d[a] / (d[a] - d[b]))[:, None]
    P = m['P'][a] + t * (m['P'][b] - m['P'][a]); N = m['N'][a] + t * (m['N'][b] - m['N'][a])
    return P, N / np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None], m['L'][a] + t[:, 0] * (m['L'][b] - m['L'][a])

def along(P, closed, pitch):
    """Arc positions every `pitch`, counted from the front-most point (so rows line up in columns); returns (index into
    the polyline as float, integer column j)."""
    Q = np.vstack([P, P[:1]]) if closed else P
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; Lt = s[-1]
    f = s[np.argmax(P[:, 2])]
    if closed:
        j = np.arange(-int(Lt / 2 / pitch), int(Lt / 2 / pitch) + 1); pos = (f + j * pitch) % Lt
        if len(j) > 1 and (j[-1] - j[0] + 1) * pitch > Lt - pitch * .5: j, pos = j[:-1], pos[:-1]
    else:
        j = np.arange(-int(f / pitch), int((Lt - f) / pitch) + 1); pos = f + j * pitch
    return np.interp(pos, s, np.arange(len(s))), j

def at(P, N, L, idx):
    i0 = np.floor(idx).astype(int); fr = (idx - i0)[:, None]; n = len(P); i1 = (i0 + 1) % n; i0 %= n
    p = P[i0] * (1 - fr) + P[i1] * fr; nn = N[i0] * (1 - fr) + N[i1] * fr
    return p, nn / np.maximum(np.linalg.norm(nn, axis=1), 1e-9)[:, None], L[i0] * (1 - fr[:, 0]) + L[i1] * fr[:, 0]

def arm_vertices(m, arm):
    """The arm as its own piece: the first plane across the arm (from the shoulder down) that cuts it off from the torso,
    and every vertex beyond it that is connected to the hand."""
    A, u, Ln = arm_axis(arm); proj = (m['P'] - A) @ u; F = m['F']; mn, mx = proj[F].min(1), proj[F].max(1)
    for t in np.arange(0, .5, .01):
        c = t * Ln; cand = np.nonzero((mn < c) & (mx > c))[0]; d = proj - c; d[d == 0] = 1e-9
        p = A + c * u; best = None
        for a, b, closed in sections(m, d, cand):
            P, _, _ = interp(m, d, a, b)
            if np.linalg.norm(P.mean(0) - p) < 45 and closed: best = P
        if best is not None:
            per = np.linalg.norm(np.diff(np.vstack([best, best[:1]]), axis=0), axis=1).sum()
            if per < 330: break
    keep = (proj[F] > c).all(1); Fk = F[keep]; n = len(m['P'])
    g = coo_matrix((np.ones(len(Fk) * 3), (np.r_[Fk[:, 0], Fk[:, 1], Fk[:, 2]], np.r_[Fk[:, 1], Fk[:, 2], Fk[:, 0]])), shape=(n, n))
    _, lab = connected_components(g, directed=False)
    hand = A + 1.0 * Ln * u; v0 = np.argmin(np.linalg.norm(m['P'] - hand, axis=1))
    log('arm cut at t %.2f (perimeter %.0f px)' % (t, per))
    return (lab == lab[v0]) & (proj > c), t, proj / Ln

armR, tR, projR = arm_vertices(body, ARM_R)
armL, tL, projL = arm_vertices(body, ARM_L)

def pitch_t(t):
    return H0 if t < T1 else H0 / 2 if t < T2 else H0 / 4

DOTS = []      # (P picture px, N model, L, level, head?)
CUR = {'head': False}
def add(P, N, L, lev): DOTS.append((P, N, L, np.full(len(P), lev, np.int8) if np.isscalar(lev) else lev.astype(np.int8), np.full(len(P), CUR['head'])))

# ---------- rows: horizontal sections of the body (arms excluded) and of the head ----------
def rows_horizontal(m, pitch, exclude=None):
    y = m['P'][:, 1]; F = m['F']; mn, mx = y[F].min(1), y[F].max(1); n = 0
    for c in np.arange(np.ceil(y.min() / pitch) * pitch, y.max(), pitch):
        cand = np.nonzero((mn < c) & (mx > c))[0]; d = y - c; d[d == 0] = 1e-9
        for a, b, closed in sections(m, d, cand):
            if exclude is not None:
                ok = ~(exclude[a] | exclude[b])
                if not ok.any(): continue
            P, N, L = interp(m, d, a, b)
            idx, j = along(P, closed, pitch); p, nn, ll = at(P, N, L, idx)
            if exclude is not None:
                e = (exclude[a] | exclude[b]).astype(float)
                ex = e[np.floor(idx).astype(int) % len(e)] > .5; p, nn, ll = p[~ex], nn[~ex], ll[~ex]
            add(p, nn, ll, 0); n += len(p)
    return n
log('body rows', rows_horizontal(body, H0, armR | armL))
CUR['head'] = True; log('head rows', rows_horizontal(head, H0 / 2)); CUR['head'] = False

# ---------- rows across the arms, along each arm; the right forearm and hand at finer, nested spacing ----------
def rows_arm(m, arm, inarm, t0, fine):
    A, u, Ln = arm_axis(arm); proj = (m['P'] - A) @ u; F = m['F']; mn, mx = proj[F].min(1), proj[F].max(1)
    q = H0 / 4 if fine else H0; n = 0
    i = int(np.ceil(t0 * Ln / q))
    while i * q < proj.max():
        c = i * q; t = c / Ln
        pt = pitch_t(t) if fine else H0
        if round(pt / q) > 1 and i % round(pt / q): i += 1; continue
        cand = np.nonzero((mn < c) & (mx > c))[0]; d = proj - c; d[d == 0] = 1e-9
        for a, b, closed in sections(m, d, cand):
            if not (inarm[a] & inarm[b]).all(): continue
            P, N, L = interp(m, d, a, b)
            idx, j = along(P, closed, pt); p, nn, ll = at(P, N, L, idx)
            if fine:
                jj = j * round(pt / q)                                     # column in units of H0/4
                lr = 0 if i % 4 == 0 else 1 if i % 2 == 0 else 2
                lc = np.where(jj % 4 == 0, 0, np.where(jj % 2 == 0, 1, 2))
                add(p, nn, ll, np.maximum(lr, lc))
            else: add(p, nn, ll, 0)
            n += len(p)
        i += 1
    return n
log('right arm rows', rows_arm(body, ARM_R, armR, tR, True))
log('left arm rows', rows_arm(body, ARM_L, armL, tL, False))

# ---------- gaps: where rows leave holes, dots at the same spacing (greedy, on a dense random sample of the surface) ----------
def surface_sample(m, n):
    P, F = m['P'], m['F']; a = np.linalg.norm(np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]), axis=1) / 2
    tri = rng.choice(len(F), n, p=a / a.sum()); s, r = np.sqrt(rng.random(n)), rng.random(n); w = np.c_[1 - s, s * (1 - r), s * r]
    V = F[tri]; p = (P[V] * w[:, :, None]).sum(1); nn = (m['N'][V] * w[:, :, None]).sum(1); nn /= np.linalg.norm(nn, axis=1)[:, None]
    return p, nn, (m['L'][V] * w).sum(1), V, a.sum()
def fill(p, nn, ll, pitch, lev, have):
    """Greedy: sample points further than .8 pitch from every dot of this level (and coarser) become dots."""
    if not len(p): return 0
    tree = cKDTree(have); dd, _ = tree.query(p, distance_upper_bound=pitch * 2)
    c = np.nonzero(dd > pitch * .8)[0]; rng.shuffle(c)
    cell = {}; acc = []
    key = lambda x: tuple(np.floor(x / pitch).astype(int))
    for i in c:
        x = p[i]; kx = key(x); ok = True
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    for y in cell.get((kx[0] + dx, kx[1] + dy, kx[2] + dz), ()):
                        if np.dot(x - y, x - y) < (pitch * .8) ** 2: ok = False; break
                    if not ok: break
                if not ok: break
            if not ok: break
        if ok: cell.setdefault(kx, []).append(x); acc.append(i)
    acc = np.array(acc, int)
    if len(acc): add(p[acc], nn[acc], ll[acc], lev)
    return len(acc)
upto = lambda lev: np.vstack([d[0][d[3] <= lev] for d in DOTS if (d[3] <= lev).any()])
for m, pitch0 in ((body, H0), (head, H0 / 2)):
    _, _, _, _, area = surface_sample(m, 10)
    p, nn, ll, _, _ = surface_sample(m, int(area / (pitch0 * .3) ** 2))
    CUR['head'] = m is head
    log(m['name'], 'gaps L0', fill(p, nn, ll, pitch0, 0, upto(0)), 'area %.0f px2' % area)
CUR['head'] = False
for lev, lo in ((1, T1), (2, T2)):                                    # the right forearm and hand, at their finer spacing
    pitch = H0 / 2 ** lev; Fb = body['F']
    sub = dict(P=body['P'], F=Fb[armR[Fb].all(1) & (projR[Fb].mean(1) > lo)], N=body['N'], L=body['L'])
    _, _, _, _, a2 = surface_sample(sub, 10)
    q, qn, ql, _, _ = surface_sample(sub, int(a2 / (pitch * .3) ** 2))
    log('gaps L%d' % lev, fill(q, qn, ql, pitch, lev, upto(lev)), 'area %.0f px2' % a2)

P = np.vstack([d[0] for d in DOTS]); N = np.vstack([d[1] for d in DOTS]); Lm = np.concatenate([d[2] for d in DOTS]); LV = np.concatenate([d[3] for d in DOTS]); HD = np.concatenate([d[4] for d in DOTS])
log('dots', len(P), 'by level', np.bincount(LV))

# brightness: her texture (a dark body; the face and the lit side lighter), stretched to 0..1
lo, hi = np.percentile(Lm, 3), np.percentile(Lm, 99.5); B = np.clip((Lm - lo) / (hi - lo), 0, 1)
Pm = model(P) + N * .0004                                             # a hair off the surface, outside the occluder
order = np.lexsort((P[:, 0], P[:, 1]))                                 # rows top to bottom (compresses better)
Pm, N, B, LV, HD = Pm[order], N[order], B[order], LV[order], HD[order]
# COLOR_0: r brightness, g level (0, .5, 1), b random (the fly-in), a 1 body / 0 head (the head's rows are twice as dense)
col = np.c_[np.round(B * 255), LV * 127.5, rng.integers(0, 256, len(B)), np.where(HD, 0, 255)].astype(np.uint8)
log('head dots', int(HD.sum()))

# ---------- occluder: the body decimated (the right hand kept finer), shrunk inside the dots ----------
def decimate(P, F, target):
    P2, F2 = fast_simplification.simplify(P.astype(np.float32), F.astype(np.int32), target_reduction=1 - target / len(F), preserve_border=True)
    return P2.astype(np.float64), F2.astype(np.int64)
Fb = body['F']; hand = armR[Fb].all(1) & (projR[Fb].mean(1) > T2 - .08)
occ = []
for P0, F0, tgt in ((body['P'], Fb[~hand], OB), (body['P'], Fb[hand], OHAND), (head['P'], head['F'], OHEAD)):
    used = np.unique(F0); remap = -np.ones(len(P0), np.int64); remap[used] = np.arange(len(used))
    P2, F2 = decimate(P0[used], remap[F0], tgt); occ.append((P2, F2))
# weld the pieces back together (their shared borders were kept), shrink along the normals
Po = np.vstack([o[0] for o in occ]); Fo = np.vstack([o[1] + sum(len(x[0]) for x in occ[:i]) for i, o in enumerate(occ)])
first, inv = weld(Po, Fo, 1e-2); Po = Po[first]; Fo = inv[Fo]; Fo = Fo[(Fo[:, 0] != Fo[:, 1]) & (Fo[:, 1] != Fo[:, 2]) & (Fo[:, 2] != Fo[:, 0])]
Mo = model(Po); No = vnormals(Mo, Fo); Mo = Mo - No * .0009
log('occluder', len(Mo), 'verts', len(Fo), 'tris')

# ---------- GLB: points (POSITION, NORMAL, COLOR_0 = brightness, level, random) + occluder (POSITION, indices) ----------
def glb_write(path):
    bins, views, accs = [], [], []
    def view(arr, target=None):
        b = arr.tobytes(); off = sum(len(x) for x in bins); pad = (-len(b)) % 4
        bins.append(b + b'\0' * pad); v = {'buffer': 0, 'byteOffset': off, 'byteLength': len(b)}
        if target: v['target'] = target
        views.append(v); return len(views) - 1
    def acc(arr, ctype, typ, norm=False, minmax=False, target=34962):
        a = {'bufferView': view(arr, target), 'componentType': ctype, 'count': len(arr), 'type': typ}
        if norm: a['normalized'] = True
        if minmax: a['min'] = arr.min(0).tolist(); a['max'] = arr.max(0).tolist()
        accs.append(a); return len(accs) - 1
    p = acc(Pm.astype(np.float32), 5126, 'VEC3', minmax=True); n = acc(N.astype(np.float32), 5126, 'VEC3'); c = acc(col, 5121, 'VEC4', norm=True)
    op = acc(Mo.astype(np.float32), 5126, 'VEC3', minmax=True); oi = acc(Fo.astype(np.uint32).reshape(-1), 5125, 'SCALAR', target=34963)
    J = {'asset': {'version': '2.0', 'generator': 'make-hero-dots.py'}, 'scene': 0, 'scenes': [{'nodes': [0, 1]}],
         'nodes': [{'name': 'dots', 'mesh': 0}, {'name': 'occ', 'mesh': 1}],
         'meshes': [{'name': 'dots', 'primitives': [{'attributes': {'POSITION': p, 'NORMAL': n, 'COLOR_0': c}, 'mode': 0}]},
                    {'name': 'occ', 'primitives': [{'attributes': {'POSITION': op}, 'indices': oi, 'mode': 4}]}],
         'accessors': accs, 'bufferViews': views, 'buffers': [{'byteLength': sum(len(x) for x in bins)}]}
    js = json.dumps(J, separators=(',', ':')).encode(); js += b' ' * ((-len(js)) % 4); bb = b''.join(bins)
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(bb)))
        f.write(struct.pack('<II', len(js), 0x4E4F534A)); f.write(js); f.write(struct.pack('<II', len(bb), 0x004E4942)); f.write(bb)
raw = os.path.join(out, '.hero-girl-dots%s.raw.glb' % tag); dst = os.path.join(out, 'hero-girl-dots%s.glb' % tag)
glb_write(raw)
subprocess.run([os.environ.get('GLTFPACK', 'gltfpack'), '-i', raw, '-o', dst, '-cc', '-kn', '-vp', '14', '-vn', '8', '-vc', '8'], check=True)
log('raw', os.path.getsize(raw), '->', dst, os.path.getsize(dst)); os.remove(raw)

if not tag:
    J = json.load(open(measj)); g = J['girl']
    for k in ('dots', 'bright', 'count', 'zr'): g.pop(k, None)
    g['source'] = 'Tripo3D image-to-3D from Kristina Figma picture (body) + 4x head crop (head), merged; dots and measures: tools/girl3d/make-hero-dots.py, make-hero-3d.py'
    g['levels'] = {'pitch_px': H0, 'forearm_t': T1, 'hand_t': T2}
    json.dump(J, open(os.path.join(out, 'hero-girl-dots.json'), 'w'), separators=(',', ':'))
    log('json', os.path.getsize(os.path.join(out, 'hero-girl-dots.json')))
