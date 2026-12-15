"""Plane sections of a triangle mesh: closed loops, and the tape length around each (convex hull perimeter)."""
import numpy as np
from scipy.spatial import ConvexHull

def weld(P, F, tol=1e-4):
    """Merge vertices that share a position (a glTF mesh is split along its UV seams), so sections close."""
    k = np.round(P / tol).astype(np.int64)
    _, first, inv = np.unique(k, axis=0, return_index=True, return_inverse=True)
    return P[first], inv.reshape(-1)[F]

def section(P, F, p0, n):
    """Loops (arrays of points) where the plane through p0 with normal n cuts the mesh (weld it first)."""
    n = np.asarray(n, float); n = n / np.linalg.norm(n)
    d = (P - p0) @ n; d[d == 0] = 1e-12
    s = d[F] > 0; cut = (s.sum(1) == 1) | (s.sum(1) == 2)
    Fc = F[cut]; dc = d[Fc]
    pts, key = {}, lambda a, b: (a, b) if a < b else (b, a)
    adj = {}
    for tri, dd in zip(Fc, dc):
        ks = []
        for a, b in ((0, 1), (1, 2), (2, 0)):
            if (dd[a] > 0) != (dd[b] > 0):
                k = key(tri[a], tri[b])
                if k not in pts:
                    t = d[k[0]] / (d[k[0]] - d[k[1]]); pts[k] = P[k[0]] + t * (P[k[1]] - P[k[0]])
                ks.append(k)
        if len(ks) == 2:
            adj.setdefault(ks[0], []).append(ks[1]); adj.setdefault(ks[1], []).append(ks[0])
    loops, seen = [], set()
    for k0 in adj:
        if k0 in seen: continue
        loop, prev, cur = [k0], None, k0; seen.add(k0)
        while True:
            nxt = [k for k in adj[cur] if k != prev and k not in seen]
            if not nxt: break
            prev, cur = cur, nxt[0]; seen.add(cur); loop.append(cur)
        if len(loop) > 8: loops.append(np.array([pts[k] for k in loop]))
    return loops

def basis(n):
    n = np.asarray(n, float); n = n / np.linalg.norm(n)
    a = np.array([0, 0, 1.]) if abs(n[2]) < .9 else np.array([1., 0, 0])
    u = np.cross(n, a); u /= np.linalg.norm(u); v = np.cross(n, u); return u, v

def tape(loop, n):
    """Tape length around a section: the perimeter of its convex hull (a tape bridges hollows)."""
    u, v = basis(n); q = np.c_[loop @ u, loop @ v]; h = ConvexHull(q); r = q[h.vertices]
    return float(np.linalg.norm(np.roll(r, -1, 0) - r, axis=1).sum())

def nearest(loops, p):
    """The loop that encloses / lies closest to p (by distance from p to the loop's centroid)."""
    return min(loops, key=lambda L: np.linalg.norm(L.mean(0) - p)) if loops else None

def hull_loop(loop, n):
    """The tape itself: the section's convex hull, as 3D points in order around it."""
    u, v = basis(n); q = np.c_[loop @ u, loop @ v]; return loop[ConvexHull(q).vertices]

def resample(loop, m):
    """m points evenly spaced along a closed polyline."""
    p = np.vstack([loop, loop[:1]]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    t = np.linspace(0, s[-1], m, endpoint=False)
    return np.c_[[np.interp(t, s, p[:, k]) for k in range(3)]].T
