"""Minimal GLB writer: primitives with POSITION, NORMAL, TEXCOORD_0, indices and a JPEG base-colour texture."""
import json, struct, io
import numpy as np

def vnormals(P, F):
    n = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    N = np.zeros_like(P)
    for k in range(3): np.add.at(N, F[:, k], n)
    return N / np.maximum(np.linalg.norm(N, axis=1), 1e-20)[:, None]

def write(path, prims, quality=90, webp=False):
    """prims: list of dict(P, F, UV, tex: PIL image, name)."""
    J = {'asset': {'version': '2.0', 'generator': '3dlook-hero'}, 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0, 'name': 'girl'}],
         'meshes': [{'primitives': [], 'name': 'girl'}], 'accessors': [], 'bufferViews': [], 'materials': [], 'textures': [], 'images': [],
         'samplers': [{'magFilter': 9729, 'minFilter': 9987, 'wrapS': 33071, 'wrapT': 33071}], 'buffers': [{}]}
    bin_ = bytearray()
    def view(b, target=None):
        while len(bin_) % 4: bin_.append(0)
        v = {'buffer': 0, 'byteOffset': len(bin_), 'byteLength': len(b)}
        if target: v['target'] = target
        bin_.extend(b); J['bufferViews'].append(v); return len(J['bufferViews']) - 1
    def accessor(arr, ctype, typ, target, minmax=False):
        a = {'bufferView': view(arr.tobytes(), target), 'componentType': ctype, 'count': len(arr), 'type': typ}
        if minmax: a['min'] = arr.min(0).tolist(); a['max'] = arr.max(0).tolist()
        J['accessors'].append(a); return len(J['accessors']) - 1
    for pr in prims:
        P = pr['P'].astype(np.float32); F = pr['F'].astype(np.uint32); N = vnormals(pr['P'], pr['F']).astype(np.float32)
        attrs = {'POSITION': accessor(P, 5126, 'VEC3', 34962, True), 'NORMAL': accessor(N, 5126, 'VEC3', 34962)}
        if pr.get('UV') is not None: attrs['TEXCOORD_0'] = accessor(pr['UV'].astype(np.float32), 5126, 'VEC2', 34962)
        if pr.get('col') is not None:
            c = np.c_[pr['col'][:, :3], np.full(len(pr['col']), 255)].astype(np.uint8)
            attrs['COLOR_0'] = accessor(c, 5121, 'VEC4', 34962); J['accessors'][-1]['normalized'] = True
        idx = accessor(F.reshape(-1), 5125, 'SCALAR', 34963)
        mat = {'name': pr.get('name', 'm'), 'pbrMetallicRoughness': {'metallicFactor': 0, 'roughnessFactor': 1}}
        if pr.get('tex') is not None:
            b = io.BytesIO()
            if webp:      # EXT_texture_webp: about a third smaller than JPEG at the same look
                pr['tex'].convert('RGB').save(b, 'WEBP', quality=quality, method=6)
                J['images'].append({'bufferView': view(b.getvalue()), 'mimeType': 'image/webp'})
                J['textures'].append({'sampler': 0, 'extensions': {'EXT_texture_webp': {'source': len(J['images']) - 1}}})
                J['extensionsUsed'] = J['extensionsRequired'] = ['EXT_texture_webp']
            else:
                pr['tex'].convert('RGB').save(b, 'JPEG', quality=quality)
                J['images'].append({'bufferView': view(b.getvalue()), 'mimeType': 'image/jpeg'})
                J['textures'].append({'source': len(J['images']) - 1, 'sampler': 0})
            mat['pbrMetallicRoughness']['baseColorTexture'] = {'index': len(J['textures']) - 1}
        J['materials'].append(mat)
        J['meshes'][0]['primitives'].append({'attributes': attrs, 'indices': idx, 'material': len(J['materials']) - 1})
    while len(bin_) % 4: bin_.append(0)
    J['buffers'][0]['byteLength'] = len(bin_)
    js = json.dumps(J, separators=(',', ':')).encode()
    while len(js) % 4: js += b' '
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(bin_)))
        f.write(struct.pack('<II', len(js), 0x4E4F534A)); f.write(js)
        f.write(struct.pack('<II', len(bin_), 0x004E4942)); f.write(bin_)
