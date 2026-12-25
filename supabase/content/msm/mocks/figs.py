"""Mock topshiriqlari uchun oddiy SVG chizmalar (koordinatalar matematik, y yuqoriga).
Rang: currentColor — qorong'i rejimda ham ko'rinadi. Shtrixlangan soha uchun to'ldirish yarim shaffof."""
import math

class Fig:
    def __init__(self, x0, x1, y0, y1, w=320, pad=18):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.w = w; self.s = (w - 2 * pad) / (x1 - x0); self.pad = pad
        self.h = round((y1 - y0) * self.s + 2 * pad)
        self.el = []

    def P(self, p):
        x, y = p
        return (round(self.pad + (x - self.x0) * self.s, 2), round(self.pad + (self.y1 - y) * self.s, 2))

    def axes(self, ox=True, oy=True, labels=("x", "y"), ticks=()):
        if ox:
            a, b = self.P((self.x0, 0)), self.P((self.x1, 0))
            self.el.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" class="ax" marker-end="url(#ar)"/>')
            self.el.append(f'<text x="{b[0]-8}" y="{b[1]-6}" class="lb">{labels[0]}</text>')
        if oy:
            a, b = self.P((0, self.y0)), self.P((0, self.y1))
            self.el.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" class="ax" marker-end="url(#ar)"/>')
            self.el.append(f'<text x="{b[0]+6}" y="{b[1]+10}" class="lb">{labels[1]}</text>')
        o = self.P((0, 0))
        if ox and oy: self.el.append(f'<text x="{o[0]-12}" y="{o[1]+14}" class="lb">0</text>')
        for (axis, v, txt) in ticks:
            if axis == "x":
                p = self.P((v, 0)); self.el.append(f'<line x1="{p[0]}" y1="{p[1]-3}" x2="{p[0]}" y2="{p[1]+3}" class="ln"/><text x="{p[0]}" y="{p[1]+15}" class="tk">{txt}</text>')
            else:
                p = self.P((0, v)); self.el.append(f'<line x1="{p[0]-3}" y1="{p[1]}" x2="{p[0]+3}" y2="{p[1]}" class="ln"/><text x="{p[0]-6}" y="{p[1]+4}" class="tk" text-anchor="end">{txt}</text>')
        return self

    def poly(self, pts, close=True, fill=False, dash=False):
        d = " ".join(f"{a},{b}" for a, b in map(self.P, pts))
        tag = "polygon" if close else "polyline"
        cls = "ln" + (" fl" if fill else "") + (" ds" if dash else "")
        self.el.append(f'<{tag} points="{d}" class="{cls}"/>')
        return self

    def seg(self, p, q, dash=False):
        return self.poly([p, q], close=False, dash=dash)

    def circle(self, c, r, fill=False, dash=False):
        p = self.P(c)
        self.el.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="{round(r*self.s,2)}" class="ln{" fl" if fill else ""}{" ds" if dash else ""}"/>')
        return self

    def curve(self, f, a, b, n=160, dash=False):
        pts = []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try:
                y = f(x)
            except Exception:
                continue
            if self.y0 - 1 <= y <= self.y1 + 1:
                pts.append((x, y))
        return self.poly(pts, close=False, dash=dash)

    def region(self, f_top, f_bot, a, b, n=120):
        top = [(a + (b - a) * i / n, f_top(a + (b - a) * i / n)) for i in range(n + 1)]
        bot = [(a + (b - a) * i / n, f_bot(a + (b - a) * i / n)) for i in range(n, -1, -1)]
        d = " ".join(f"{u},{v}" for u, v in map(self.P, top + bot))
        self.el.append(f'<polygon points="{d}" class="hatch"/>')
        return self

    def dot(self, p, label=None, dx=6, dy=-6, filled=True):
        q = self.P(p)
        self.el.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="2.6" class="{"dt" if filled else "ln"}"/>')
        if label: self.text(p, label, dx, dy)
        return self

    def text(self, p, s, dx=0, dy=0, anchor="start"):
        q = self.P(p)
        self.el.append(f'<text x="{q[0]+dx}" y="{q[1]+dy}" class="lb" text-anchor="{anchor}">{s}</text>')
        return self

    def label_mid(self, p, q, s, off=10):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        a, b = self.P(p), self.P(q)
        nx, ny = -(b[1] - a[1]), (b[0] - a[0]); L = math.hypot(nx, ny) or 1
        m = self.P((mx, my))
        self.el.append(f'<text x="{m[0]+nx/L*off}" y="{m[1]+ny/L*off+4}" class="tk" text-anchor="middle">{s}</text>')
        return self

    def right(self, v, p, q, size=0.35):
        def u(a, b):
            d = (b[0]-a[0], b[1]-a[1]); L = math.hypot(*d); return (d[0]/L*size, d[1]/L*size)
        a, b = u(v, p), u(v, q)
        return self.poly([(v[0]+a[0], v[1]+a[1]), (v[0]+a[0]+b[0], v[1]+a[1]+b[1]), (v[0]+b[0], v[1]+b[1])], close=False)

    def svg(self):
        defs = ('<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
                '<path d="M0,0 L8,4 L0,8 z" fill="currentColor"/></marker>'
                '<pattern id="hp" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="currentColor" stroke-width="1" opacity=".55"/></pattern></defs>')
        style = ('<style>.ln{fill:none;stroke:currentColor;stroke-width:1.6;stroke-linejoin:round}.ax{stroke:currentColor;stroke-width:1.1;opacity:.75}'
                 '.fl{fill:currentColor;fill-opacity:.08}.ds{stroke-dasharray:5 4}.dt{fill:currentColor}.hatch{fill:url(#hp);stroke:none}'
                 '.lb{font:italic 15px "Times New Roman",serif;fill:currentColor}.tk{font:13px "Times New Roman",serif;fill:currentColor}</style>')
        return f'<svg viewBox="0 0 {self.w} {self.h}" xmlns="http://www.w3.org/2000/svg" role="img">{style}{defs}{"".join(self.el)}</svg>'


def iso(p3, ang=35, k=0.5):
    """3D -> 2D kabinet proyeksiyasi (stereometriya chizmalari uchun)."""
    x, y, z = p3
    a = math.radians(ang)
    return (x + k * y * math.cos(a), z + k * y * math.sin(a))
