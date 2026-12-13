#!/usr/bin/env python3
"""Build the hero data for homepage v5.1: Kristina's own point-cloud girl and hand, as 2.5D models.

Usage:
    python3 tools/make-hero-v6-girl.py v5-2026-12-11

Reads (the original fills from Kristina's Figma nSO7lnnQqCaTRokR841Ew1, downloaded 2026-12-13):
    <dir>/src/girl-figma-5837-5853.png   941 x 1672 RGBA cut-out (hero layer «Кінематографічний точковий 3D-скан…»)
    <dir>/src/hand-figma-5889-2146.png   1040 x 1513 RGB on black (AI Wrist layer «image 31»)
Writes:
    <dir>/a/girl-tex.webp, <dir>/a/hand-tex.webp   RGBA textures (the hand gets an alpha mask)
    <dir>/hero-girl-v6.json                        depth grids, dots, anchors, tape rings (base64 inside)

Why 2.5D: Vadim 2026-12-13 «дівчина має бути точно як у Крістіни». The image itself is the model:
the page draws it on a mesh bent by a depth map, so at rest it is the Figma picture pixel for pixel,
and it can still turn a little, take the light of the scan beam, lift its dots under the cursor and
break up into dots that fly to the next scene.

Depth: distance to the silhouette edge, then each pixel takes the edge distance of the ridge it climbs
to (only up steep slopes, so a limb does not inherit the torso's ridge along its own axis), and the
profile of a round limb of that radius: z = sqrt(R^2 - (R - d)^2).
Dots: local maxima of brightness (the printed dots of the picture), sub-pixel centroid, brightness.
Rings: cross-sections of the silhouette at body landmarks (torso rows, legs, arms perpendicular to the
arm axis), with the depth at the centre as the ring's front-back radius.
"""
import base64, json, math, os, sys
import numpy as np
from PIL import Image, ImageFilter

D = sys.argv[1] if len(sys.argv) > 1 else '.'
b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()


def shift(a, dy, dx, fill):
    out = np.full_like(a, fill)
    H, W = a.shape
    ys, yd = (slice(dy, H), slice(0, H - dy)) if dy >= 0 else (slice(0, H + dy), slice(-dy, H))
    xs, xd = (slice(dx, W), slice(0, W - dx)) if dx >= 0 else (slice(0, W + dx), slice(-dx, W))
    out[ys, xs] = a[yd, xd]
    return out


N8 = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def edge_distance(mask):
    """Chamfer distance (1, sqrt2) from each inside pixel to the outside."""
    d = np.where(mask, 1e6, 0).astype(np.float32)
    for _ in range(400):
        prev = d
        for dy, dx in N8:
            w = math.sqrt(2) if dy and dx else 1.0
            d = np.minimum(d, shift(d, dy, dx, 0) + w)
        if np.array_equal(d, prev):
            break
    return d


def ridge_radius(d, mask):
    """Edge distance of the ridge each pixel climbs to, climbing only up steep slopes."""
    R = d.copy()
    for _ in range(400):
        prev = R
        for dy, dx in N8:
            step = math.sqrt(2) if dy and dx else 1.0
            nd = shift(d, dy, dx, 0)            # neighbour's distance (value at p + (dy, dx))
            nR = shift(R, dy, dx, 0)
            ok = (nd - d) > .8 * step
            R = np.where(ok & mask, np.maximum(R, nR), R)
        if np.array_equal(R, prev):
            break
    return R


def box_blur(a, r):
    for ax in (0, 1):
        c = np.cumsum(np.pad(a, [(r + 1, r) if k == ax else (0, 0) for k in (0, 1)], mode='edge'), axis=ax)
        a = (np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
    return a


def depth_map(mask, flat=.82, half=2):
    """2.5D depth in image pixels, computed at 1/half resolution and blown back up."""
    H, W = mask.shape
    m = np.array(Image.fromarray(mask.astype(np.uint8) * 255).resize((W // half, H // half), Image.BILINEAR)) > 127
    d = edge_distance(m)
    R = np.maximum(ridge_radius(d, m), d)
    z = np.sqrt(np.clip(R * R - (R - d) ** 2, 0, None)) * flat
    z = box_blur(z, 5) * m
    z = np.array(Image.fromarray(z.astype(np.float32)).resize((W, H), Image.BILINEAR)) * half
    return z * mask


def dots(L, mask, th=62):
    """Printed dots: 3x3 local maxima above th, sub-pixel centroid, brightness 0..1."""
    c = L[1:-1, 1:-1]
    m = (c >= th) & mask[1:-1, 1:-1]
    for dy, dx in N8:
        m &= c >= L[1 + dy:L.shape[0] - 1 + dy, 1 + dx:L.shape[1] - 1 + dx]
    ys, xs = np.nonzero(m)
    ys, xs = ys + 1, xs + 1
    wsum = np.zeros(len(xs)); cx = np.zeros(len(xs)); cy = np.zeros(len(xs))
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            w = L[ys + dy, xs + dx]
            wsum += w; cx += w * dx; cy += w * dy
    return xs + cx / wsum, ys + cy / wsum, L[ys, xs] / 255.0


def pack(name, rgba, mask, flat, th, grid_step=8):
    H, W = mask.shape
    L = rgba[..., :3].astype(np.float32).mean(-1)
    z = depth_map(mask, flat)
    x, y, b = dots(L, mask, th)
    zd = z[np.clip(y.round().astype(int), 0, H - 1), np.clip(x.round().astype(int), 0, W - 1)]
    gx, gy = W // grid_step + 1, H // grid_step + 1
    zs = np.array(Image.fromarray(z.astype(np.float32)).resize((gx, gy), Image.BILINEAR))
    zmax = float(zs.max())
    q = lambda v, lo, hi: np.clip(np.round((v - lo) / (hi - lo) * 65535) - 32768, -32768, 32767).astype(np.int16)
    print(f'{name}: {W}x{H}, depth max {zmax:.0f}px, {len(x)} dots, grid {gx}x{gy}', file=sys.stderr)
    return z, {
        'w': W, 'h': H, 'grid': [gx, gy], 'zmax': round(zmax, 2),
        'depth': b64(np.round(zs / zmax * 255).astype(np.uint8)),
        'count': int(len(x)),
        'dots': b64(np.stack([q(x, 0, W), q(y, 0, H), q(zd, 0, zmax)], 1)),
        'bright': b64(np.round(b * 255).astype(np.uint8)),
    }


def span_at(mask, y, x_hint):
    """The run of body pixels on row y that contains (or is nearest to) x_hint."""
    row = mask[int(round(y))]
    xs = np.nonzero(row)[0]
    if not len(xs):
        return None
    runs = np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1)
    best = min(runs, key=lambda r: 0 if r[0] <= x_hint <= r[-1] else min(abs(r[0] - x_hint), abs(r[-1] - x_hint)))
    return float(best[0]), float(best[-1])


def cut_along(mask, p, ang):
    """Cross-section through p perpendicular to an axis at angle ang (radians from +y, image coords)."""
    ax = np.array([math.sin(ang), math.cos(ang)])       # axis direction (x, y)
    nx = np.array([ax[1], -ax[0]])                       # across the limb
    H, W = mask.shape
    def inside(t):
        q = np.array(p) + nx * t
        xi, yi = int(round(q[0])), int(round(q[1]))
        return 0 <= xi < W and 0 <= yi < H and mask[yi, xi]
    a = 0
    while inside(a - 1): a -= 1
    b = 0
    while inside(b + 1): b += 1
    c = np.array(p) + nx * (a + b) / 2
    return c, (b - a) / 2


def main():
    girl = np.array(Image.open(os.path.join(D, 'src/girl-figma-5837-5853.png')).convert('RGBA'))
    gmask = girl[..., 3] > 127
    gz, G = pack('girl', girl, gmask, .8, 62)

    hand = np.array(Image.open(os.path.join(D, 'src/hand-figma-5889-2146.png')).convert('RGB'))
    hL = hand.astype(np.float32).mean(-1)
    # alpha: everything that is not the black background, closed and hole-filled, then feathered
    m = Image.fromarray(((hL > 4) * 255).astype(np.uint8))
    m = m.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.MinFilter(25))   # bridges the sparse dots on the forearm
    mm = np.array(m) > 127
    out = ~mm                                            # flood the background from the border
    bg = np.zeros_like(mm); bg[0, :] = out[0, :]; bg[-1, :] = out[-1, :]; bg[:, 0] = out[:, 0]; bg[:, -1] = out[:, -1]
    for _ in range(3000):
        nb = bg | (out & (shift(bg, 1, 0, False) | shift(bg, -1, 0, False) | shift(bg, 0, 1, False) | shift(bg, 0, -1, False)))
        if np.array_equal(nb, bg): break
        bg = nb
    hmask = ~bg
    alpha = np.array(Image.fromarray((hmask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)))
    hand_rgba = np.dstack([hand, alpha]).astype(np.uint8)
    hz, Hd = pack('hand', hand_rgba, hmask, .8, 62)

    os.makedirs(os.path.join(D, 'a'), exist_ok=True)
    Image.fromarray(girl).save(os.path.join(D, 'a/girl-tex.webp'), quality=90, method=6)
    Image.fromarray(hand_rgba).save(os.path.join(D, 'a/hand-tex.webp'), quality=90, method=6)

    # ---------- landmarks on the girl (image pixels, y down); x = the viewer's side ----------
    def row_ring(y, xh):
        a, b = span_at(gmask, y, xh)
        cx = (a + b) / 2
        zmax = float(gz[int(y), int(a):int(b) + 1].max())
        return {'c': [round(cx, 1), y], 'ang': 0, 'r': round((b - a) / 2, 1), 'z': round(zmax, 1)}

    def limb_ring(p, ang):
        c, r = cut_along(gmask, p, ang)
        return {'c': [round(float(c[0]), 1), round(float(c[1]), 1)], 'ang': round(ang, 3), 'r': round(float(r), 1),
                'z': round(max(float(gz[int(c[1]), int(c[0])]), .85 * float(r)), 1)}

    # arm axis on the viewer's right: shoulder joint to wrist
    arm_ang = math.atan2(790 - 640, 825 - 500)           # shoulder (640, 500) to wrist (790, 825), from +y
    rings = {
        'neck': row_ring(322, 470), 'bust': row_ring(540, 470), 'underbust': row_ring(600, 470),
        'waist': row_ring(652, 470), 'hips': row_ring(872, 470),
        'thigh': row_ring(960, 552), 'knee': row_ring(1178, 554), 'ankle': row_ring(1462, 569),
        'upper_arm': limb_ring((652, 575), arm_ang), 'elbow': limb_ring((706, 668), arm_ang),
    }
    anchors = {
        'head': [470, 101], 'sternum': [470, 548], 'navel': [470, 705], 'hips': [620, 872],
        'bust': [rings['bust']['c'][0] - rings['bust']['r'] * .78, 540],
        'upper_arm': [rings['upper_arm']['c'][0] + 20, rings['upper_arm']['c'][1]],
        'feet': [470, 1604],
    }
    for k, a in anchors.items():
        a.append(round(float(gz[int(a[1]), int(a[0])]), 1) if gmask[int(a[1]), int(a[0])] else 0.0)
    G['anchors'] = anchors
    G['rings'] = rings
    G['bbox'] = [91, 101, 846, 1604]

    # ---------- hand: wrist (narrowest forearm cut) and a finger ----------
    hang = math.atan2(380 - 860, 980 - 120)              # forearm axis, elbow side (860, 120) to fingers (380, 980), from +y
    best = None
    for t in np.linspace(.35, .62, 40):
        p = (860 + (380 - 860) * t, 120 + (980 - 120) * t)
        c, r = cut_along(hmask, p, hang)
        if best is None or r < best[1]:
            best = (c, r)
    wc, wr = best
    # the fingers touch, so the mask cannot split them: the outer finger, read off the picture (edges at x 293 and 350)
    fc, fr = np.array([322.0, 1100.0]), 28.5
    Hd['rings'] = {
        'wrist': {'c': [round(float(wc[0]), 1), round(float(wc[1]), 1)], 'ang': round(hang, 3), 'r': round(float(wr), 1), 'z': round(float(hz[int(wc[1]), int(wc[0])]), 1)},
        # the fingers merge into one blob in the depth map, so the ring takes the deepest point across the finger
        'finger': {'c': [round(float(fc[0]), 1), round(float(fc[1]), 1)], 'ang': -.09, 'r': round(float(fr), 1),
                   'z': round(float(hz[int(fc[1]), int(fc[0] - fr):int(fc[0] + fr) + 1].max()), 1)},
    }
    Hd['anchors'] = {'wrist': Hd['rings']['wrist']['c'] + [Hd['rings']['wrist']['z']], 'finger': Hd['rings']['finger']['c'] + [Hd['rings']['finger']['z']]}
    ys, xs = np.nonzero(hmask)
    Hd['bbox'] = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]

    out = {'note': 'Kristina Figma nSO7lnnQqCaTRokR841Ew1 layers 5837:5853 (girl) and 5889:2146 (hand); tools/make-hero-v6-girl.py',
           'girl': G, 'hand': Hd}
    with open(os.path.join(D, 'hero-girl-v6.json'), 'w') as f:
        json.dump(out, f, separators=(',', ':'))
    print(json.dumps({'rings': rings, 'anchors': anchors, 'hand': Hd['rings']}, indent=1), file=sys.stderr)

    # debug overlay
    dbg = Image.fromarray(girl).convert('RGB')
    from PIL import ImageDraw
    dr = ImageDraw.Draw(dbg)
    for k, r in rings.items():
        cx, cy = r['c']; a = r['ang']; ax = (math.cos(a), -math.sin(a))
        dr.line([(cx - ax[0] * r['r'], cy - ax[1] * r['r']), (cx + ax[0] * r['r'], cy + ax[1] * r['r'])], fill=(255, 60, 60), width=3)
        dr.text((cx + r['r'] + 6, cy - 6), k, fill=(255, 120, 120))
    for k, a in anchors.items():
        dr.ellipse([a[0] - 6, a[1] - 6, a[0] + 6, a[1] + 6], outline=(60, 255, 60), width=2); dr.text((a[0] + 8, a[1] + 4), k, fill=(120, 255, 120))
    dbg.save(os.path.join(os.environ.get('DBG', '/tmp'), 'girl-landmarks.png'))
    zimg = (gz / gz.max() * 255).astype(np.uint8)
    Image.fromarray(zimg).save(os.path.join(os.environ.get('DBG', '/tmp'), 'girl-depth.png'))
    hd = Image.fromarray(hand_rgba[..., :3]).convert('RGB'); dr = ImageDraw.Draw(hd)
    for k, r in Hd['rings'].items():
        cx, cy = r['c']; a = r['ang']; ax = (math.cos(a), -math.sin(a))
        dr.line([(cx - ax[0] * r['r'], cy - ax[1] * r['r']), (cx + ax[0] * r['r'], cy + ax[1] * r['r'])], fill=(255, 60, 60), width=3)
    hd.save(os.path.join(os.environ.get('DBG', '/tmp'), 'hand-landmarks.png'))
    Image.fromarray((hz / hz.max() * 255).astype(np.uint8)).save(os.path.join(os.environ.get('DBG', '/tmp'), 'hand-depth.png'))


if __name__ == '__main__':
    main()
