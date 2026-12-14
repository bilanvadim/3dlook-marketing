"""Decimate a part and keep its ORIGINAL UVs and texture: the glTF mesh is already split along its UV seams, so each
chart is its own piece; borders are kept, and each new vertex takes the mean UV of the original vertices it absorbed."""
import sys, time, numpy as np
import fast_simplification
from fast_simplification import replay_simplification
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import glb, glbw

def decim(m, target, name):
    t = time.time(); P = m['P'].astype(np.float32); F = m['F'].astype(np.int32)
    _, _, col = fast_simplification.simplify(P, F, target_reduction=1 - target / len(F), return_collapses=True, preserve_border=True)
    P2, F2, mp = replay_simplification(P, F, col)
    UV = m['UV']; n2 = len(P2); cnt = np.bincount(mp, minlength=n2).astype(np.float64)
    uv2 = np.c_[np.bincount(mp, UV[:, 0], n2), np.bincount(mp, UV[:, 1], n2)] / np.maximum(cnt, 1)[:, None]
    print(name, len(F), '->', len(F2), 'verts', n2, '%.0fs' % (time.time() - t))
    return dict(P=P2.astype(np.float64), F=F2.astype(np.int64), UV=uv2, tex=m['tex'], name=name)

if __name__ == '__main__':
    parts = glb.read(sys.argv[1])
    prims = [decim(parts[0], int(sys.argv[3]), 'body'), decim(parts[1], int(sys.argv[4]), 'head')]
    glbw.write(sys.argv[2], prims, quality=88)
