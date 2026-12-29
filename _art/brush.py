"""A tiny gouache box: shapes are built from many overlapping bristle strokes."""
import math
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates, zoom


def rgb(h):
    if isinstance(h, str):
        h = h.lstrip("#")
        return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)
    return np.array(h, float)


def smooth(pts, closed=True, n=14):
    """Catmull-Rom curve through the given points."""
    p = [np.array(q, float) for q in pts]
    p = [p[-1]] + p + [p[0], p[1]] if closed else [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                             + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed:
        out.append(p[-2])
    return np.array(out)


def ellipse(cx, cy, rx, ry, rot=0, n=40):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = math.radians(rot)
    x, y = rx * np.cos(a), ry * np.sin(a)
    return np.stack([cx + x * math.cos(r) - y * math.sin(r),
                     cy + x * math.sin(r) + y * math.cos(r)], 1)


class Painting:
    def __init__(self, w=1000, h=1000, seed=1):
        self.w, self.h = w, h
        self.r = np.random.default_rng(seed)
        self.col = np.zeros((h, w, 3), np.float32)
        self.a = np.zeros((h, w), np.float32)
        self.dx = self._noise(38) * 5 + self._noise(7) * 1.6
        self.dy = self._noise(38) * 5 + self._noise(7) * 1.6
        self.tooth = self._noise(1.3)
        self.tips = [self._tip() for _ in range(12)]
        self.dots = [self._dot() for _ in range(6)]

    def _noise(self, s):
        k = max(1, int(s / 3))
        n = self.r.normal(size=(self.h // k + 3, self.w // k + 3))
        n = gaussian_filter(n, s / k)
        n = zoom(n, k, order=1)[:self.h, :self.w]
        n = np.pad(n, ((0, self.h - n.shape[0]), (0, self.w - n.shape[1])), mode="edge")
        return (n / n.std()).astype(np.float32)

    def _tip(self):
        """One bristle stroke: long streaks, soft ends, ragged sides."""
        h, w = 48, 200
        streak = gaussian_filter(self.r.normal(size=(h, w)), (1.3, 45))
        streak = streak / streak.std()
        y = np.abs(np.linspace(-1, 1, h))[:, None]
        x = np.linspace(0, 1, w)[None]
        ragged = gaussian_filter(self.r.normal(size=(h, 1)), (1.5, 0)) * .12
        ends = np.clip((x - .03 + ragged) * 14, 0, 1) * np.clip((.95 - x + ragged) * 9, 0, 1)
        body = np.clip((1 - y ** 2.6) * 3, 0, 1) * ends
        return (np.clip(body * (.86 + .3 * streak), 0, 1) * 255).astype(np.uint8)

    def _dot(self):
        """The mark left by just the point of a brush: a soft, slightly lopsided drop."""
        y, x = np.mgrid[-1:1:64j, -1:1:120j]
        wob = gaussian_filter(self.r.normal(size=(64, 120)), 9)
        d = np.abs(x) ** 2.2 + (np.abs(y) * (1.05 + .22 * x)) ** 2.2 + wob / wob.std() * .07
        return (np.clip((.92 - d) * 7, 0, 1) * 255).astype(np.uint8)

    # -- masks ---------------------------------------------------------------
    def mask(self, pts, wobble=1):
        im = Image.new("L", (self.w, self.h), 0)
        ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=255)
        m = np.asarray(im, np.float32) / 255
        pts = np.asarray(pts)
        x0, y0 = np.maximum(pts.min(0).astype(int) - 24, 0)
        x1, y1 = np.minimum(pts.max(0).astype(int) + 24, (self.w, self.h))
        x0, y0 = min(x0, self.w - 2), min(y0, self.h - 2)
        x1, y1 = max(x1, x0 + 2), max(y1, y0 + 2)
        s = np.s_[y0:y1, x0:x1]
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        sub = map_coordinates(m, [yy + self.dy[s] * wobble, xx + self.dx[s] * wobble], order=1)
        return s, gaussian_filter(sub, .7)

    def _lay(self, s, alpha, color):
        a0 = self.a[s]
        out = alpha + a0 * (1 - alpha)
        k = (alpha / np.maximum(out, 1e-5))[..., None]
        self.col[s] = self.col[s] * (1 - k) + color * k
        self.a[s] = out

    # -- painting ------------------------------------------------------------
    def stroke(self, x, y, length, width, ang, color, alpha=.9, clip=None):
        """One dab centred on x, y."""
        small = width < 40 and length < 100
        tip = Image.fromarray(self.dots[self.r.integers(6)] if small else self.tips[self.r.integers(12)])
        tip = tip.resize((max(3, int(length)), max(3, int(width))), Image.BILINEAR)
        tip = np.asarray(tip.rotate(-ang, expand=True, resample=Image.BILINEAR), np.float32) / 255
        h, w = tip.shape
        x0, y0 = int(x - w / 2), int(y - h / 2)
        cx0, cy0 = max(x0, 0), max(y0, 0)
        cx1, cy1 = min(x0 + w, self.w), min(y0 + h, self.h)
        if cx1 <= cx0 or cy1 <= cy0:
            return
        t = tip[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0] * alpha
        s = np.s_[cy0:cy1, cx0:cx1]
        if clip is not None:
            t = t * clip[s]
        self._lay(s, t, rgb(color))

    def shape(self, pts, ramp, flow=None, size=60, n=None, light=(-.6, -.8), jitter=9,
              wobble=1, contrast=1.0):
        """Fill a form with strokes, coloured dark -> light along `ramp`.
        flow: an angle in degrees, 'round' to follow the contour, 'radial', or f(x, y)."""
        pts = np.asarray(pts, float)
        ramp = [rgb(c) for c in ramp]
        s, m = self.mask(pts, wobble)
        base = ramp[len(ramp) // 2]
        self._lay(s, m * np.clip(1 + self.tooth[s] * .05, 0, 1), base)
        clip = np.zeros((self.h, self.w), np.float32)
        clip[s] = m
        lo, hi = pts.min(0), pts.max(0)
        c, half = (lo + hi) / 2, np.maximum((hi - lo) / 2, 1)
        lt = np.array(light) / np.hypot(*light)
        area = m.sum()
        n = n or int(np.clip(5.5 * area / (size * size * .32), 12, 900))
        ys, xs = np.nonzero(m > .4)
        if not len(ys):
            return
        for i in self.r.integers(len(ys), size=n):
            x, y = xs[i] + s[1].start, ys[i] + s[0].start
            d = (np.array([x, y]) - c) / half
            v = .5 + .52 * contrast * float(d @ lt) + self.r.normal() * .1
            v = np.clip(v, 0, .999) * (len(ramp) - 1)
            k = int(v)
            col = ramp[k] * (1 - (v - k)) + ramp[k + 1] * (v - k) if len(ramp) > 1 else ramp[0]
            col = np.clip(col + self.r.normal(size=3) * jitter * .5 + self.r.normal() * jitter * .7, 0, 255)
            if flow is None or flow == "round":
                ang = math.degrees(math.atan2(d[0] * half[1], -d[1] * half[0] + 1e-6))
            elif flow == "radial":
                ang = math.degrees(math.atan2(y - c[1], x - c[0]))
            elif callable(flow):
                ang = flow(x, y)
            else:
                ang = flow
            q = size * self.r.uniform(.65, 1.25)
            self.stroke(x, y, q, q * .34, ang + self.r.normal() * 9, col, .82, clip)
        return clip

    def line(self, pts, width, color, taper=True, alpha=.95, curve=True):
        """A loaded round brush pulled along a path."""
        p = smooth(pts, False) if curve and len(pts) > 2 else np.asarray(pts, float)
        seg = np.hypot(*np.diff(p, axis=0).T)
        L = np.concatenate([[0], np.cumsum(seg)])
        t = np.arange(0, L[-1], .8)
        x, y = np.interp(t, L, p[:, 0]), np.interp(t, L, p[:, 1])
        u = t / max(L[-1], 1)
        wob = gaussian_filter(self.r.normal(size=len(t)), 22, mode="nearest")
        wob = wob / (wob.std() + 1e-6)
        w = width * (1 + .16 * wob)
        if taper:
            w = w * np.clip(np.minimum(u * 6 + .35, (1 - u) * 3.5 + .2), 0, 1)
        k = 3
        x0, y0 = int(max(x.min() - width - 3, 0)), int(max(y.min() - width - 3, 0))
        x1, y1 = int(min(x.max() + width + 3, self.w)), int(min(y.max() + width + 3, self.h))
        if x1 <= x0 or y1 <= y0:
            return
        im = Image.new("L", ((x1 - x0) * k, (y1 - y0) * k), 0)
        d = ImageDraw.Draw(im)
        for a, b, r in zip(x, y, np.maximum(w / 2, .5)):
            a, b, r = (a - x0) * k, (b - y0) * k, r * k
            d.ellipse([a - r, b - r, a + r, b + r], fill=255)
        m = np.asarray(im.resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32) / 255
        s = np.s_[y0:y1, x0:x1]
        self._lay(s, m * alpha * np.clip(1 + self.tooth[s] * .07, 0, 1), rgb(color))

    def leaf(self, x, y, ang, length, width, ramp, vein="#d9e59a", bend=.12, size=None):
        """Leaf growing from x, y in direction ang."""
        a = math.radians(ang)
        u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        o = np.array([x, y])
        mid = lambda t: o + u * length * t + v * length * bend * math.sin(t * math.pi)
        prof = [(.0, .05), (.18, .62), (.42, 1), (.68, .74), (.88, .3)]
        up = [mid(t) + v * width * .5 * k for t, k in prof]
        dn = [mid(t) - v * width * .5 * k for t, k in prof]
        self.shape(smooth(up + [mid(1)] + dn[::-1]), ramp, flow=ang, size=size or max(18, length * .3))
        if vein:
            self.line([mid(t) for t in (.02, .3, .6, .9)], max(2, width * .07), vein, alpha=.8)

    def save(self, path, width=None, quality=86, pad=8):
        a = np.clip(self.a, 0, 1)
        im = np.dstack([np.clip(self.col, 0, 255), a * 255]).astype(np.uint8)
        im = Image.fromarray(im, "RGBA")
        box = im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()
        im = im.crop((max(box[0] - pad, 0), max(box[1] - pad, 0),
                      min(box[2] + pad, self.w), min(box[3] + pad, self.h)))
        if width and im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        if path:
            im.save(path, quality=quality, method=5)
        return im
