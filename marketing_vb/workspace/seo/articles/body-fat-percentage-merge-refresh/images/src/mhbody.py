"""Build MakeHuman (CC0) bodies from macro targets and measure them like a tape measure.

Data dir (untrusted downloads, plain numbers): base.obj + targets/*.target.
"""
import math
import numpy as np

AGE = 'young'


def load_obj(path):
    verts, faces, group = [], [], None
    for line in open(path, encoding='utf-8'):
        if line.startswith('v '):
            verts.append([float(x) for x in line.split()[1:4]])
        elif line.startswith('g '):
            group = line.split()[1]
        elif line.startswith('f ') and group == 'body':
            idx = [int(p.split('/')[0]) - 1 for p in line.split()[1:]]
            for k in range(1, len(idx) - 1):
                faces.append([idx[0], idx[k], idx[k + 1]])
    return np.array(verts, dtype=np.float64), np.array(faces, dtype=np.int64)


def load_target(path, n):
    off = np.zeros((n, 3))
    for line in open(path, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        p = line.split()
        off[int(p[0])] = [float(p[1]), float(p[2]), float(p[3])]
    return off


class Builder:
    def __init__(self, data):
        self.v0, self.f = load_obj(f'{data}/base.obj')
        n = len(self.v0)
        self.t = {}
        for g in ('male', 'female'):
            self.t[(g, 'race')] = load_target(f'{data}/targets/caucasian-{g}-{AGE}.target', n)
            for m in ('minmuscle', 'averagemuscle', 'maxmuscle'):
                for w in ('minweight', 'averageweight', 'maxweight'):
                    self.t[(g, m, w)] = load_target(
                        f'{data}/targets/universal-{g}-{AGE}-{m}-{w}.target', n)
        used = np.unique(self.f)
        self.used = used

    @staticmethod
    def _weights(x, lo, mid, hi):
        # MakeHuman macro convention: 0.5 = average, 0 = min, 1 = max
        if x < 0.5:
            a = (0.5 - x) * 2
            return {lo: a, mid: 1 - a}
        a = (x - 0.5) * 2
        return {hi: a, mid: 1 - a}

    def build(self, gender, muscle, weight, height_cm):
        v = self.v0 + self.t[(gender, 'race')]
        mw = self._weights(muscle, 'minmuscle', 'averagemuscle', 'maxmuscle')
        ww = self._weights(weight, 'minweight', 'averageweight', 'maxweight')
        for m, a in mw.items():
            for w, b in ww.items():
                if a * b:
                    v = v + a * b * self.t[(gender, m, w)]
        vb = v[self.used]
        ymin, ymax = vb[:, 1].min(), vb[:, 1].max()
        s = height_cm / (ymax - ymin)
        v = (v - [0, ymin, 0]) * s          # feet at y=0, units = cm
        return v


def slice_loops(v, f, y):
    """Exact plane slice: intersection points live on mesh edges; segments join through
    shared edges, so each body part (torso, each arm, each leg) is its own loop."""
    ys = v[:, 1] - y
    loops_pts = {}
    parent = {}

    def find(k):
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k
    side = ys[f] > 0
    cross = side.any(1) & ~side.all(1)
    for tri in f[cross]:
        ks = []
        for i, j in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
            if (ys[i] > 0) != (ys[j] > 0):
                k = (min(i, j), max(i, j))
                if k not in parent:
                    parent[k] = k
                    a, b = v[k[0]], v[k[1]]
                    tt = ys[k[0]] / (ys[k[0]] - ys[k[1]])
                    loops_pts[k] = (a + (b - a) * tt)[[0, 2]]
                ks.append(k)
        if len(ks) == 2:
            ra, rb = find(ks[0]), find(ks[1])
            if ra != rb:
                parent[ra] = rb
    groups = {}
    for k in parent:
        groups.setdefault(find(k), []).append(loops_pts[k])
    return [np.array(g) for g in groups.values() if len(g) >= 3]


def hull_perimeter(p):
    p = np.unique(np.round(p, 4), axis=0)
    if len(p) < 3:
        return 0.0
    p = p[np.lexsort((p[:, 1], p[:, 0]))]

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for q in p:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], q) <= 0:
            lower.pop()
        lower.append(q)
    for q in p[::-1]:
        while len(upper) >= 2 and cross(upper[-2], upper[-1], q) <= 0:
            upper.pop()
        upper.append(q)
    h = np.array(lower[:-1] + upper[:-1])
    return float(np.sum(np.linalg.norm(h - np.roll(h, -1, axis=0), axis=1)))


def girth(v, f, y, mode='torso'):
    """Tape-measure girth = convex hull of the loop(s) at height y.
    torso: the loop that contains x=0 (centre); hips: all loops except arms/hands."""
    loops = slice_loops(v, f, y)
    if not loops:
        return 0.0
    if mode == 'torso':
        c = [l for l in loops if l[:, 0].min() < 0 < l[:, 0].max()]
        best = max(c, key=len) if c else min(loops, key=lambda l: abs(l[:, 0].mean()))
        return hull_perimeter(best)
    # hips: torso loop + leg loops; arms/hands are the outermost small loops
    xs = sorted(loops, key=lambda l: abs(l[:, 0].mean()))
    span = max(abs(l[:, 0]).max() for l in loops)
    keep = [l for l in loops if abs(l[:, 0].mean()) < 0.45 * span]
    return hull_perimeter(np.vstack(keep or xs[:1]))


def measures(v, f, used, gender):
    vb = v[used]
    H = vb[:, 1].max()
    ys = lambda a, b, n=24: np.linspace(a * H, b * H, n)
    neck = min((girth(v, f, y), y) for y in ys(0.845, 0.895))
    if gender == 'male':
        # abdomen at the navel: MakeHuman navel sits ~0.59-0.61 H; take the largest girth there
        waist = max((girth(v, f, y), y) for y in ys(0.585, 0.615, 8))
        hip = (0.0, 0.0)
    else:
        waist = min((girth(v, f, y), y) for y in ys(0.60, 0.66))
        hip = max((girth(v, f, y, mode='hips'), y) for y in ys(0.47, 0.56))
    return {'H': H, 'neck': neck, 'waist': waist, 'hip': hip}


def navy_bf(m, gender):
    inch = 2.54
    H, n, w = m['H'] / inch, m['neck'][0] / inch, m['waist'][0] / inch
    if gender == 'male':
        return 86.010 * math.log10(w - n) - 70.041 * math.log10(H) + 36.76
    hp = m['hip'][0] / inch
    return 163.205 * math.log10(w + hp - n) - 97.684 * math.log10(H) - 78.387
