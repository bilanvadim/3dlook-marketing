#!/usr/bin/env python3
"""Build hero-body-v5.json: the point-cloud woman for homepage v5 (Kristina's Figma, call 2026-12-11).

Usage:
    python3 tools/make-hero-v5-mesh.py <makehuman_dir> > hero-body-v5.json

<makehuman_dir> holds files from github.com/makehumancommunity/makehuman (all CC0 1.0):
    makehuman/data/3dobjs/base.obj
    makehuman/data/targets/macrodetails/{african,asian,caucasian}-female-young.target
    makehuman/data/rigs/default_weights.mhw

What it does:
  1. Average young woman: the three ethnic female-young macro targets at 1/3 each. This is MakeHuman's
     default ethnic mix with gender = female, age 25, muscle and weight at average (the "universal"
     average targets are empty).
  2. Arms lowered from MakeHuman's A-pose to the Figma pose (about 23 degrees from vertical), with the
     rig's own skin weights (upperarm, lowerarm, wrist, metacarpal and finger bones of each side, half of
     shoulder01), so the armpit bends smoothly.
  3. Slicked-back hair (scalp offset along the normals above a hairline) and a bun at the back of the head,
     like the woman in the Figma image. Eyeballs from the helper-*-eye groups.
  4. Measurement geometry for the page: tape loops from real cross-sections of this mesh (torso slices,
     leg slices, limb slices perpendicular to the bone), girths from their convex hulls (a tape does not
     follow concave skin), card anchors.
Output (JSON): quantized int16 positions, uint8 region per vertex (0 body, 1 head, 2 hands, 3 hair,
4 eyes), uint16 triangles (all base64), loops in meters, girths in cm and in, anchors. Y up, feet at y=0,
facing +z, the woman's left side at +x (the viewer's right).
"""
import base64, json, math, os, sys
import numpy as np

HEIGHT_M = 1.67          # the woman is scaled to 167 cm (5 ft 6 in) for the illustrative values
ARM_FROM_VERTICAL = 23.0 # degrees, measured on the Figma image (shoulder to wrist)

ARM_BONES = ["upperarm01", "upperarm02", "lowerarm01", "lowerarm02", "wrist",
             "metacarpal1", "metacarpal2", "metacarpal3", "metacarpal4"] + \
            ["finger%d-%d" % (f, k) for f in range(1, 6) for k in range(1, 4)]
HAND_BONES = ["wrist", "metacarpal1", "metacarpal2", "metacarpal3", "metacarpal4"] + \
             ["finger%d-%d" % (f, k) for f in range(1, 6) for k in range(1, 4)]


def load_obj(path):
    V, groups, cur = [], {}, None
    for line in open(path, encoding="utf-8", errors="ignore"):
        if line.startswith("v "):
            V.append([float(x) for x in line.split()[1:4]])
        elif line.startswith("g "):
            cur = line.split()[1]
        elif line.startswith("f "):
            groups.setdefault(cur, []).append([int(p.split("/")[0]) - 1 for p in line.split()[1:]])
    return np.array(V, dtype=np.float64), groups


def apply_target(V, path, w):
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        i, dx, dy, dz = line.split()
        V[int(i)] += w * np.array([float(dx), float(dy), float(dz)])


def tris(faces):
    out = []
    for f in faces:
        out += [(f[0], f[i], f[i + 1]) for i in range(1, len(f) - 1)]
    return out


def vertex_normals(P, F):
    F = np.asarray(F)
    n = np.zeros_like(P)
    fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    for k in range(3):
        np.add.at(n, F[:, k], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)


def rot(axis, ang):
    axis = axis / np.linalg.norm(axis)
    x, y, z = axis; c, s = math.cos(ang), math.sin(ang); C = 1 - c
    return np.array([[c + x * x * C, x * y * C - z * s, x * z * C + y * s],
                     [y * x * C + z * s, c + y * y * C, y * z * C - x * s],
                     [z * x * C - y * s, z * y * C + x * s, c + z * z * C]])


# ---------- cross-sections ----------

def plane_loops(P, F, origin, normal):
    """Closed loops where the plane cuts the mesh. Returns a list of (k,3) arrays."""
    F = np.asarray(F)
    d = (P - origin) @ normal
    s = np.sign(d)
    s[s == 0] = 1
    cut = (s[F[:, 0]] != s[F[:, 1]]) | (s[F[:, 1]] != s[F[:, 2]])
    pts, adj = {}, {}
    for f in F[cut]:
        es = []
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            if s[a] != s[b]:
                key = (min(a, b), max(a, b))
                if key not in pts:
                    t = d[a] / (d[a] - d[b])
                    pts[key] = P[a] + t * (P[b] - P[a])
                es.append(key)
        if len(es) == 2:
            adj.setdefault(es[0], []).append(es[1]); adj.setdefault(es[1], []).append(es[0])
    loops, seen = [], set()
    for start in adj:
        if start in seen:
            continue
        loop, prev, cur = [start], None, start
        seen.add(start)
        while True:
            nxt = [e for e in adj[cur] if e != prev and e not in seen]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            seen.add(cur); loop.append(cur)
        if len(loop) >= 6:
            loops.append(np.array([pts[k] for k in loop]))
    return loops


def basis(normal):
    a = np.array([1.0, 0, 0]) if abs(normal[0]) < 0.9 else np.array([0, 1.0, 0])
    u = np.cross(normal, a); u /= np.linalg.norm(u)
    v = np.cross(normal, u)
    return u, v


def hull2(pts):
    pts = sorted(set(map(tuple, np.round(pts, 9))))
    if len(pts) < 3:
        return pts
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def tape(loop, origin, normal, n=72, inflate=1.012):
    """Convex hull of a loop in its plane: girth (m) and a resampled 3D tape loop (slightly outside)."""
    u, v = basis(normal)
    q = np.stack([(loop - origin) @ u, (loop - origin) @ v], 1)
    h = np.array(hull2(q))
    c = h.mean(0)
    seg = np.linalg.norm(np.roll(h, -1, 0) - h, axis=1)
    L = seg.sum()
    out, acc, i = [], 0.0, 0
    cum = np.concatenate([[0], np.cumsum(seg)])
    for k in range(n):
        t = k * L / n
        while cum[i + 1] < t: i += 1
        f = (t - cum[i]) / max(seg[i], 1e-12)
        p2 = h[i] + f * (h[(i + 1) % len(h)] - h[i])
        p2 = c + (p2 - c) * inflate
        out.append(origin + p2[0] * u + p2[1] * v)
    return L, np.array(out)


def pick(loops, ref):
    """The loop whose centroid is nearest the reference point."""
    return min(loops, key=lambda l: np.linalg.norm(l.mean(0) - ref)) if loops else None


def main():
    src = sys.argv[1]
    V, G = load_obj(os.path.join(src, "base.obj"))
    for eth in ("african", "asian", "caucasian"):
        apply_target(V, os.path.join(src, "%s-female-young.target" % eth), 1 / 3)

    J = {g[6:]: V[np.unique(np.array(f))].mean(0) for g, f in G.items() if g.startswith("joint-")}

    body_t = tris(G["body"])
    eye_t = tris(G["helper-l-eye"]) + tris(G["helper-r-eye"])
    used = sorted({i for t in body_t + eye_t for i in t})
    remap = {o: n for n, o in enumerate(used)}
    P = V[used].copy()
    Fb = [tuple(remap[i] for i in t) for t in body_t]
    Fe = [tuple(remap[i] for i in t) for t in eye_t]
    region = np.zeros(len(P), dtype=np.uint8)
    for t in Fe:
        region[list(t)] = 4

    # ---- skin weights (arm chain and hand) ----
    W = json.load(open(os.path.join(src, "default_weights.mhw")))["weights"]
    def wsum(names, side, scale=1.0, into=None):
        out = np.zeros(len(P)) if into is None else into
        for nm in names:
            for vi, w in W.get("%s.%s" % (nm, side), []):
                if vi in remap:
                    out[remap[vi]] += w * scale
        return out
    hand = np.minimum(wsum(HAND_BONES, "L") + wsum(HAND_BONES, "R"), 1)

    # ---- arms down to the Figma angle ----
    for side, sgn, js in (("L", 1, "l"), ("R", -1, "r")):
        w = wsum(ARM_BONES, side)
        wsum(["shoulder01"], side, 0.5, into=w)
        w = np.clip(w, 0, 1)
        sh, wr = J[js + "-shoulder"], J[js + "-hand"]
        cur = math.degrees(math.atan2(abs(wr[0] - sh[0]), sh[1] - wr[1]))
        ang = math.radians(cur - ARM_FROM_VERTICAL) * sgn * -1   # rotate the hand towards the body
        R = rot(np.array([0, 0, 1.0]), ang)
        moved = (P - sh) @ R.T + sh
        P = P * (1 - w[:, None]) + moved * w[:, None]
        # move the joints of this arm with it (for the limb loops)
        for k in list(J):
            if k.startswith(js + "-") and any(t in k for t in ("elbow", "hand", "finger")):
                J[k] = (J[k] - sh) @ R.T + sh
        sys.stderr.write("arm %s: %.1f deg from vertical -> %.1f\n" % (side, cur, ARM_FROM_VERTICAL))
    forearm = np.minimum(wsum(["lowerarm01", "lowerarm02"], "L") + wsum(["lowerarm01", "lowerarm02"], "R"), 1)
    region[((hand > 0.5) | (forearm > 0.5)) & (region == 0)] = 2

    # ---- scale to meters, feet on the ground, centred ----
    ymin, ymax = P[:, 1].min(), P[:, 1].max()
    s = HEIGHT_M / (ymax - ymin)
    c0 = np.array([0.0, ymin, P[:, 2].mean()])
    P = (P - c0) * s
    for k in J:
        J[k] = (J[k] - c0) * s
    H = HEIGHT_M

    # ---- a display-mannequin finish: nipples, navel and the vulva smoothed away ----
    nb = [set() for _ in range(len(P))]
    for a, b, c in Fb:
        nb[a].update((b, c)); nb[b].update((a, c)); nb[c].update((a, b))
    nbl = [np.array(sorted(x)) if x else np.array([i]) for i, x in enumerate(nb)]
    def soften(center, radius, iters=40, lam=0.55):
        nonlocal_P = P  # in place
        d = np.linalg.norm(nonlocal_P - center, axis=1)
        w = np.clip(1 - d / radius, 0, 1) ** 1.5 * lam
        ids = np.where(w > 0)[0]
        for _ in range(iters):
            avg = np.array([nonlocal_P[nbl[i]].mean(0) for i in ids])
            nonlocal_P[ids] += (avg - nonlocal_P[ids]) * w[ids, None]
    zfront = lambda m: np.where(m)[0][np.argmax(P[m, 2])]
    for sgn in (1, -1):
        m = (P[:, 1] > 0.69 * (P[:, 1].max() - P[:, 1].min()) + P[:, 1].min()) & (P[:, 1] < 0.76 * (P[:, 1].max() - P[:, 1].min()) + P[:, 1].min()) & (sgn * P[:, 0] > 0.03) & (sgn * P[:, 0] < 0.16)
        soften(P[zfront(m)].copy(), 0.035)
    hgt = P[:, 1].max() - P[:, 1].min(); y0 = P[:, 1].min()
    m = (np.abs(P[:, 0]) < 0.025) & (P[:, 1] > y0 + 0.44 * hgt) & (P[:, 1] < y0 + 0.50 * hgt)
    soften(P[zfront(m)].copy() + np.array([0, -0.012, -0.004]), 0.038, iters=30)
    m = (np.abs(P[:, 0]) < 0.015) & (P[:, 1] > y0 + 0.56 * hgt) & (P[:, 1] < y0 + 0.62 * hgt)
    soften(P[zfront(m)].copy(), 0.03)

    # ---- head, hair, bun ----
    N = vertex_normals(P, Fb + Fe)
    eyes = (J["l-eye"] + J["r-eye"]) / 2
    head_c = np.array([0.0, eyes[1] + 0.01, eyes[2] - 0.075])
    head_mask = (P[:, 1] > J["neck"][1] + 0.02) & (region != 4)
    region[head_mask & (region == 0)] = 1
    rel = P - head_c
    theta = np.degrees(np.arctan2(rel[:, 0], rel[:, 2]))          # 0 = front, 180 = back
    t = (1 - np.cos(np.radians(theta))) / 2                         # 0 front .. 1 back
    thr = eyes[1] + 0.058 - 0.125 * t ** 1.15                         # hairline height by azimuth
    ear = (np.abs(theta) > 55) & (np.abs(theta) < 125) & (P[:, 1] < eyes[1] + 0.03)
    hair_w = np.clip((P[:, 1] - thr) / 0.022, 0, 1) * head_mask * (~ear)
    hair_w = hair_w * hair_w * (3 - 2 * hair_w)
    top = np.clip((P[:, 1] - eyes[1]) / 0.11, 0, 1)
    P = P + N * (hair_w * (0.0035 + 0.0045 * top))[:, None]
    region[hair_w > 0.35] = 3

    # bun: an ellipsoid on the crown, towards the back (as in the Figma image)
    top_y = P[region != 4, 1].max()
    bc = np.array([0.0, top_y - 0.028, head_c[2] - 0.062])
    br = np.array([0.043, 0.036, 0.04])
    nu, nv = 26, 16
    bun_v, bun_f = [], []
    base = len(P)
    for i in range(nv + 1):
        ph = math.pi * i / nv
        for j in range(nu):
            th = 2 * math.pi * j / nu
            d = np.array([math.sin(ph) * math.cos(th), math.cos(ph), math.sin(ph) * math.sin(th)])
            bun_v.append(bc + d * br * (1 + 0.06 * math.sin(3 * th + ph * 2)))
    for i in range(nv):
        for j in range(nu):
            a = base + i * nu + j; b = base + i * nu + (j + 1) % nu
            c = a + nu; d_ = b + nu
            bun_f += [(a, c, b), (b, c, d_)]
    P = np.vstack([P, np.array(bun_v)])
    region = np.concatenate([region, np.full(len(bun_v), 3, np.uint8)])
    F = Fb + Fe + bun_f
    if len(P) > 65535:
        sys.exit("too many vertices for uint16")

    # ---- measurements on the body triangles only ----
    def torso(y):
        ls = plane_loops(P, Fb, np.array([0, y, 0]), np.array([0, 1.0, 0]))
        ls = [l for l in ls if l[:, 0].min() < 0 < l[:, 0].max() and np.ptp(l[:, 0]) < 0.36]
        return max(ls, key=lambda l: np.ptp(l[:, 0]) * np.ptp(l[:, 2])) if ls else None

    def tape_h(loop, y):
        return tape(loop, np.array([0, y, 0]), np.array([0, 1.0, 0]))

    def scan(lo, hi, fn, steps=40, best=max):
        res = []
        for y in np.linspace(lo * H, hi * H, steps):
            l = fn(y)
            if l is not None:
                g, pts = tape_h(l, y)
                res.append((g, y, pts))
        return best(res, key=lambda r: r[0])

    crotch = None
    for y in np.linspace(0.40 * H, 0.56 * H, 80):
        if torso(y) is not None and any(True for _ in [0]):
            ls = plane_loops(P, Fb, np.array([0, y, 0]), np.array([0, 1.0, 0]))
            if any(l[:, 0].min() < 0 < l[:, 0].max() for l in ls):
                crotch = y
                break
    sys.stderr.write("crotch %.3f\n" % crotch)

    loops, girth, anchors = {}, {}, {}
    def put(name, g, pts):
        loops[name] = pts; girth[name] = g

    g, yb, pts = scan(0.69, 0.735, torso);              put("bust", g, pts);       ybust = yb
    g, yu, pts = scan(ybust / H - 0.07, ybust / H - 0.035, torso, best=min); put("underbust", g, pts)
    g, yw, pts = scan(0.58, 0.66, torso, best=min);    put("waist", g, pts)
    g, yh, pts = scan((crotch + 0.03) / H, 0.56, torso); put("hips", g, pts)

    def leg(y):
        ls = plane_loops(P, Fb, np.array([0, y, 0]), np.array([0, 1.0, 0]))
        ls = [l for l in ls if l[:, 0].mean() > 0.02 and l[:, 0].mean() < 0.2]
        return max(ls, key=lambda l: len(l)) if ls else None
    g, yt, pts = scan((crotch - 0.07) / H, (crotch - 0.025) / H, leg); put("thigh", g, pts)
    g, ya, pts = scan(0.045, 0.085, leg, best=min);   put("ankle", g, pts)
    g, yk, pts = scan(0.26, 0.30, leg, best=min);      put("knee", g, pts)

    def neck(y):
        ls = plane_loops(P, Fb, np.array([0, y, 0]), np.array([0, 1.0, 0]))
        ls = [l for l in ls if abs(l[:, 0].mean()) < 0.03 and np.ptp(l[:, 0]) < 0.16]
        return min(ls, key=lambda l: np.ptp(l[:, 0])) if ls else None
    g, yn, pts = scan((J["neck"][1] / H) - 0.005, (J["neck"][1] / H) + 0.025, neck, best=min); put("neck", g, pts)

    def limb(name, a, b, f, best_fn=max, steps=14, span=(0.2, 0.8), tri=Fb):
        axis = (b - a) / np.linalg.norm(b - a)
        res = []
        for k in np.linspace(span[0], span[1], steps):
            o = a + (b - a) * k
            l = pick(plane_loops(P, tri, o, axis), o)
            if l is None or np.linalg.norm(l.mean(0) - o) > 0.05:
                continue
            gg, pts_ = tape(l, o, axis)
            res.append((gg, o, pts_))
        gg, o, pts_ = best_fn(res, key=lambda r: r[0])
        put(name, gg, pts_)
        return o, axis

    limb("upper_arm", J["l-shoulder"], J["l-elbow"], None, max, span=(0.3, 0.6))
    limb("elbow", J["l-elbow"] + (J["l-shoulder"] - J["l-elbow"]) * 0.08, J["l-elbow"] - (J["l-shoulder"] - J["l-elbow"]) * 0.08, None, min, steps=8, span=(0.0, 1.0))
    wo, wax = limb("wrist", J["l-elbow"], J["l-hand"], None, max, steps=4, span=(0.955, 0.985))
    fo, fax = limb("finger", J["l-finger-4-2"], J["l-finger-4-3"], None, min, steps=8, span=(0.25, 0.6))

    # anchors: a point on the surface in front of / beside each measurement
    def front(name):
        l = loops[name]; return l[np.argmax(l[:, 2])]
    def outside(name):
        l = loops[name]; return l[np.argmax(l[:, 0])]
    anchors = {
        "bust": front("bust").tolist(), "waist": front("waist").tolist(), "hips": outside("hips").tolist(),
        "underbust": front("underbust").tolist(), "thigh": front("thigh").tolist(), "knee": front("knee").tolist(),
        "ankle": outside("ankle").tolist(), "neck": front("neck").tolist(),
        "upper_arm": outside("upper_arm").tolist(), "elbow": outside("elbow").tolist(),
        "wrist": loops["wrist"].mean(0).tolist(), "finger": loops["finger"].mean(0).tolist(),
        "sternum": [0.0, float(ybust + 0.03), float(front("bust")[2] - 0.01)],
        "navel": [0.0, float((yw + yh) / 2), float(front("waist")[2] + 0.005)],
        "head_top": [0.0, float(top_y), float(head_c[2])],
        "wrist_axis": wax.tolist(), "finger_axis": fax.tolist(),
        "hand": J["l-hand"].tolist(), "finger_tip": J["l-finger-4-4"].tolist(), "elbow_joint": J["l-elbow"].tolist(),
        "shoulder": J["l-shoulder"].tolist(),
    }

    # body volume (closed-mesh divergence sum; eye sockets are closed by the eyeballs) -> weight at 1.01 g/cm3
    T = np.asarray(Fb + Fe)
    vol = abs(np.einsum("ij,ij->i", P[T[:, 0]], np.cross(P[T[:, 1]], P[T[:, 2]])).sum() / 6)
    sys.stderr.write("volume %.4f m3 -> %.1f kg, BMI %.1f\n" % (vol, vol * 1010, vol * 1010 / H ** 2))

    mn = P.min(0); mx = P.max(0)
    q = np.round((P - mn) / (mx - mn) * 65535 - 32768).clip(-32768, 32767).astype("<i2")
    idx = np.array(F, dtype="<u2")
    r6 = lambda a: np.round(np.asarray(a), 4).tolist()
    cm = {k: round(v * 100, 1) for k, v in girth.items()}
    inch = {k: round(v * 100 / 2.54, 1) for k, v in girth.items()}
    sys.stderr.write("vertices %d, triangles %d\n" % (len(P), len(F)))
    sys.stderr.write("girth cm %s\n" % cm)
    sys.stderr.write("girth in %s\n" % inch)
    json.dump({
        "source": "MakeHuman 1.x base mesh + female-young macro targets + default skin weights (all CC0 1.0), "
                  "posed and measured by tools/make-hero-v5-mesh.py",
        "height_m": H, "min": mn.tolist(), "max": mx.tolist(), "count": int(len(P)),
        "pos": base64.b64encode(q.tobytes()).decode(),
        "region": base64.b64encode(region.astype(np.uint8).tobytes()).decode(),
        "idx": base64.b64encode(idx.tobytes()).decode(),
        "loops": {k: r6(v) for k, v in loops.items()},
        "volume_m3": round(float(vol), 5), "girth_cm": cm, "girth_in": inch, "anchors": {k: r6(v) for k, v in anchors.items()},
    }, sys.stdout, separators=(",", ":"))


if __name__ == "__main__":
    main()
