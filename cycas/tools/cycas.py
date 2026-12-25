#!/usr/bin/env python3
"""Reads CYCAS 2 drawings, symbols and settings files to the last byte.

  cycas.py FILE...            list everything in the files
  cycas.py --quiet FILE...    only say what is not understood
  cycas.py --svg [--view X0,Y0,X1,Y1] FILE...   the plan of each into FILE.svg here; signs of doors, marks of dimensions
                              and hatchings are worked out as the program does, and letters come from another font
"""
import math, os, struct, sys


class R:
    """A reader over one chunk that notes what it can't explain."""

    def __init__(self, data, notes, where):
        self.b, self.o, self.notes, self.where = data, 0, notes, where

    def left(self): return len(self.b) - self.o

    def take(self, n):
        if self.left() < n:
            raise ValueError(f'{self.where}: {n} bytes wanted at {self.o}, {self.left()} left')
        self.o += n
        return self.b[self.o - n:self.o]

    def u8(self): return self.take(1)[0]
    def u16(self): return struct.unpack('>H', self.take(2))[0]
    def u32(self): return struct.unpack('>I', self.take(4))[0]
    def d(self, n=None):
        v = struct.unpack(f'>{n or 1}d', self.take(8 * (n or 1)))
        return v if n else v[0]

    def points(self, n, k=2):
        v = self.d(n * k)
        return [v[i:i + k] for i in range(0, n * k, k)]

    def text(self, n):
        """Text field of n bytes. What stands after the first zero byte is left over from before."""
        return self.take(n).split(b'\0')[0].decode('latin-1')

    def zero(self, n, what=''):
        z = self.take(n)
        if any(z): self.notes.append(f'{self.where}: not zero at {self.o - n} {what}: {z.hex(" ")}')

    def one_of(self, v, allowed, what):
        if v not in allowed: self.notes.append(f'{self.where}: {what} is {v}')
        return v


def chunks(b, notes):
    o = 0
    while o < len(b):
        if o + 6 > len(b): raise ValueError(f'{len(b) - o} bytes after the last chunk')
        tag, n = b[o:o + 4].decode('latin-1'), struct.unpack('>H', b[o + 4:o + 6])[0]
        if o + 6 + n > len(b): raise ValueError(f'{tag} at {o} runs past the end')
        yield o, tag, R(b[o + 6:o + 6 + n], notes, f'{tag}@{o:#x}')
        o += 6 + n


def polygons(r, count):
    """Points with (999, 999) after each outline."""
    out, now = [], []
    for p in r.points(count):
        if p == (999.0, 999.0): out.append(now); now = []
        else: now.append(p)
    if now: r.notes.append(f'{r.where}: outline without an end mark')
    return out


# ------------------------------------------------------------------ settings

def version(r): return dict(version=r.u32() / 100)

SNAPS = 'ends crossings middles text_points centres arc_ends circle_crossings polygon_points measuring_points'.split()

def snap(r): return dict(size_px=r.u32(), on=[n for n in SNAPS if r.u32()])

def pen(r): return dict(number=r.u8(), name=r.text(80), width_mm=r.d(), rgb=r.d(3))

def linetype(r):
    e = dict(number=r.u8(), name=r.text(80), total_mm=r.d(), sections=r.u8())
    e['line_space_mm'] = r.points(3); return e

def render(r):
    e = dict(zip('size save_image format raytracing antialias sky clouds'.split(), [r.u32() for _ in range(7)])); e.update(command=r.text(80), image=r.text(256), rgb=r.d(3), ambient=r.u32()); return e

def printing(r):
    e = dict(paper_cm=r.d(2), scale=r.d(), margins_cm=r.d(4), landscape=r.u32())
    if r.where.startswith('PPR2'): e['colour'] = r.u32()   # the older PPRI has not got this
    e['command'] = r.text(128); return e

def plotting(r):
    e = dict(numbers=[r.u32() for _ in range(3)], paper_cm=r.d(2), scale=r.d(), step_cm=r.d(), file=r.text(256))
    e['start'], e['end'], e['command'] = r.text(256), r.text(256), r.text(256); return e

def dxf(r): return dict(numbers=[r.u32() for _ in range(4)])

def filtering(r): return dict(by=r.u32(), pen=r.u32(), line=r.u32())

def viewing(r): return dict(zip('exact_thickness all_black patterns guide_points room_borders'.split(), [r.u32() for _ in range(5)]))

def room_units(r): return dict(area_unit=r.u32(), area_text=r.text(40), volume_unit=r.u32(), volume_text=r.text(40))

def various(r):
    return dict(scale=r.d(), unknown=r.u32(), view=r.one_of(r.u32(), range(10), 'view'), angle_unit=r.u32(), figure_unit=r.u32(), link_dimensions=r.u32(), move_figures=r.u32())

def colours(r): return dict(background=r.d(3), active=r.d(3), guide=r.d(3))

def paths(r): return dict(paths=[r.text(256) for _ in range(6)])

def aspect(r): return dict(aspect=r.d(2))

def layer(r): return dict(number=r.u32(), name=r.text(80), back=r.u32(), unknown=[r.u32(), r.u32()])


# ------------------------------------------------------------------ elements

def head(r): return dict(layer=r.u16(), group=r.u16(), pen=r.u8(), line=r.u8())

def line(r): return dict(points=r.points(2))

def circle(r):
    v = r.d(7); return dict(centre=v[:2], radii=v[2:4], sweep=v[4], start=v[5], turned=v[6])

def spline(r): return dict(points=r.points(4))

def wall(r):
    e = dict(bottom=r.points(4, 3), top=r.points(4, 3)); nl, no = r.u32(), r.u32()
    e['material'] = r.text(40); e['gable'] = r.one_of(r.u8(), (0, 1), 'gable'); e['ridge'] = r.points(2, 3)
    if not e['gable'] and any(x for p in e['ridge'] for x in p): r.notes.append(f'{r.where}: a ridge without a gable')
    e['lines'] = [r.points(2) for _ in range(nl)]; e['openings'] = []
    for _ in range(no):
        o = dict(bottom=r.points(4, 3), top=r.points(4, 3))
        o['kind'] = r.one_of(r.u8(), (1, 2, 3), 'kind of opening'); o['symbol'] = r.one_of(r.u8(), range(8), 'opening symbol')
        o['leaf'] = r.one_of(r.u8(), range(4), 'door leaf'); o['base'], o['height'], o['stop_width'], o['stop_depth'] = r.d(4)
        e['openings'].append(o)
    return e

def text(r):
    e = dict(at=r.d(2), font=r.text(20)); r.zero(1); e['format'] = r.one_of(r.u8(), range(4), 'text format')
    e['angle'], e['size_mm'], e['width'], e['space'], e['line_spacing'], e['justified_width'] = r.d(6)
    t = r.take(r.left()); e['text'] = t.split(b'\0')[0].decode('latin-1')
    if t[-1:] != b'\0' or t.index(0) != len(t) - 1: r.notes.append(f'{r.where}: text does not end at its zero byte')
    return e

def room(r):
    e = dict(at=r.d(2), font=r.text(20)); r.zero(1)
    e['angle'], e['size_mm'], e['width'], e['space'], e['line_spacing'] = r.d(5)
    e['name'], e['number'] = r.text(128), r.text(40); e['factor'], e['base'], e['top'] = r.d(3)
    e['shown'] = [k for k in ('area', 'volume', 'name', 'number') if r.one_of(r.u8(), (0, 1), 'switch')]
    e['outlines'] = polygons(r, r.u32()); return e

def dim(r):
    e = dict(font=r.text(20)); r.zero(1); e['display'] = r.one_of(r.u8(), range(12), 'display'); e['mark'] = r.one_of(r.u8(), range(3), 'mark')
    e['angle'], e['size_mm'], e['width'], e['space'], e['gap'] = r.d(5); e['figure_pen'], e['figure_line'] = r.u8(), r.u8(); e['hline'] = r.d()
    n = r.u32(); e['kind'] = r.one_of(r.u8(), range(5), 'kind of dimension'); e['points'] = []
    for _ in range(n):
        p = dict(chain=r.d(2), measured=r.d(2)); p['length'], p['altered'], p['second'], p['unknown'] = r.d(4); p['figure_moved'] = r.d(2)
        if p['unknown']: r.notes.append(f'{r.where}: unknown value in a dimension point')
        e['points'].append(p)
    return e

def pattern(r):
    e = dict(pen2=r.u8(), line2=r.u8(), origin1=r.d(2), origin2=r.d(2)); e['angle1'], e['space1'], e['angle2'], e['space2'] = r.d(4)
    n = r.u32(); e['kind'] = r.one_of(r.u8(), range(4), 'kind of pattern'); e['rgb'] = r.d(3); e['outlines'] = polygons(r, n); return e

def solid(r):
    e = dict(material=r.text(40)); np, nf = r.u32(), r.u32(); e['flat'] = r.one_of(r.u8(), (0, 1), 'flat')
    sizes = [r.u32() for _ in range(nf)]; e['points'] = r.points(np, 3); e['faces'] = [[r.u32() for _ in range(k)] for k in sizes]
    if any(i >= np for f in e['faces'] for i in f): r.notes.append(f'{r.where}: face names a point that is not there')
    return e

def line3(r): return dict(points=r.points(2, 3))

def camera(r): return dict(eye=r.d(3), target=r.d(3), angle=r.d(), active=r.one_of(r.u32(), (0, 1), 'active'))

def light(r):
    e = dict(at=r.d(3), target=r.d(3), kind=r.one_of(r.u8(), (0, 1), 'kind of light'), shadow=r.one_of(r.u8(), (0, 1), 'shadow'))
    e['rgb'], e['size'], e['angle'] = r.d(3), r.d(), r.d(); return e

def old_pattern(r):
    e = dict(pen2=r.u8(), line2=r.u8(), origin1=r.d(2), origin2=r.d(2)); e['angle1'], e['space1'], e['angle2'], e['space2'] = r.d(4)
    e['outlines'] = polygons(r, r.u32()); return e

READ = dict(PATT=old_pattern, OCAM=camera, LIGH=light, LIN3=line3, OBJ3=solid, PAT2=pattern, LINE=line, CIRC=circle, SPLI=spline, WALL=wall, TEX2=text, ROO2=room, DIM3=dim)
SET = dict(CYCV=version, PSNP=snap, PPEN=pen, PLIN=linetype, PPO2=render, PPR2=printing, PPRI=printing, PHPG=plotting, PDXF=dxf,
           PFLT=filtering, PVIW=viewing, PROD=room_units, PMSC=various, PCOL=colours, PLOP=paths, PASR=aspect, LAYR=layer)


def read(b, notes):
    """Yields (offset, tag, dict) for every chunk."""
    for o, tag, r in chunks(b, notes):
        if tag in READ: e = head(r); e.update(READ[tag](r))
        elif tag in SET: e = SET[tag](r)
        else:
            notes.append(f'{r.where}: chunk of {r.left()} bytes not read'); r.take(r.left()); e = {}
        if r.left(): notes.append(f'{r.where}: {r.left()} bytes left over')
        yield o, tag, e


def short(v):
    if isinstance(v, float): return f'{v:.6g}'
    if isinstance(v, (tuple, list)): return '(' + ' '.join(short(x) for x in v) + ')'
    if isinstance(v, dict): return ' '.join(f'{k}={short(x)}' for k, x in v.items())
    return repr(v) if isinstance(v, str) else str(v)


# ------------------------------------------------------------------ the plan as SVG

GUIDE = 99

def figure(v, display):
    """The figure of a length in metres, as the program writes it. The architects' display has centimetres below one metre."""
    if display == 0:   # the millimetres stand high behind the centimetres
        mm = round(v * 1000); t = f'{mm // 1000}.{mm % 1000 // 10:02d}' if mm >= 1000 else str(mm // 10)
        return t + (str(mm % 10).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')) if mm % 10 else '')
    if display in (1, 2, 3): t = f'{v * (1, 100, 1000)[display - 1]:.{(3, 1, 1)[display - 1]}f}'; return t
    if display in (4, 5): return f'{v / (.0254, .3048)[display - 4]:.4f}'
    k = 2 ** (display - 5); n = round(v / .0254 * k); ft, n = divmod(n, 12 * k); i, n = divmod(n, k)
    while n and n % 2 == 0: n //= 2; k //= 2
    return f"{ft}'-{i}" + (f' {n}/{k}' if n else '') + '"'

def area_of(rings):
    return sum(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1])) / 2 for q in rings)

class Plan:
    """Takes metres and draws in millimetres on paper. Texts are drawn in any sans font: the program's own strokes are not in the file."""
    def __init__(self): self.out, self.box, self.pens, self.lines, self.scale, self.clips = [], [], {}, {}, 100, 0

    def mm(self, p): k = 1000 / self.scale; return f'{p[0] * k:.6g} {-p[1] * k:.6g}'

    def add(self, s, *points): self.out.append(s); self.box += points

    def style(self, e, pen=None, kind=None):
        n = e['pen'] if pen is None else pen; k = e['line'] if kind is None else kind
        rgb, mm = ((1, .09, 1), .13) if n == GUIDE else (self.pens[n]['rgb'], self.pens[n]['width_mm']) if n in self.pens else ((0, 0, 0), .13)
        s = f'stroke="rgb({",".join(str(round(c * 255)) for c in rgb)})" stroke-width="{mm:.4g}"'
        t = self.lines.get(k)
        if t and t['sections']: s += ' stroke-dasharray="' + ' '.join(f'{v:.4g}' for q in t['line_space_mm'][:t['sections']] for v in q) + '"'
        return s

    def path(self, q, st, closed=False):
        q = [tuple(p[:2]) for p in q]
        self.add(f'<path d="M{" L".join(self.mm(p) for p in q)}{" Z" if closed else ""}" {st}/>', *q)

    def ellipse(self, c, radii, start, sweep, turned, st):
        n = max(8, int(abs(sweep) * 24)); cs, sn = math.cos(turned), math.sin(turned); q = []
        for i in range(n + 1):
            a = start + sweep * i / n; x, y = radii[0] * math.cos(a), radii[1] * math.sin(a); q.append((c[0] + x * cs - y * sn, c[1] + x * sn + y * cs))
        self.path(q, st)

    def words(self, p, t, size_mm, angle, anchor, e, pen=None):
        c = self.style(e, pen, 0).split('"')[1]; t = t.replace('&', '&amp;').replace('<', '&lt;')
        self.add(f'<text transform="translate({self.mm(p)}) rotate({-math.degrees(angle):.5g})" font-size="{size_mm * 1.35:.4g}" font-family="sans-serif" text-anchor="{anchor}" fill="{c}" stroke="none">{t}</text>', p)

    def opening(self, o, e):
        """The sign of a door or a window: only its number is in the file. The corners 0 and 1 are on the outer side."""
        a, b, c, d = (p[:2] for p in o['bottom']); w = math.dist(a, b); deep = math.dist(b, c)
        if not w or not deep: return
        u = ((b[0] - a[0]) / w, (b[1] - a[1]) / w); v = ((c[0] - b[0]) / deep, (c[1] - b[1]) / deep); k, n = o['kind'], o['symbol']; st = self.style(e, 0, 0); dash = self.style(e, 0, 1)
        at = lambda i, j: (a[0] + u[0] * i + v[0] * j, a[1] + u[1] * i + v[1] * j)
        F = .08   # width and depth of a frame
        if k == 1:
            if n in (1, 2, 3, 4): self.path([at(0, 0), at(w, 0)], st)
            if n in (3, 4): self.path([at(0, deep), at(w, deep)], st)
            if n in (5, 6): self.path([at(0, 0), at(w, 0)], dash); self.path([at(0, deep), at(w, deep)], dash)
            if n in (2, 4, 6): self.path([at(-.1, deep / 2), at(w + .1, deep / 2)], self.style(e, 1, 3))
        def frame(panes, y=0, more=0):   # two lines, posts between the panes, and a line for each pane; behind a stop it's wider at both ends
            self.path([at(0, 0), at(w, 0)], st); self.path([at(0, y), at(w, y)], st); self.path([at(-more, y + F), at(w + more, y + F)], st)
            edges = [F - more] + [w * i / panes + d for i in range(1, panes) for d in (-F / 2, F / 2)] + [w + more - F]
            for i in edges: self.path([at(i, y), at(i, y + F)], st)
            for a, b in zip(edges[::2], edges[1::2]): self.path([at(a, y + F / 2), at(b, y + F / 2)], st)
        if k == 3 and n:
            more = o['stop_width'] if o['stop_depth'] else 0; frame((n + 1) // 2, o['stop_depth'], more)
            if n % 2 == 0: self.path([at(-more, deep), at(w + more, deep)], st)
        if k == 2 and n:
            hinge, out = o['leaf'] & 1, o['leaf'] & 2; y0 = 0 if out else o['stop_depth'] or deep; m = -1 if out else 1
            def leaf(i, r, s, y, m, kind=0):   # hinge at i, leaf r long, closing towards s
                t = self.style(e, 0, kind); self.path([at(i, y), at(i, y + m * r)], t)
                self.path([at(i + s * r * math.sin(a * math.pi / 48), y + m * r * math.cos(a * math.pi / 48)) for a in range(25)], t)
            side = lambda i: w - i if hinge else i
            s = -1 if hinge else 1
            if n == 1: leaf(side(0), w, s, y0, m)
            elif n == 2: leaf(0, w / 2, 1, y0, m); leaf(w, w / 2, -1, y0, m)
            elif n == 3: leaf(side(0), w / 2, s, y0, m); leaf(side(w), w / 2, -s, deep if out else 0, -m); self.path([at(w / 2, 0), at(w / 2, deep)], st)
            elif n == 4: frame(1); leaf(w - F, w - 2 * F, -1, F, 1, 1)   # seen only with the hinge at corner 1
            elif n == 5: frame(2); leaf(F, w / 2 - 1.5 * F, 1, F, 1, 1); leaf(w - F, w / 2 - 1.5 * F, -1, F, 1, 1)
            else:   # a leaf wider than the opening: the other post is 0.07 outside of it
                self.path([at(0, 0), at(w, 0)], st); self.path([at(w - F, F), at(w, F)], st)
                for j in (0, F): self.path([at(-.07, j), at(0, j)], st)
                for i in (F, w - F, -.07, -.15): self.path([at(i, 0), at(i, F)], st)
                self.path([at(-.15, F / 2), at(F, F / 2)], st); leaf(w - F, w - .01, -1, F, 1)

    def dimension(self, e):
        st = self.style(e); q = e['points']; pen = e['figure_pen']; k = self.scale / 1000; gap = e['gap'] * e['size_mm'] * k; high = e['hline'] * e['size_mm'] * k   # both count in heights of the figures
        put = lambda p, t, a, m=(0, 0): self.words((p[0] - math.sin(a) * gap + m[0], p[1] + math.cos(a) * gap + m[1]), t, e['size_mm'], a, 'middle', e, pen)
        if e['kind'] == 0:
            cs, sn = math.cos(e['angle']), math.sin(e['angle'])
            self.path([q[0]['chain'], q[-1]['chain']], st)
            to = lambda p, i, j: (p[0] + (i * cs - j * sn) * k, p[1] + (i * sn + j * cs) * k)   # millimetres along and across the line
            for i, p in enumerate(p['chain'] for p in q):
                self.path([to(p, 0, high / k), to(p, 0, -high / k)], st)
                if e['mark'] == 0: self.path([to(p, .707, .707), to(p, -.707, -.707)], st)
                elif e['mark'] == 1: self.ellipse(p, (.335 * k, .335 * k), 0, 2 * math.pi, 0, st)
                else:
                    for d in [1] * (i < len(q) - 1) + [-1] * (i > 0): self.path([p, to(p, 1.21 * d, .32), to(p, 1.21 * d, -.32)], st, True)
            for a, b in zip(q, q[1:]):
                m = [(a['chain'][i] + b['chain'][i]) / 2 for i in (0, 1)]
                put(m, '*' + figure(b['altered'], e['display']) if b['altered'] else figure(b['length'], e['display']), e['angle'], b['figure_moved'])
                if b['second']: put((m[0] + sn * 3 * gap + sn * e['size_mm'] * k, m[1] - cs * 3 * gap - cs * e['size_mm'] * k), figure(b['second'], e['display']), e['angle'])
        elif e['kind'] in (1, 2):   # radius: centre, point on the circle, end; diameter: centre, the two ends of the dimension line
            a, b = q[1]['chain'], q[2]['chain']; self.path([a, b], st); L = math.dist(q[0]['chain'], a) if e['kind'] == 1 else math.dist(a, b)
            an = math.atan2(b[1] - a[1], b[0] - a[0]); an += math.pi if abs(an) > math.pi / 2 + 1e-9 else 0
            put([(a[i] + b[i]) / 2 for i in (0, 1)], ('R ' if e['kind'] == 1 else 'D ') + figure(L, e['display']), an)
        elif e['kind'] == 4:
            c, a, b = (p['chain'] for p in q); r = math.dist(c, a); s0 = math.atan2(a[1] - c[1], a[0] - c[0]); sw = (math.atan2(b[1] - c[1], b[0] - c[0]) - s0) % (2 * math.pi)
            if r: self.ellipse(c, (r, r), s0, sw, 0, st); m = s0 + sw / 2; put((c[0] + r * math.cos(m), c[1] + r * math.sin(m)), f'{math.degrees(sw):.2f}°', m - math.pi / 2 + (math.pi if math.sin(m) < -1e-9 else 0))
        else:
            r = e['size_mm'] / 2 * k; up = r * math.sqrt(3)   # a triangle that stands on the point, as wide as the figures are high
            for p in q[1:]:
                x, y = p['chain']; v = y - q[0]['chain'][1]
                if not v: continue
                self.path([(x + r, y + up), (x, y), (x - r, y + up), (x + 9 * r, y + up)], st)
                self.words((x - r, y + up + gap), '+-'[v < 0] + ' ' + figure(abs(v), e['display']), e['size_mm'], 0, 'start', e, pen)

    def fill(self, e):
        rings = e['outlines']; d = ' '.join('M' + ' L'.join(self.mm(p) for p in q) + ' Z' for q in rings); pts = [p for q in rings for p in q]
        kind = e.get('kind', 1 if e['space2'] else 0)
        if kind == 3: self.add(f'<path d="{d}" fill="rgb({",".join(str(round(c * 255)) for c in e["rgb"])})" fill-rule="evenodd" stroke="none"/>', *pts); return
        self.clips += 1; self.add(f'<clipPath id="c{self.clips}"><path d="{d}" clip-rule="evenodd"/></clipPath><g clip-path="url(#c{self.clips})">', *pts); box = self.box; self.box = []
        rows = [(e['origin1'], e['angle1'], e['space1'], e['pen'], e['line'])]
        if kind == 1: rows.append((e['origin2'], e['angle2'], e['space2'], e['pen2'], e['line2']))
        for (ox, oy), an, sp, pen, ln in rows if kind != 2 else []:
            if sp <= 0: continue
            nx, ny = -math.sin(an), math.cos(an); t = [(x - ox) * nx + (y - oy) * ny for x, y in pts]; l = [(x - ox) * ny - (y - oy) * nx for x, y in pts]
            i = math.ceil(min(t) / sp)
            while i * sp <= max(t):
                self.path([(ox + nx * i * sp + ny * j, oy + ny * i * sp - nx * j) for j in (min(l), max(l))], self.style(e, pen, ln)); i += 1
        if kind == 2:
            sp = e['space1'] or .1; cs, sn = math.cos(e['angle1']), math.sin(e['angle1']); ox, oy = e['origin1']
            u = [((x - ox) * cs + (y - oy) * sn) / sp for x, y in pts]; v = [((y - oy) * cs - (x - ox) * sn) / sp for x, y in pts]
            for i in range(math.ceil(min(u)), math.floor(max(u)) + 1):
                for j in range(math.ceil(min(v)), math.floor(max(v)) + 1):
                    x, y = self.mm((ox + (i * cs - j * sn) * sp, oy + (i * sn + j * cs) * sp)).split(); self.add(f'<path d="M{x} {y} L{float(x) + .01:.6g} {y}" ' + self.style(e, None, 0) + '/>')
        self.box = box; self.out.append('</g>')

    def element(self, tag, e):
        st = self.style(e) if 'pen' in e else ''
        if tag == 'PPEN': self.pens[e['number']] = e
        elif tag == 'PLIN': self.lines[e['number']] = e
        elif tag == 'PMSC': self.scale = e['scale']
        elif tag == 'LINE': self.path(e['points'], st)
        elif tag == 'LIN3': self.path(e['points'], st)
        elif tag == 'CIRC': self.ellipse(e['centre'], e['radii'], e['start'], e['sweep'], e['turned'], st)
        elif tag == 'SPLI':
            a, b, c, d = e['points']; self.add(f'<path d="M{self.mm(a)} C{self.mm(b)} {self.mm(c)} {self.mm(d)}" ' + st + '/>', a, b, c, d)
        elif tag == 'WALL':
            for q in e['lines']: self.path(q, st)
            for o in e['openings']: self.opening(o, e)
        elif tag == 'OBJ3':
            for f in e['faces']: self.path([e['points'][i] for i in f], st, True)
        elif tag == 'TEX2':
            for t in [e['text']]: self.words(e['at'], t, e['size_mm'], e['angle'], ('start', 'end', 'middle', 'start')[e['format']], e)
        elif tag == 'ROO2':
            for q in e['outlines']: self.path(q, st, True)
            v = area_of(e['outlines']); t = [e['name'], e['number'], f'{abs(v) * e["factor"]:.2f} QM', f'{abs(v) * (e["top"] - e["base"]):.2f} CBM']; step = e['size_mm'] * e['line_spacing'] / 1000 * self.scale
            for i, x in enumerate(x for x, k in zip(t, ('name', 'number', 'area', 'volume')) if k in e['shown']): self.words((e['at'][0] + math.sin(e['angle']) * step * i, e['at'][1] - math.cos(e['angle']) * step * i), x, e['size_mm'], e['angle'], 'start', e)
        elif tag == 'DIM3': self.dimension(e)
        elif tag in ('PAT2', 'PATT'): self.fill(e)

    def svg(self, view=None):
        if view: x0, y0, x1, y1 = view
        else:
            xs, ys = [p[0] for p in self.box] or [0, 1], [p[1] for p in self.box] or [0, 1]; m = .5; x0, y0, x1, y1 = min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m
        k = 1000 / self.scale; w, h = (x1 - x0) * k, (y1 - y0) * k
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * 3.75:.0f}" height="{h * 3.75:.0f}" viewBox="{x0 * k:.6g} {-y1 * k:.6g} {w:.6g} {h:.6g}"><rect x="{x0 * k:.6g}" y="{-y1 * k:.6g}" width="{w:.6g}" height="{h:.6g}" fill="white"/>'
                f'<g fill="none" stroke-linecap="round">' + '\n'.join(self.out) + '</g></svg>\n')


def main(a):
    quiet = '--quiet' in a; svg = '--svg' in a; view = None
    if '--view' in a: i = a.index('--view'); view = [float(v) for v in a[i + 1].split(',')]; del a[i:i + 2]
    for f in [x for x in a if x not in ('--quiet', '--svg')]:
        notes = []; b = open(f, 'rb').read(); print('##', f, len(b)); plan = Plan()
        try:
            for o, tag, e in read(b, notes):
                if not quiet and not svg: print(f'{o:#x} {tag} {short(e)}')
                if svg: plan.element(tag, e)
        except ValueError as x: notes.append(str(x))
        if svg: open(os.path.basename(f) + '.svg', 'w').write(plan.svg(view))
        for n in sorted(set(notes)): print('  !', n)


if __name__ == '__main__': main(sys.argv[1:])
