#!/usr/bin/env python3
"""Maakt de uitlegplaatjes (inline SVG) voor de beginnerscursus Muziek -> cursus-bron/fig/m<h>-<n>.svg
(n = nummer van het kaartje in de bron). Zelfde stijl als maakfig.py: currentColor + vaste kleuren,
zodat ze in licht en donker werken.  Gebruik:  python3 cursus-bron/bouw/maakfig_muziek.py
"""
import math, html, pathlib

OUT = pathlib.Path(__file__).resolve().parents[1] / 'fig'
BL, GR, OR, RD, PU, GO, GY = '#3B82C4', '#2E9E6B', '#E08A1E', '#D9534F', '#8E6BD0', '#C9A227', '#8A8F9C'
CC = 'currentColor'
FIGS = {}

def fig(name, w, h, label):
    def deco(f):
        FIGS[name] = (w, h, label, f)
        return f
    return deco

# ------------------------------------------------------------------ basis-helpers (als in maakfig.py)
def T(x, y, s, size=13, a='middle', b=False, col=CC, op=None, it=False):
    at = ' font-weight="700"' if b else ''
    at += f' fill-opacity="{op}"' if op is not None else ''
    at += ' font-style="italic"' if it else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" fill="{col}"{at}>{html.escape(s, quote=False)}</text>'

def R(x, y, w, h, col=GY, op=.2, rx=6, sw=1.5, stroke=None, sop=1):
    st = stroke or col
    s = f' stroke="{st}" stroke-width="{sw}" stroke-opacity="{sop}"' if sw else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{col}" fill-opacity="{op}"{s}/>'

def C(cx, cy, r, col=GY, op=.2, sw=1.5, stroke=None):
    st = stroke or col
    s = f' stroke="{st}" stroke-width="{sw}"' if sw else ''
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" fill-opacity="{op}"{s}/>'

def L(x1, y1, x2, y2, col=CC, sw=2, dash=None, op=None, cap='round'):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' stroke-opacity="{op}"' if op is not None else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="{cap}"{d}{o}/>'

def P(d, col=CC, sw=2, fill='none', fop=None, op=None):
    f = f' fill-opacity="{fop}"' if fop is not None else ''
    o = f' stroke-opacity="{op}"' if op is not None else ''
    s = f' stroke="{col}" stroke-width="{sw}"' if sw else ' stroke="none"'
    return f'<path d="{d}" fill="{fill}"{f}{s}{o} stroke-linecap="round" stroke-linejoin="round"/>'

def head(x, y, ang, col, size=9):
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    p = [(x, y), (x + size * math.cos(a1), y + size * math.sin(a1)), (x + size * math.cos(a2), y + size * math.sin(a2))]
    return f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in p)}" fill="{col}"/>'

def A(x1, y1, x2, y2, col=CC, sw=2, size=9):
    ang = math.atan2(y2 - y1, x2 - x1)
    ex, ey = x2 - math.cos(ang) * size * .6, y2 - math.sin(ang) * size * .6
    return L(x1, y1, ex, ey, col, sw) + head(x2, y2, ang, col, size)

def wave(x0, w, cy, amp, per=2, n=120):
    pts = [(x0 + i * w / n, cy - amp * math.sin(per * 2 * math.pi * i / n)) for i in range(n + 1)]
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)

# ------------------------------------------------------------------ notenschrift-helpers
class Balk:
    """Notenbalk. p = plek: 0 = onderste lijn (E in de G-sleutel), 1 = eerste ruimte (F), 2 = lijn 2 (G), …, -2 = middelste C."""
    def __init__(self, x0, x1, yb, gap=12):
        self.x0, self.x1, self.yb, self.gap = x0, x1, yb, gap
    def y(self, p):
        return self.yb - p * self.gap / 2
    def lijnen(self, col=CC, op=.8):
        return ''.join(L(self.x0, self.y(2 * i), self.x1, self.y(2 * i), col, 1.3, op=op, cap='butt') for i in range(5))
    def streep(self, x, dik=False):
        return L(x, self.y(8), x, self.y(0), CC, 2.6 if dik else 1.4, cap='butt')
    def noot(self, x, p, soort='kwart', col=CC, steel=None):
        """soort: hele, halve, kwart, achtste."""
        y = self.y(p); g = self.gap
        rx, ry = g * .62, g * .43
        open_ = soort in ('hele', 'halve')
        s = ''
        # hulplijntjes
        if p <= -2:
            for q in range(-2, p - 1, -2):
                s += L(x - rx - 5, self.y(q), x + rx + 5, self.y(q), col, 1.4, cap='butt')
        if p >= 10:
            for q in range(10, p + 1, 2):
                s += L(x - rx - 5, self.y(q), x + rx + 5, self.y(q), col, 1.4, cap='butt')
        fill = 'none' if open_ else col
        s += (f'<ellipse cx="{x}" cy="{y}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate(-20 {x} {y})" '
              f'fill="{fill}" stroke="{col}" stroke-width="{2 if open_ else 1}"/>')
        if soort != 'hele':
            op = steel if steel else ('up' if p < 4 else 'down')
            if op == 'up':
                sx = x + rx - .8; s += L(sx, y - 1, sx, y - g * 3.2, col, 1.5, cap='butt')
                if soort == 'achtste':
                    ty = y - g * 3.2
                    s += P(f'M{sx} {ty} C{sx + 2} {ty + 8} {sx + 12} {ty + 10} {sx + 9} {ty + 22}', col, 1.8)
            else:
                sx = x - rx + .8; s += L(sx, y + 1, sx, y + g * 3.2, col, 1.5, cap='butt')
                if soort == 'achtste':
                    ty = y + g * 3.2
                    s += P(f'M{sx} {ty} C{sx + 2} {ty - 8} {sx + 12} {ty - 10} {sx + 9} {ty - 22}', col, 1.8)
        return s
    def gsleutel(self, x, col=CC):
        """Gestileerde G-sleutel; de krul draait om lijn 2 (de G)."""
        g = self.gap / 10; cy = self.y(2)
        pts = ('M 3 1 C -2 3 -5 -1 -2 -4 C 3 -9 10 -4 8 3 C 6 10 -6 12 -9 4 C -12 -4 -5 -10 0 -15 '
               'C 5 -20 8 -27 6 -33 C 4 -39 -3 -37 -3 -29 C -3 -18 4 8 4 20 C 4 26 -2 27 -4 23')
        out = []
        for tok in pts.split():
            try:
                out.append(float(tok))
            except ValueError:
                out.append(tok)
        d, i, k = '', 0, 0
        while i < len(out):
            t = out[i]
            if isinstance(t, str):
                d += t + ' '; i += 1; k = 0; continue
            v = x + t * g * 1.15 if k % 2 == 0 else cy + t * g * 1.15
            d += f'{v:.1f} '; i += 1; k += 1
        return P(d.strip(), col, 2.4) + C(x - 4 * g * 1.15, cy + 23 * g * 1.15, 2.6, col, 1, 0)
    def fsleutel(self, x, col=CC):
        """F-sleutel: begint met een bolletje op lijn 4 (de F), met twee puntjes eromheen."""
        y4 = self.y(6); g = self.gap
        s = C(x, y4, g * .32, col, 1, 0)
        s += P(f'M{x} {y4} C{x} {y4 - g * 1.2} {x + g * 1.9} {y4 - g * 1.3} {x + g * 1.9} {y4 + g * .1} '
               f'C{x + g * 1.9} {y4 + g * 1.6} {x + g * .6} {y4 + g * 2.6} {x - g * .4} {y4 + g * 3.1}', col, 2.4)
        s += C(x + g * 2.5, y4 - g * .5, 1.9, col, 1, 0) + C(x + g * 2.5, y4 + g * .5, 1.9, col, 1, 0)
        return s
    def maatsoort(self, x, boven, onder):
        return T(x, self.y(5) + 1, str(boven), self.gap * 1.9, b=True) + T(x, self.y(1) + 1, str(onder), self.gap * 1.9, b=True)

def taart(cx, cy, r, n, col):
    """Taart in n gelijke stukken (n = 1, 2, 4, 8)."""
    s = C(cx, cy, r, col, .3, 2)
    if n > 1:
        for i in range(n):
            a = -math.pi / 2 + i * 2 * math.pi / n
            s += L(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a), col, 1.6)
    return s

# ------------------------------------------------------------------ HOOFDSTUK 1
@fig('m1-1', 360, 200, 'Twee golven: een trage golf is een lage toon, een snelle golf is een hoge toon')
def _():
    s = T(180, 20, 'Hoe sneller het trilt, hoe hoger de toon', 13, b=True)
    s += T(14, 58, 'laag', 13, 'start', b=True, col=BL) + T(14, 74, '110 Hz', 11, 'start', op=.75)
    s += L(70, 62, 340, 62, CC, 1, op=.25) + P(wave(70, 270, 62, 22, 2), BL, 2.4)
    s += T(14, 138, 'hoog', 13, 'start', b=True, col=OR) + T(14, 154, '440 Hz', 11, 'start', op=.75)
    s += L(70, 142, 340, 142, CC, 1, op=.25) + P(wave(70, 270, 142, 22, 8, 400), OR, 2.2)
    s += T(205, 190, 'even lang stukje tijd: 4 keer zoveel trillingen', 11, op=.75)
    return s

@fig('m1-2', 360, 176, 'Twee rijen blokjes: gelijke tikken, en een ritme van lang en kort')
def _():
    s = T(180, 20, 'Ritme = hoe lang elke toon duurt', 13, b=True)
    s += T(14, 52, 'zelfde lengte', 11, 'start', op=.75)
    for i in range(8):
        s += R(20 + i * 41, 60, 34, 22, GY, .45, 4)
    s += T(14, 112, 'lang en kort: een ritme', 11, 'start', op=.75)
    x = 20
    for w, col in [(2, GR), (1, GR), (1, GR), (2, GR), (1, PU), (1, PU)]:
        ww = w * 41 - 7
        s += R(x, 120, ww, 22, col, .5, 4); x += w * 41
    s += A(20, 160, 342, 160, CC, 1.4, 7) + T(330, 154, 'tijd', 11, 'end', op=.75)
    return s

@fig('m1-3', 360, 184, 'Bovenaan een ritme van lange en korte tonen, eronder de tel die gelijkmatig doortikt')
def _():
    s = T(180, 20, 'Het ritme danst, de tel loopt gelijk door', 13, b=True)
    s += T(14, 48, 'ritme', 12, 'start', b=True, col=PU)
    x = 30
    for w in [1, 1, 2, 0.5, 0.5, 1, 2, 1]:
        ww = w * 36 - 5
        s += R(x, 56, ww, 18, PU, .5, 4); x += w * 36
    s += T(14, 112, 'tel', 12, 'start', b=True, col=GR)
    for i in range(9):
        s += L(30 + i * 36, 50, 30 + i * 36, 140, CC, 1, '2 4', .3)
        s += C(30 + i * 36 + 2, 128, 7, GR, .7, 0)
    s += T(180, 172, 'tik, tik, tik: zoals je voet meetikt of een klok tikt', 11, op=.75)
    return s

@fig('m1-4', 360, 160, 'Acht tellen in twee maten van vier, met maatstrepen; de eerste tel van elke maat is groot')
def _():
    s = T(180, 20, 'Tellen in groepjes: maten', 13, b=True)
    s += L(20, 50, 20, 110, CC, 1.6) + L(180, 50, 180, 110, CC, 1.6) + L(340, 50, 340, 110, CC, 2.6)
    for m in range(2):
        for i in range(4):
            cx = 40 + m * 160 + i * 38
            s += C(cx, 80, 14 if i == 0 else 7, OR if i == 0 else GY, .75 if i == 0 else .6, 0)
            s += T(cx, 128, ['EEN', 'twee', 'drie', 'vier'][i], 12 if i == 0 else 11, b=(i == 0))
        s += T(100 + m * 160, 44, f'maat {m + 1}', 11, op=.75)
    s += T(180, 152, '↑ maatstreep', 11, op=.75)
    return s

@fig('m1-5', 360, 200, 'De maatsoort 4/4 met een drumpatroon: basdrum op tel 1 en 3, klap op tel 2 en 4')
def _():
    s = T(180, 20, '4/4: vier tellen per maat', 13, b=True)
    s += T(40, 82, '4', 30, b=True) + T(40, 114, '4', 30, b=True) + L(26, 88, 54, 88, CC, 1.2, op=.4)
    s += T(40, 140, '4 tellen', 10, op=.75) + T(40, 152, 'per maat', 10, op=.75)
    x0 = 150
    for i in range(4):
        s += T(x0 + i * 50, 52, str(i + 1), 14, b=True)
    s += T(132, 88, 'basdrum', 11, 'end') + T(132, 128, 'klap', 11, 'end')
    for i in range(4):
        cx = x0 + i * 50
        s += R(cx - 18, 70, 36, 26, GY, .12, 5, 1, sop=.4) + R(cx - 18, 110, 36, 26, GY, .12, 5, 1, sop=.4)
        if i in (0, 2):
            s += C(cx, 83, 9, BL, .75, 0)
        else:
            s += C(cx, 123, 9, OR, .75, 0)
    s += T(225, 170, 'boem - KLAP - boem - KLAP', 12, b=True)
    s += T(225, 188, 'zo klinken de meeste popliedjes', 11, op=.75)
    return s

@fig('m1-6', 360, 190, 'Twee maten 3/4: UM-pa-pa; de zware tel valt steeds op de andere voet')
def _():
    s = T(180, 20, '3/4: de wals (UM-pa-pa)', 13, b=True)
    s += L(30, 46, 30, 104, CC, 1.6) + L(180, 46, 180, 104, CC, 1.6) + L(330, 46, 330, 104, CC, 2.6)
    voet = ['L', 'R', 'L', 'R', 'L', 'R']
    for m in range(2):
        for i in range(3):
            k = m * 3 + i; cx = 60 + m * 150 + i * 45
            s += C(cx, 74, 14 if i == 0 else 7, OR if i == 0 else GY, .75 if i == 0 else .6, 0)
            s += T(cx, 124, ['UM', 'pa', 'pa'][i], 12 if i == 0 else 11, b=(i == 0))
            vc = BL if voet[k] == 'L' else GR
            s += R(cx - 11, 136, 22, 20, vc, .35 if i else .7, 9, 1.2) + T(cx, 151, voet[k], 11, b=True)
    s += T(180, 180, 'tel 1 valt eerst op links, dan op rechts: je gaat draaien', 11, op=.75)
    return s

@fig('m1-7', 360, 170, 'Een schaal van 40 tot 200 bpm: langzaam, gemiddeld en snel, met voorbeelden')
def _():
    s = T(180, 20, 'Tempo in bpm (tellen per minuut)', 13, b=True)
    x = lambda b: 20 + (b - 40) * 320 / 160
    s += R(x(40), 60, x(80) - x(40), 22, BL, .4, 0, 0) + R(x(80), 60, x(140) - x(80), 22, GR, .4, 0, 0) + R(x(140), 60, x(200) - x(140), 22, OR, .45, 0, 0)
    s += R(x(40), 60, x(200) - x(40), 22, GY, 0, 4, 1.2)
    s += T((x(40) + x(80)) / 2, 76, 'langzaam', 11, b=True) + T((x(80) + x(140)) / 2, 76, 'gemiddeld', 11, b=True) + T((x(140) + x(200)) / 2, 76, 'snel', 11, b=True)
    for b in (40, 60, 80, 100, 120, 140, 160, 180, 200):
        s += L(x(b), 82, x(b), 88, CC, 1.2) + T(x(b), 100, str(b), 10, op=.8)
    for b, t, y in [(60, 'klok: 1 per seconde', 124), (110, 'veel pop', 124), (170, 'drum-\'n-bass', 124)]:
        s += L(x(b), 106, x(b), y - 11, CC, 1, '2 3', .5) + T(x(b), y, t, 10)
    s += T(x(60), 138, 'rustige hartslag: 60-80', 10)
    s += T(180, 162, '120 bpm = 2 tellen per seconde', 11, op=.75)
    return s

# ------------------------------------------------------------------ HOOFDSTUK 2
@fig('m2-1', 360, 196, 'Notenbalk met vijf genummerde lijnen en vier ruimtes; omhoog is hoger, naar rechts is de tijd')
def _():
    b = Balk(60, 300, 140, 18)
    s = T(180, 20, 'De notenbalk: 5 lijnen, 4 ruimtes', 13, b=True)
    s += b.lijnen()
    for i in range(5):
        s += T(52, b.y(2 * i) + 4, str(i + 1), 11, 'end', b=True, col=BL)
    for i in range(4):
        s += T(308, b.y(2 * i + 1) + 4, f'ruimte {i + 1}', 10, 'start', col=GR)
    for k, p in enumerate([0, 1, 2, 3, 4, 5, 6, 7, 8]):
        s += b.noot(90 + k * 25, p, 'hele', OR if k == 0 else CC)
    s += A(24, 150, 24, 60, CC, 1.6, 7) + T(12, 50, 'hoger', 11, 'start', op=.8)
    s += A(60, 178, 300, 178, CC, 1.4, 7) + T(180, 192, 'tijd: eerst links, dan rechts', 11, op=.75)
    s += T(52, b.y(8) - 12, 'lijn', 10, 'end', col=BL, op=.85)
    return s

@fig('m2-2', 360, 200, 'Pianotoetsen van C tot C met de letternamen en do-re-mi eronder; na zeven tonen begint het opnieuw')
def _():
    s = T(180, 20, 'Zeven namen, en dan weer opnieuw', 13, b=True)
    kw, x0, y0, kh = 40, 20, 34, 104
    let = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C']
    sol = ['do', 're', 'mi', 'fa', 'sol', 'la', 'si', 'do']
    for i in range(8):
        col = '#F5C27A' if i in (0, 7) else '#FFFFFF'
        s += f'<rect x="{x0 + i * kw}" y="{y0}" width="{kw}" height="{kh}" fill="{col}" stroke="#555" stroke-width="1.2"/>'
        s += f'<text x="{x0 + i * kw + kw / 2}" y="{y0 + kh - 10}" font-size="14" text-anchor="middle" fill="#222" font-weight="700">{let[i]}</text>'
        s += T(x0 + i * kw + kw / 2, y0 + kh + 20, sol[i], 12, col=GR, b=True)
    for i in (0, 1, 3, 4, 5):
        s += f'<rect x="{x0 + (i + 1) * kw - 12}" y="{y0}" width="24" height="62" fill="#222" stroke="#222"/>'
    s += P(f'M{x0 + kw / 2} {y0 + kh + 30} L{x0 + kw / 2} {y0 + kh + 38} L{x0 + 7.5 * kw} {y0 + kh + 38} L{x0 + 7.5 * kw} {y0 + kh + 30}', CC, 1.4, op=.7)
    s += T(180, y0 + kh + 54, 'octaaf: de tweede C trilt twee keer zo snel', 11, op=.75)
    return s

@fig('m2-3', 360, 184, 'Links de G-sleutel die om de tweede lijn draait (de G), rechts de F-sleutel met twee puntjes rond de vierde lijn (de F)')
def _():
    s = T(180, 18, 'De sleutel zegt welke lijn welke toon is', 13, b=True)
    a = Balk(14, 170, 128, 12)
    s += L(14, a.y(2), 170, a.y(2), OR, 3.5, op=.55, cap='butt') + a.lijnen()
    s += a.gsleutel(40) + a.noot(120, 2, 'hele', OR) + T(146, a.y(2) - 6, 'G', 13, 'start', b=True, col=OR)
    s += T(92, 172, 'G-sleutel: lijn 2 = G', 11)
    b = Balk(194, 346, 128, 12)
    s += L(194, b.y(6), 346, b.y(6), BL, 3.5, op=.55, cap='butt') + b.lijnen()
    s += b.fsleutel(212) + b.noot(300, 6, 'hele', BL) + T(326, b.y(6) - 6, 'F', 13, 'start', b=True, col=BL)
    s += T(270, 172, 'F-sleutel: lijn 4 = F', 11)
    return s

@fig('m2-4', 360, 186, 'Twee notenbalken: op de lijnen E G B D F, in de ruimtes F A C E')
def _():
    s = T(180, 18, 'Lijnen en ruimtes in de G-sleutel', 13, b=True)
    a = Balk(14, 172, 130, 12)
    s += a.lijnen() + a.gsleutel(34)
    for k, (p, n) in enumerate(zip([0, 2, 4, 6, 8], 'EGBDF')):
        x = 70 + k * 22
        s += a.noot(x, p, 'hele', GR) + T(x, 156, n, 13, b=True, col=GR)
    s += T(93, 176, 'Ezels Gaan Bijna Dagelijks Fietsen', 10, op=.85)
    b = Balk(188, 346, 130, 12)
    s += b.lijnen() + b.gsleutel(208)
    for k, (p, n) in enumerate(zip([1, 3, 5, 7], 'FACE')):
        x = 250 + k * 26
        s += b.noot(x, p, 'hele', BL) + T(x, 156, n, 13, b=True, col=BL)
    s += T(267, 176, 'F-A-C-E (gezicht)', 10, op=.85)
    return s

@fig('m2-5', 360, 176, 'C-D-E-F-G op de balk: de middelste C met een hulplijntje, de D eronder hangend')
def _():
    s = T(180, 18, 'De middelste C krijgt een hulplijntje', 13, b=True)
    b = Balk(20, 340, 112, 13)
    s += b.lijnen() + b.gsleutel(46)
    for k, (p, n) in enumerate(zip([-2, -1, 0, 1, 2], ['C', 'D', 'E', 'F', 'G'])):
        x = 110 + k * 50; col = OR if k == 0 else CC
        s += b.noot(x, p, 'hele', col) + T(x, 158, n, 14, b=True, col=col)
    s += T(110, 172, 'hulplijn', 10, op=.8)
    return s

@fig('m2-6', 360, 196, 'Vier notenwaarden: hele noot 4 tellen, halve noot 2, kwartnoot 1, achtste noot een halve tel')
def _():
    s = T(180, 18, 'Hoe langer de noot, hoe kaler hij is', 13, b=True)
    b = Balk(10, 350, 112, 11)
    s += b.lijnen(op=.35)
    data = [('hele', 'hele noot', '4 tellen', BL), ('halve', 'halve noot', '2 tellen', GR), ('kwart', 'kwartnoot', '1 tel', OR), ('achtste', 'achtste', '½ tel', PU)]
    for k, (soort, nm, tl, col) in enumerate(data):
        x = 52 + k * 85
        s += b.noot(x, 2, soort, col, 'up')
        s += T(x + 4, 140, nm, 12, b=True) + T(x + 4, 156, tl, 12, col=col, b=True)
    s += T(180, 184, 'open → met stok → ingekleurd → met vlaggetje', 11, op=.75)
    return s

@fig('m2-7', 360, 172, 'Vier taarten: een hele, in twee halve, in vier kwarten en in acht achtsten')
def _():
    s = T(180, 18, '1 hele = 2 halve = 4 kwarten = 8 achtsten', 13, b=True)
    for k, (n, nm, col) in enumerate([(1, 'hele', BL), (2, 'halve', GR), (4, 'kwarten', OR), (8, 'achtsten', PU)]):
        cx = 52 + k * 85
        s += taart(cx, 82, 32, n, col) + T(cx, 140, f'{n} × {nm}' if n > 1 else '1 hele', 12, b=True)
        if k < 3:
            s += T(cx + 42, 87, '=', 16, b=True, op=.7)
    s += T(180, 162, 'steeds door 2 delen', 11, op=.75)
    return s

@fig('m2-8', 360, 196, 'De eerste twee maten van Vader Jacob in 4/4: vier kwartnoten C D E C, dan E F en een halve G, met de tellen eronder')
def _():
    s = T(180, 18, 'Vader Jacob: elke maat is precies 4 tellen', 13, b=True)
    b = Balk(10, 350, 112, 12)
    s += b.lijnen() + b.gsleutel(30) + b.maatsoort(62, 4, 4)
    xs = [96, 128, 160, 192]
    for x, p in zip(xs, [-2, -1, 0, -2]):
        s += b.noot(x, p, 'kwart', steel='up')
    s += b.streep(214)
    s += b.noot(238, 0, 'kwart', steel='up') + b.noot(270, 1, 'kwart', steel='up') + b.noot(306, 2, 'halve', GR, 'up')
    s += b.streep(346, True)
    for x, t in zip(xs + [238, 270, 306], ['1', '2', '3', '4', '1', '2', '3 - 4']):
        s += T(x, 150, t, 12, b=True, col=OR)
    for x, w in zip(xs + [238, 270, 306], ['Va', 'der', 'Ja', 'cob', 'slaapt', 'gij', 'nog?']):
        s += T(x, 168, w, 11, op=.85)
    s += T(150, 188, '1 + 1 + 1 + 1 = 4', 11, op=.75) + T(280, 188, '1 + 1 + 2 = 4', 11, op=.75)
    return s

# ------------------------------------------------------------------ schrijven
def main():
    OUT.mkdir(exist_ok=True)
    for name, (w, h, label, f) in FIGS.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}" '
               f'font-family="inherit" style="color:inherit">{f()}</svg>')
        (OUT / f'{name}.svg').write_text(svg + '\n')
    print(f'{len(FIGS)} plaatjes geschreven naar {OUT}: {", ".join(FIGS)}')

if __name__ == '__main__':
    main()
