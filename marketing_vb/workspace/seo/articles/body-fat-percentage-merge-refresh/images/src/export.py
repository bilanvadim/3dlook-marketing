import sys, json, base64, math, numpy as np
sys.path.insert(0,'.')
import mhbody as mb
D = sys.argv[1]
B = mb.Builder(D)
skel = json.load(open(f'{D}/default.mhskel')); W = json.load(open(f'{D}/default_weights.mhw'))['weights']
bones = skel['bones']; joints = skel['joints']
def desc(root):
    out = {root}; ch = True
    while ch:
        ch = False
        for b, d in bones.items():
            if d.get('parent') in out and b not in out: out.add(b); ch = True
    return out
n = len(B.v0)
armw = {}
for side in ('L', 'R'):
    w = np.zeros(n)
    for b in desc(f'upperarm01.{side}'):
        for vi, wt in W.get(b, []): w[vi] += wt
    armw[side] = np.clip(w, 0, 1)
# breast region weight (nipple bumps get smoothed away; overall shape stays)
bw = np.zeros(n)
for b in ('breast.L', 'breast.R'):
    for vi, wt in W.get(b, []): bw[vi] = max(bw[vi], wt)
bw = np.clip(bw * 2.2, 0, 1)
nbr = [set() for _ in range(n)]
for a, b_, c in B.f:
    nbr[a].update((b_, c)); nbr[b_].update((a, c)); nbr[c].update((a, b_))
reg = np.where(bw > 0.02)[0]
NB = {i: np.array(sorted(nbr[i])) for i in reg if nbr[i]}
def taubin(v, it=36, lam=0.55, mu=-0.58):
    v = v.copy()
    for k in range(it):
        f = lam if k % 2 == 0 else mu
        lap = np.zeros_like(v)
        for i, nb in NB.items():
            lap[i] = v[nb].mean(0) - v[i]
        v = v + f * lap * bw[:, None]
    return v
ANG = {'male-25': 22, 'male-30': 18, 'female-30': 22, 'female-35': 18}
def lower_arms(v, key):
    v = v.copy(); deg = ANG.get(key, 26)
    for side in ('L', 'R'):
        P = v[joints[f'upperarm01.{side}____head']].mean(0)
        s = 1 if P[0] > 0 else -1
        a = math.radians(-deg * s)               # rotate the arm down toward the body, frontal plane
        c, si = math.cos(a), math.sin(a)
        d = v - P
        rx = c * d[:, 0] - si * d[:, 1]; ry = si * d[:, 0] + c * d[:, 1]
        rot = np.stack([rx + P[0], ry + P[1], v[:, 2]], 1)
        w = armw[side][:, None]
        v = v * (1 - w) + rot * w
    return v
levels = json.load(open('levels.json'))
used = B.used
remap = -np.ones(n, dtype=np.int64); remap[used] = np.arange(len(used))
faces = remap[B.f].astype(np.uint32)
out = {'faces': base64.b64encode(faces.tobytes()).decode(), 'nfaces': int(len(faces)), 'bodies': {}}
for r in levels:
    key = f"{r['gender']}-{r['level']}"
    v = lower_arms(taubin(B.build(r['gender'], r['muscle'], r['weight'], r['height_cm'])), key)[used].astype(np.float32)
    v[:, 0] -= (v[:, 0].max() + v[:, 0].min()) / 2
    v[:, 2] -= np.median(v[:, 2])
    out['bodies'][key] = base64.b64encode(v.tobytes()).decode()
json.dump(out, open('render/bodies.json', 'w'))
print('bodies', list(out['bodies']))
