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

Depth of the girl (v5.3, Vadim 2026-12-13 «раніше була об'ємною, а зараз коли повертаєш вона пласка»):
front AND back surfaces from the real 3D woman of v5 (hero-body-v5.json, MakeHuman CC0), pinned to the
girl's heights and stretched row by row onto her silhouette (body_depth), so a turned girl has a face
profile, a bust, a back and feet. Arms, hands and the hand picture use the inflated silhouette: distance
to the edge, the edge distance of the ridge each pixel climbs to (only up steep slopes), and the profile
of a round limb of that radius: z = sqrt(R^2 - (R - d)^2).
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


def runs(row):
    """[start, end) runs of True in a 1-D bool array."""
    d = np.diff(np.concatenate([[0], row.astype(np.int8), [0]]))
    return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))


def body_depth(mask, body_json, bal, half=2):
    """Front and back depth (image px, +z towards the viewer) of the girl from a real 3D body.

    The 3D woman of v5 (MakeHuman CC0, arms already lowered to the Figma pose) is projected from the front,
    her heights are pinned to the girl's (head top, neck, bust, under-bust, waist, hips, thigh, knee, ankle,
    soles), and each row of her front-view depth is stretched onto the girl's row, body part by body part.
    So the picture stays exactly the picture and the depth under it has a nose, a bust, a back and feet.
    Arms and hands hang a little differently in the two figures, so they keep a round cross-section (the
    inflated silhouette depth, front and back); so do pixels the body does not cover. Returns (front, back, covered)."""
    B = json.load(open(body_json))
    mn, mx = np.array(B['min']), np.array(B['max'])
    q = np.frombuffer(base64.b64decode(B['pos']), '<i2').reshape(-1, 3).astype(np.float64)
    P = (q + 32768) / 65535 * (mx - mn) + mn
    T = np.frombuffer(base64.b64decode(B['idx']), '<u2').reshape(-1, 3)
    # heights: body metres -> picture px (y down), pinned at the measured levels of both figures
    pins = [(1.6779, 101), (1.4493, 322), (1.2255, 540), (1.1086, 600), (1.0782, 652), (.8605, 872),
            (.7479, 960), (.4342, 1178), (.1214, 1462), (0.0, 1604)]
    my = np.array([a for a, _ in pins])[::-1]; ky = np.array([b for _, b in pins])[::-1]
    S = 967.0                                            # px per metre at the head-to-neck span
    H, W = mask.shape; h2, w2 = H // half, W // half
    X = (470.5 + P[:, 0] * S) / half
    Y = np.where(P[:, 1] > my[-1], ky[-1] - (P[:, 1] - my[-1]) * S, np.interp(P[:, 1], my, ky)) / half
    Z = P[:, 2] * S
    zf = np.full((h2, w2), -1e9); zb = np.full((h2, w2), 1e9)
    for a, b, c in T:
        xs, ys, zs = X[[a, b, c]], Y[[a, b, c]], Z[[a, b, c]]
        x0, x1 = int(max(0, np.floor(xs.min()))), int(min(w2 - 1, np.ceil(xs.max())))
        y0, y1 = int(max(0, np.floor(ys.min()))), int(min(h2 - 1, np.ceil(ys.max())))
        if x1 < x0 or y1 < y0:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
        d = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
        if abs(d) < 1e-9:
            continue
        l0 = ((ys[1] - ys[2]) * (gx - xs[2]) + (xs[2] - xs[1]) * (gy - ys[2])) / d
        l1 = ((ys[2] - ys[0]) * (gx - xs[2]) + (xs[0] - xs[2]) * (gy - ys[2])) / d
        l2 = 1 - l0 - l1
        ins = (l0 >= -1e-6) & (l1 >= -1e-6) & (l2 >= -1e-6)
        if not ins.any():
            continue
        z = l0 * zs[0] + l1 * zs[1] + l2 * zs[2]
        sub_f = zf[y0:y1 + 1, x0:x1 + 1]; sub_b = zb[y0:y1 + 1, x0:x1 + 1]
        np.maximum(sub_f, np.where(ins, z, -1e9), out=sub_f); np.minimum(sub_b, np.where(ins, z, 1e9), out=sub_b)
    cov = zf > -1e8
    # the head: close the slit between the lips (and any other narrow pit of the front surface), so the face is one smooth
    # surface with its nose, brows and chin; the slit read as a row of steps across the mouth
    hy = int(330 / half)
    zh = np.where(cov[:hy], zf[:hy], np.nan)
    zh = np.where(np.isnan(zh), -1e9, zh)
    k = 7
    pad = np.pad(zh, k // 2, mode='edge')
    dil = np.max(np.stack([pad[i:i + hy, j:j + w2] for i in range(k) for j in range(k)]), 0)
    pad = np.pad(dil, k // 2, mode='edge')
    clo = np.min(np.stack([pad[i:i + hy, j:j + w2] for i in range(k) for j in range(k)]), 0)
    zf[:hy] = np.where(cov[:hy], np.maximum(zf[:hy], clo), zf[:hy])
    m2 = np.array(Image.fromarray(mask.astype(np.uint8) * 255).resize((w2, h2), Image.BILINEAR)) > 127
    cx0 = 470.5 / half

    def parts(m):
        """Per row: the extent of the body without the arms (arms = the outer runs of a row with 3+ runs that hang
        away from the centre), and the arm pixels."""
        ext = np.full((m.shape[0], 2), np.nan); arm = np.zeros(m.shape, bool)
        for r in range(m.shape[0]):
            kr = [(a, b) for a, b in runs(m[r]) if b - a >= 2]
            if not kr:
                continue
            if len(kr) >= 3:
                for a, b in (kr[0], kr[-1]):
                    if abs((a + b) / 2 - cx0) > 150 / half and b - a < 130 / half:
                        arm[r, a:b] = True
                kr = [(a, b) for a, b in kr if not arm[r, a]]
            if kr:
                ext[r] = kr[0][0], kr[-1][1]
        return ext, arm

    def smooth_rows(v, med=31, box=8):
        """Running median (drops the few rows where one figure's armpit or crotch is not yet the other's), then a box blur."""
        ok = ~np.isnan(v)
        idx = np.arange(len(v))
        v = np.interp(idx, idx[ok], v[ok])
        h = med // 2
        pad = np.pad(v, h, mode='edge')
        v = np.array([np.median(pad[i:i + med]) for i in range(len(v))])
        for _ in range(2):
            c = np.cumsum(np.pad(v, (box + 1, box), mode='edge'))
            v = (c[2 * box + 1:] - c[:-2 * box - 1]) / (2 * box + 1)
        return v

    # a smooth 2D warp from the girl to the body: per row a centre shift and a width scale, both varying slowly with height,
    # so no row can jump (the row-by-row part matching of 12-13 left steps at the armpits, the crotch and the ankles)
    ep, armP = parts(m2); eb, _ = parts(cov)
    cp = smooth_rows(ep.mean(1)); cb = smooth_rows(eb.mean(1))
    ratio = smooth_rows(np.clip((eb[:, 1] - eb[:, 0]) / np.maximum(ep[:, 1] - ep[:, 0], 1), .6, 1.6))
    # the body's depth, carried a little past its own outline along each row (the warp may land just outside it)
    zfF, zbF, cF = zf.copy(), zb.copy(), cov.copy()
    for _ in range(24):
        for sh in (1, -1):
            nf = np.roll(zfF, sh, 1); nb = np.roll(zbF, sh, 1); nc = np.roll(cF, sh, 1)
            take = ~cF & nc
            zfF[take] = nf[take]; zbF[take] = nb[take]; cF |= take
    F = np.zeros((h2, w2)); Bk = np.zeros((h2, w2)); got = np.zeros((h2, w2), bool)
    xs_ = np.arange(w2) + .5
    for r in range(h2):
        sel = m2[r] & ~armP[r]
        if not sel.any():
            continue
        xb = cb[r] + (xs_ - cp[r]) * ratio[r] - .5
        x0 = np.clip(np.floor(xb).astype(int), 0, w2 - 2); fr = np.clip(xb - x0, 0, 1)
        ok = cF[r, x0] & cF[r, x0 + 1] & sel
        f_ = zfF[r, x0] * (1 - fr) + zfF[r, x0 + 1] * fr
        b_ = zbF[r, x0] * (1 - fr) + zbF[r, x0 + 1] * fr
        t = float(np.clip(1 / ratio[r], .8, 1.25))         # a wider girl is a little thicker too
        mid = (f_ + b_) / 2
        F[r] = np.where(ok, mid + (f_ - mid) * t, 0); Bk[r] = np.where(ok, mid + (b_ - mid) * t, 0)
        got[r] = ok
    # arms and hands: a round cross-section from the silhouette, just behind the picture plane. The arm goes up to the
    # shoulder cap: above the armpit, whatever lies outside the torso's side line (taken just below the armpit) is arm,
    # so the seam between the round arm and the body runs along the arm instead of across it
    b2 = np.array(Image.fromarray(bal.astype(np.float32)).resize((w2, h2), Image.BILINEAR))
    arm = armP.copy()
    xs_i = np.arange(w2)
    for side in (0, 1):
        half_ = (xs_i < cx0) if side == 0 else (xs_i >= cx0)
        rows = np.nonzero((armP & half_[None, :]).any(1))[0]
        if not len(rows):
            continue
        ya = int(rows.min())
        xe = float(np.nanmedian(ep[ya:ya + 8, side]))
        out = (xs_i < xe) if side == 0 else (xs_i >= xe)
        arm[:ya] |= m2[:ya] & out[None, :] & half_[None, :]
    # smooth the row-by-row stretch (normalized inside the covered part), then centre the torso on z = 0
    def vblur(a, r):                                     # vertical box blur, rows only
        c = np.cumsum(np.pad(a, ((r + 1, r), (0, 0)), mode='edge'), 0)
        return (c[2 * r + 1:] - c[:-2 * r - 1]) / (2 * r + 1)
    def nblur(a, w, r, rv):
        a2, w2_ = vblur(box_blur(a * w, r), rv), vblur(box_blur(w.astype(np.float64), r), rv)
        return a2 / np.maximum(w2_, 1e-6)
    wgt = got.astype(np.float64)
    wgt[arm] = 0
    F = nblur(F, wgt, 2, 5); Bk = nblur(Bk, wgt, 2, 5)
    # where no body pixel was near (the arms), carry the nearest body value along the row, so the blend into the
    # round arm below starts from the body's own depth instead of from zero (that made a crease down the shoulder)
    have = vblur(box_blur(wgt, 2), 5) > .05
    for _ in range(40):
        for sh in (1, -1):
            nf, nb, nh = np.roll(F, sh, 1), np.roll(Bk, sh, 1), np.roll(have, sh, 1)
            take = ~have & nh
            F[take] = nf[take]; Bk[take] = nb[take]; have |= take
    got &= ~arm
    z0 = float(np.median(((F + Bk) / 2)[652 // half - 4:652 // half + 4, 470 // half - 10:470 // half + 10]))
    F -= z0; Bk -= z0
    # the arms (and anything the body missed) take the round depth; a soft seam where they meet the shoulders
    # the arms hang in the body's own mid-plane: their round cross-section is centred on the torso's mid-depth at that height
    mids = np.full(h2, np.nan)
    for r in range(h2):
        sel = got[r]
        if sel.sum() > 6:
            mids[r] = np.median(((F + Bk) / 2)[r, sel])
    ok = ~np.isnan(mids); ii = np.arange(h2)
    mids = np.interp(ii, ii[ok], mids[ok])
    c = np.cumsum(np.pad(mids, (21, 20), mode='edge')); mids = (c[41:] - c[:-41]) / 41
    use = got.astype(np.float64)
    use = vblur(box_blur(use, 5), 12)
    F = use * F + (1 - use) * (mids[:, None] + b2 * .9); Bk = use * Bk + (1 - use) * (mids[:, None] - b2 * .9)
    Bk = np.minimum(Bk, F - 1)
    up = lambda a: np.array(Image.fromarray(a.astype(np.float32)).resize((W, H), Image.BILINEAR))
    return up(F), up(Bk), np.array(Image.fromarray((got * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)) > 127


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


def pack(name, rgba, mask, flat, th, grid_step=8, body=None):
    """body = (front, back) depth from body_depth(); without it the back is left to the page (mirrored front)."""
    H, W = mask.shape
    L = rgba[..., :3].astype(np.float32).mean(-1)
    z, zb = body if body is not None else (depth_map(mask, flat), None)
    x, y, b = dots(L, mask, th)
    zd = z[np.clip(y.round().astype(int), 0, H - 1), np.clip(x.round().astype(int), 0, W - 1)]
    gx, gy = W // grid_step + 1, H // grid_step + 1
    grid = lambda a: np.array(Image.fromarray(a.astype(np.float32)).resize((gx, gy), Image.BILINEAR))
    zs = grid(z)
    zbs = grid(zb) if zb is not None else None
    lo = float(min(zs.min(), zbs.min() if zbs is not None else 0)); hi = float(max(zs.max(), zbs.max() if zbs is not None else 0))
    q = lambda v, lo, hi: np.clip(np.round((v - lo) / (hi - lo) * 65535) - 32768, -32768, 32767).astype(np.int16)
    u16 = lambda a: np.round((a - lo) / (hi - lo) * 65535).clip(0, 65535).astype('<u2')
    # the printed dots of the render, measured where the surface faces the viewer: dots per px^2 of the true surface
    # (the render is a 3D point cloud, so the density is the same on any side) and the dot's Gaussian radius.
    # The page uses both to lay the same dots on the back and on the sides when the model turns.
    gyz, gxz = np.gradient(box_blur(z.astype(np.float64), 3))
    sec = np.sqrt(1 + gxz ** 2 + gyz ** 2)
    core = np.array(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(13))) > 127
    face = core & (sec < 1 / .85)
    xi, yi = np.clip(x.round().astype(int), 0, W - 1), np.clip(y.round().astype(int), 0, H - 1)
    rho = float(face[yi, xi].sum() / sec[face].sum())
    sel = face[yi, xi] & (b > np.median(b)) & (xi > 2) & (yi > 2) & (xi < W - 3) & (yi < H - 3)
    c0 = L[yi[sel], xi[sel]]; c1 = (L[yi[sel], xi[sel] - 1] + L[yi[sel], xi[sel] + 1] + L[yi[sel] - 1, xi[sel]] + L[yi[sel] + 1, xi[sel]]) / 4
    rr = float(np.clip(np.median(c1 / np.maximum(c0, 1)), .05, .9))
    sig = float(np.sqrt(-1 / (2 * np.log(rr))))
    print(f'{name}: {W}x{H}, depth {lo:.0f}..{hi:.0f}px, {len(x)} dots, grid {gx}x{gy}, {rho:.4f} dots/px2 of surface, dot sigma {sig:.2f}px', file=sys.stderr)
    out = {
        'w': W, 'h': H, 'grid': [gx, gy], 'zr': [round(lo, 2), round(hi, 2)],
        'depth': b64(u16(zs)),
        'count': int(len(x)),
        'dots': b64(np.stack([q(x, 0, W), q(y, 0, H), q(zd, lo, hi)], 1)),
        'bright': b64(np.round(b * 255).astype(np.uint8)),
        'rho': round(rho, 5), 'dotSigma': round(sig, 3),
    }
    if zbs is not None:
        out['depthB'] = b64(u16(zbs))
    return z, zb, out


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
    gF, gB, _ = body_depth(gmask, os.path.join(D, 'hero-body-v5.json'), depth_map(gmask, .8))
    gz, gzb, G = pack('girl', girl, gmask, .8, 62, body=(gF, gB))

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
    hzF = depth_map(hmask, .8)
    hz, _, Hd = pack('hand', hand_rgba, hmask, .8, 62, body=(hzF, -.6 * hzF))

    os.makedirs(os.path.join(D, 'a'), exist_ok=True)
    Image.fromarray(girl).save(os.path.join(D, 'a/girl-tex.webp'), quality=90, method=6)
    Image.fromarray(hand_rgba).save(os.path.join(D, 'a/hand-tex.webp'), quality=90, method=6)

    # ---------- landmarks on the girl (image pixels, y down); x = the viewer's side ----------
    def row_ring(y, xh):
        a, b = span_at(gmask, y, xh)
        cx = (a + b) / 2
        f, bk = float(gz[int(y), int(a):int(b) + 1].max()), float(gzb[int(y), int(a):int(b) + 1].min())
        return {'c': [round(cx, 1), y], 'ang': 0, 'r': round((b - a) / 2, 1), 'z': round((f - bk) / 2, 1), 'cz': round((f + bk) / 2, 1)}

    def limb_ring(p, ang):
        c, r = cut_along(gmask, p, ang)
        f, bk = float(gz[int(c[1]), int(c[0])]), float(gzb[int(c[1]), int(c[0])])
        return {'c': [round(float(c[0]), 1), round(float(c[1]), 1)], 'ang': round(ang, 3), 'r': round(float(r), 1),
                'z': round(max((f - bk) / 2, .85 * float(r)), 1), 'cz': round((f + bk) / 2, 1)}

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
    # the fingers touch, so the mask cannot split them: the outer (index) finger, read off the picture's rim lines.
    # Where a ring is worn (Vadim 2026-12-14): on the base phalanx, between the web (y ~970) and the middle joint
    # (y ~1045); its rims there are at x 304 and 377. The 12-13 ring at y 1100 sat on the middle phalanx.
    fc, fr = np.array([339.5, 1008.0]), 36.5
    Hd['rings'] = {
        'wrist': {'c': [round(float(wc[0]), 1), round(float(wc[1]), 1)], 'ang': round(hang, 3), 'r': round(float(wr), 1), 'z': round(float(hz[int(wc[1]), int(wc[0])]), 1)},
        # the fingers merge into one blob in the depth map, so the ring takes the deepest point across the finger
        'finger': {'c': [round(float(fc[0]), 1), round(float(fc[1]), 1)], 'ang': -.16, 'r': round(float(fr), 1),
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
    zimg = (np.clip((gz - gz.min()) / np.ptp(gz), 0, 1) * 255).astype(np.uint8)
    Image.fromarray(zimg).save(os.path.join(os.environ.get('DBG', '/tmp'), 'girl-depth.png'))
    hd = Image.fromarray(hand_rgba[..., :3]).convert('RGB'); dr = ImageDraw.Draw(hd)
    for k, r in Hd['rings'].items():
        cx, cy = r['c']; a = r['ang']; ax = (math.cos(a), -math.sin(a))
        dr.line([(cx - ax[0] * r['r'], cy - ax[1] * r['r']), (cx + ax[0] * r['r'], cy + ax[1] * r['r'])], fill=(255, 60, 60), width=3)
    hd.save(os.path.join(os.environ.get('DBG', '/tmp'), 'hand-landmarks.png'))
    Image.fromarray((hz / hz.max() * 255).astype(np.uint8)).save(os.path.join(os.environ.get('DBG', '/tmp'), 'hand-depth.png'))


if __name__ == '__main__':
    main()
