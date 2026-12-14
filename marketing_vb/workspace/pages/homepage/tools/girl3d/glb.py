"""Minimal GLB reader: triangles, UVs and the base-colour texture of every mesh, in world space."""
import json, struct, io
import numpy as np
from PIL import Image

CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}

def _mat(node):
    if 'matrix' in node: return np.array(node['matrix'], float).reshape(4, 4).T
    M = np.eye(4)
    if 'scale' in node: M = np.diag(list(node['scale']) + [1]) @ M
    if 'rotation' in node:
        x, y, z, w = node['rotation']
        R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
        R4 = np.eye(4); R4[:3, :3] = R; M = R4 @ M
    if 'translation' in node: T = np.eye(4); T[:3, 3] = node['translation']; M = T @ M
    return M

def read(path):
    data = open(path, 'rb').read()
    assert data[:4] == b'glTF'
    off, J, B = 12, None, None
    while off < len(data):
        ln, typ = struct.unpack('<II', data[off:off + 8]); chunk = data[off + 8: off + 8 + ln]; off += 8 + ln
        if typ == 0x4E4F534A: J = json.loads(chunk)
        elif typ == 0x004E4942: B = chunk
    def acc(i):
        a = J['accessors'][i]; bv = J['bufferViews'][a['bufferView']]
        dt = np.dtype(CT[a['componentType']]); n = NC[a['type']]; start = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
        stride = bv.get('byteStride', 0)
        if stride and stride != dt.itemsize * n:
            raw = np.frombuffer(B, np.uint8, count=stride * a['count'], offset=start).reshape(a['count'], stride)
            arr = raw[:, :dt.itemsize * n].copy().view(dt).reshape(a['count'], n)
        else:
            arr = np.frombuffer(B, dt, count=a['count'] * n, offset=start).reshape(a['count'], n)
        if a.get('normalized'): arr = arr.astype(np.float32) / np.iinfo(dt).max
        return arr
    def image(ti):
        src = J['textures'][ti]['source']; im = J['images'][src]; bv = J['bufferViews'][im['bufferView']]
        s = bv.get('byteOffset', 0); return Image.open(io.BytesIO(B[s:s + bv['byteLength']])).convert('RGB')
    out = []
    def walk(ni, parent):
        node = J['nodes'][ni]; M = parent @ _mat(node)
        if 'mesh' in node:
            for pr in J['meshes'][node['mesh']]['primitives']:
                P = acc(pr['attributes']['POSITION']).astype(np.float64)
                P = (np.c_[P, np.ones(len(P))] @ M.T)[:, :3]
                F = acc(pr['indices']).reshape(-1, 3).astype(np.int64) if 'indices' in pr else np.arange(len(P)).reshape(-1, 3)
                UV = acc(pr['attributes']['TEXCOORD_0']).astype(np.float64) if 'TEXCOORD_0' in pr['attributes'] else None
                tex = None
                mat = J['materials'][pr['material']] if 'material' in pr else None
                if mat:
                    bct = mat.get('pbrMetallicRoughness', {}).get('baseColorTexture')
                    if bct: tex = image(bct['index'])
                out.append(dict(P=P, F=F, UV=UV, tex=tex))
        for c in node.get('children', []): walk(c, M)
    sc = J['scenes'][J.get('scene', 0)]
    for ni in sc['nodes']: walk(ni, np.eye(4))
    return out

if __name__ == '__main__':
    import sys, time
    t = time.time(); ms = read(sys.argv[1])
    for m in ms:
        P = m['P']; print(len(P), 'verts', len(m['F']), 'tris', 'uv', None if m['UV'] is None else m['UV'].shape, 'tex', None if m['tex'] is None else m['tex'].size, 'bbox', P.min(0).round(3), P.max(0).round(3))
    print('%.1fs' % (time.time() - t))
