#!/usr/bin/env python3
"""Maakt de schaakbordjes (inline SVG) voor de beginnerscursus Schaken -> cursus-bron/fig/s<h>-<n>.svg
(n = nummer van het kaartje in de bron).  Gebruik:  python3 cursus-bron/bouw/maakfig_schaak.py

Helper:  bord({'e1': 'K', 'e8': 'k', 'd1': 'Q'}, pijlen=[('d1', 'h5')], stippen=['e4'], kruis=['f7'], licht=['e4'])
  - hoofdletter = wit stuk, kleine letter = zwart (K/Q/R/B/N/P = koning, dame, toren, loper, paard, pion)
  - velden in vaste kleuren met een rand (werkt in licht en donker); letters a-h en cijfers 1-8 in currentColor
  - stukken: Unicode-schaakstukken met U+FE0E (zodat iPhone/iPad er geen emoji van maakt). Een wit stuk is het
    dichte teken (♚) in wit met het open teken (♔) er in zwart overheen; een zwart stuk is het dichte teken in zwart.
"""
import math, html, pathlib

OUT = pathlib.Path(__file__).resolve().parents[1] / 'fig'
BL, GR, OR, RD, PU, GO, GY = '#3B82C4', '#2E9E6B', '#E08A1E', '#D9534F', '#8E6BD0', '#C9A227', '#8A8F9C'
CC = 'currentColor'
LICHT, DONKER, RAND = '#F0D9B5', '#B58863', '#6B4A2B'
OPEN = {'K': '♔', 'Q': '♕', 'R': '♖', 'B': '♗', 'N': '♘', 'P': '♙'}
DICHT = {'K': '♚', 'Q': '♛', 'R': '♜', 'B': '♝', 'N': '♞', 'P': '♟'}
FONT = "'DejaVu Sans','Segoe UI Symbol','Noto Sans Symbols 2','Apple Symbols','Arial Unicode MS',serif"
VS = '︎'
FIGS = {}

def fig(name, w, h, label):
    def deco(f):
        FIGS[name] = (w, h, label, f)
        return f
    return deco

def T(x, y, s, size=13, a='middle', b=False, col=CC, op=None):
    at = ' font-weight="700"' if b else ''
    at += f' fill-opacity="{op}"' if op is not None else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" fill="{col}"{at}>{html.escape(s, quote=False)}</text>'

def stuk(x, y, s, sq):
    """Stuk s (zoals 'K' of 'k') met het midden op (x, y)."""
    wit = s.isupper(); k = s.upper(); fs = sq * .82; yb = y + fs * .35
    st = f'font-size="{fs:.1f}" text-anchor="middle" font-family="{FONT}"'
    if wit:
        return (f'<text x="{x}" y="{yb:.1f}" {st} fill="#FFFFFF">{DICHT[k]}{VS}</text>'
                f'<text x="{x}" y="{yb:.1f}" {st} fill="#111111">{OPEN[k]}{VS}</text>')
    return f'<text x="{x}" y="{yb:.1f}" {st} fill="#111111">{DICHT[k]}{VS}</text>'

def bord(stand=None, pijlen=(), stippen=(), kruis=(), licht=(), x0=24, y0=10, sq=28, coord=True, stippel=(), blok=(), trim=0):
    """Tekent een bord linksboven op (x0, y0). pijlen: [(van, naar)] in oranje; stippel: [(van, naar)] gestippeld grijs
    (een zet die net gedaan is); stippen: groene stip = hier mag het stuk heen; kruis: rode ring = hier kan het slaan;
    licht: geel gemarkeerd veld."""
    stand = stand or {}
    def xy(v):
        c, r = 'abcdefgh'.index(v[0]), int(v[1])
        return x0 + c * sq + sq / 2, y0 + (8 - r) * sq + sq / 2
    s = ''
    for r in range(8):
        for c in range(8):
            kl = LICHT if (r + c) % 2 == 0 else DONKER
            s += f'<rect x="{x0 + c * sq}" y="{y0 + r * sq}" width="{sq}" height="{sq}" fill="{kl}"/>'
    for v in licht:
        cx, cy = xy(v)
        w = sq * .12   # ring binnen het veld: de veldkleur blijft zichtbaar
        s += f'<rect x="{cx - sq / 2 + w / 2:.1f}" y="{cy - sq / 2 + w / 2:.1f}" width="{sq - w:.1f}" height="{sq - w:.1f}" fill="none" stroke="#E8B400" stroke-width="{w:.1f}"/>'
    s += f'<rect x="{x0}" y="{y0}" width="{8 * sq}" height="{8 * sq}" fill="none" stroke="{RAND}" stroke-width="2.5"/>'
    if coord:
        for i in range(8):
            fs = 11 if sq >= 24 else 9
            s += T(x0 + i * sq + sq / 2, y0 + 8 * sq + fs + 3, 'abcdefgh'[i], fs, op=.8)
            s += T(x0 - 8, y0 + (7 - i) * sq + sq / 2 + fs * .35, str(i + 1), fs, op=.8)
    for v in kruis:
        cx, cy = xy(v)
        s += f'<circle cx="{cx}" cy="{cy}" r="{sq * .44:.1f}" fill="none" stroke="{RD}" stroke-width="2.6"/>'
    for v, p in stand.items():
        cx, cy = xy(v); s += stuk(cx, cy, p, sq)
    for v in blok:   # blauw vierkantje = hier kan een stuk ertussen
        cx, cy = xy(v); b = sq * .3
        s += f'<rect x="{cx - b / 2:.1f}" y="{cy - b / 2:.1f}" width="{b:.1f}" height="{b:.1f}" fill="{BL}" fill-opacity=".85" transform="rotate(45 {cx:.1f} {cy:.1f})"/>'
    for v in stippen:
        cx, cy = xy(v)
        s += f'<circle cx="{cx}" cy="{cy}" r="{sq * .17:.1f}" fill="{GR}" fill-opacity=".85"/>'
    for pl, col, dash in [(p, OR, None) for p in pijlen] + [(p, '#555555', '4 3') for p in stippel]:
        a, b = pl[0], pl[1]; dy = pl[2] * sq if len(pl) > 2 else 0   # 3e getal = verschuiving (in velden), voor pijlen over elkaar
        dx = pl[3] * sq if len(pl) > 3 else 0                          # 4e getal = verschuiving opzij
        (x1, y1), (x2, y2) = xy(a), xy(b); y1 += dy; y2 += dy; x1 += dx; x2 += dx
        ang = math.atan2(y2 - y1, x2 - x1); hs = sq * .42
        x1 += math.cos(ang) * trim * sq; y1 += math.sin(ang) * trim * sq   # trim: begin buiten het stuk
        ex, ey = x2 - math.cos(ang) * hs * .7, y2 - math.sin(ang) * hs * .7
        d = f' stroke-dasharray="{dash}"' if dash else ''
        s += (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{col}" stroke-width="{sq * .16:.1f}" '
              f'stroke-opacity=".85" stroke-linecap="round"{d}/>')
        a1, a2 = ang + math.radians(150), ang - math.radians(150)
        pts = [(x2, y2), (x2 + hs * math.cos(a1), y2 + hs * math.sin(a1)), (x2 + hs * math.cos(a2), y2 + hs * math.sin(a2))]
        s += f'<polygon points="{" ".join(f"{u:.1f},{w:.1f}" for u, w in pts)}" fill="{col}" fill-opacity=".9"/>'
    return s

BEGIN = {}
for i, k in enumerate('RNBQKBNR'):
    BEGIN['abcdefgh'[i] + '1'] = k; BEGIN['abcdefgh'[i] + '8'] = k.lower()
    BEGIN['abcdefgh'[i] + '2'] = 'P'; BEGIN['abcdefgh'[i] + '7'] = 'p'

def velden(van, richtingen, stand, max_=8):
    """Velden die een stuk vanaf 'van' kan bereiken in de gegeven richtingen (stopt bij een stuk)."""
    c0, r0 = 'abcdefgh'.index(van[0]), int(van[1]); vrij, slaan = [], []
    for dc, dr in richtingen:
        c, r = c0, r0
        for _ in range(max_):
            c += dc; r += dr
            if not (0 <= c < 8 and 1 <= r <= 8):
                break
            v = 'abcdefgh'[c] + str(r)
            if v in stand:
                if stand[v].islower() != stand[van].islower():
                    slaan.append(v)
                break
            vrij.append(v)
    return vrij, slaan

RECHT = [(1, 0), (-1, 0), (0, 1), (0, -1)]
SCHUIN = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
SPRONG = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]

def onder(x, y, s, sub=None):
    return T(x, y, s, 12, b=True) + (T(x, y + 15, sub, 11, op=.75) if sub else '')

# ------------------------------------------------------------------ HOOFDSTUK 1
@fig('s1-1', 300, 286, 'Een leeg schaakbord van 8 bij 8 velden; het veld rechtsonder is licht')
def _():
    s = bord(licht=['h1'], x0=34, y0=26, sq=28)
    s = T(150, 16, '64 velden, wit rechts', 13, b=True) + s
    s += T(250, 280, 'bij wit rechtsonder altijd een licht veld ↑', 11, a='end', op=.8)
    return s

@fig('s1-2', 300, 286, 'Schaakbord met letters a tot h en cijfers 1 tot 8; het veld e4 is gemarkeerd')
def _():
    sq, x0, y0 = 28, 34, 26
    s = T(150, 16, 'Eerst de letter, dan het cijfer', 13, b=True)
    s += bord(licht=['e4', 'a1', 'h8'], x0=x0, y0=y0, sq=sq)
    for v in ('e4', 'a1', 'h8'):
        c, r = 'abcdefgh'.index(v[0]), int(v[1])
        s += f'<text x="{x0 + c * sq + sq / 2}" y="{y0 + (8 - r) * sq + sq / 2 + 4}" font-size="11" text-anchor="middle" fill="#222" font-weight="700">{v}</text>'
    s += T(150, 280, 'kolom e + rij 4 = veld e4', 11, op=.8)
    return s

@fig('s1-3', 300, 286, 'De beginopstelling: wit onderaan, zwart bovenaan, de dames op d1 en d8')
def _():
    s = T(150, 16, 'De beginopstelling', 13, b=True)
    s += bord(BEGIN, licht=['d1', 'd8'], x0=34, y0=26, sq=28)
    s += T(150, 280, 'dame op haar eigen kleur: wit op d1, zwart op d8', 11, op=.8)
    return s

@fig('s1-4', 360, 228, 'Links een toren die recht loopt, rechts een loper die schuin loopt; groene stippen waar ze heen mogen')
def _():
    sq = 19
    st1 = {'c3': 'R', 'c6': 'p', 'f3': 'P'}
    v1, x1 = velden('c3', RECHT, st1)
    st2 = {'e4': 'B', 'b7': 'n'}
    v2, x2 = velden('e4', SCHUIN, st2)
    s = bord(st1, stippen=v1, kruis=x1, x0=20, y0=8, sq=sq) + bord(st2, stippen=v2, kruis=x2, x0=200, y0=8, sq=sq)
    s += onder(96, 200, 'Toren: recht', 'eigen stuk houdt hem tegen') + onder(276, 200, 'Loper: schuin', 'blijft altijd op zijn kleur')
    return s

@fig('s1-5', 360, 228, 'Links een dame die recht en schuin loopt, rechts een koning die één stapje alle kanten op mag')
def _():
    sq = 19
    st1 = {'d4': 'Q'}
    v1, _x = velden('d4', RECHT + SCHUIN, st1)
    st2 = {'e3': 'K'}
    v2, _x = velden('e3', RECHT + SCHUIN, st2, 1)
    s = bord(st1, stippen=v1, x0=20, y0=8, sq=sq) + bord(st2, stippen=v2, x0=200, y0=8, sq=sq)
    s += onder(96, 200, 'Dame: recht én schuin', 'zo ver ze wil') + onder(276, 200, 'Koning: één stapje', 'maar wel alle kanten op')
    return s

@fig('s1-6', 300, 300, 'Een paard op d4 omringd door pionnen; het springt eroverheen naar acht velden in een L-vorm')
def _():
    st = {'d4': 'N', 'c4': 'P', 'e4': 'P', 'd3': 'P', 'd5': 'P', 'c5': 'p', 'e3': 'p'}
    v = [ 'abcdefgh'[3 + dc] + str(4 + dr) for dc, dr in SPRONG]
    s = T(150, 16, 'Het paard springt in een L', 13, b=True)
    s += bord(st, stippen=v, pijlen=[('d4', 'e6')], x0=34, y0=26, sq=28)
    s += T(150, 280, 'twee recht, één opzij; het springt over alles heen', 11, op=.8)
    s += T(150, 295, 'en landt altijd op de andere kleur', 11, op=.8)
    return s

@fig('s1-7', 360, 228, 'Links een pion op e2 die één of twee velden vooruit mag; rechts een pion op d4 die schuin slaat op c5 en e5')
def _():
    sq = 19
    st1 = {'e2': 'P', 'b3': 'P', 'b4': 'p'}
    st2 = {'d4': 'P', 'c5': 'n', 'e5': 'p', 'd5': 'b'}
    s = bord(st1, stippen=['e3', 'e4'], x0=20, y0=8, sq=sq) + bord(st2, kruis=['c5', 'e5'], x0=200, y0=8, sq=sq)
    s += onder(96, 200, 'Lopen: recht vooruit', 'eerste keer mag 2; b3 zit vast') + onder(276, 200, 'Slaan: schuin vooruit', 'recht vooruit (d5) kan niet')
    return s

@fig('s1-8', 360, 150, 'De waarde van de stukken: pion 1, paard 3, loper 3, toren 5, dame 9, koning onbetaalbaar')
def _():
    s = T(180, 18, 'Wat is een stuk waard?', 13, b=True)
    data = [('P', '1', 'pion'), ('N', '3', 'paard'), ('B', '3', 'loper'), ('R', '5', 'toren'), ('Q', '9', 'dame'), ('K', '∞', 'koning')]
    for i, (p, w, nm) in enumerate(data):
        x = 36 + i * 58
        s += f'<rect x="{x - 24}" y="34" width="48" height="48" rx="6" fill="{LICHT if i % 2 == 0 else DONKER}" stroke="{RAND}" stroke-width="1.5"/>'
        s += stuk(x, 58, p, 50)
        s += T(x, 108, w, 20, b=True, col=OR if p != 'K' else GY) + T(x, 126, nm, 11, op=.85)
    s += T(180, 145, 'de koning is onbetaalbaar: zonder koning heb je verloren', 11, op=.75)
    return s

# ------------------------------------------------------------------ HOOFDSTUK 2
@fig('s2-1', 300, 300, 'De witte loper op b5 geeft schaak aan de zwarte koning op e8; zwart kan wegzetten, ertussen zetten of slaan')
def _():
    st = {'b5': 'B', 'e1': 'K', 'e8': 'k', 'c7': 'p', 'b8': 'n', 'd8': 'q', 'a7': 'p'}
    s = T(150, 16, 'Schaak! De koning wordt aangevallen', 13, b=True)
    s += bord(st, pijlen=[('b5', 'e8')], licht=['e8'], stippen=['e7', 'f7', 'f8'], blok=['d7', 'c6'], x0=34, y0=26, sq=28)
    s += T(150, 280, 'groen: koning zet weg · blauw: stuk ertussen', 11, op=.8)
    s += T(150, 295, 'of het aanvallende stuk slaan', 11, op=.8)
    return s

@fig('s2-2', 300, 300, 'Mat op de achterste rij: een witte toren op e8 geeft schaak, de zwarte koning op g8 zit vast achter zijn pionnen')
def _():
    st = {'e8': 'R', 'g8': 'k', 'f7': 'p', 'g7': 'p', 'h7': 'p', 'g1': 'K', 'f2': 'P', 'g2': 'P', 'h2': 'P'}
    s = T(150, 16, 'Mat op de achterste rij', 13, b=True)
    s += bord(st, stippel=[('e1', 'e8')], pijlen=[('e8', 'g8')], licht=['g8'], kruis=['f8', 'h8'], x0=34, y0=26, sq=28)
    s += T(150, 280, 'de toren bestrijkt de hele rij, de eigen pionnen', 11, op=.8)
    s += T(150, 295, 'versperren de weg naar voren: geen uitweg', 11, op=.8)
    return s

@fig('s2-3', 300, 300, 'Het herdersmat: de witte dame slaat op f7, gedekt door de loper op c4')
def _():
    st = dict(BEGIN)
    for v in ('e2', 'f1', 'd1', 'e7', 'b8', 'g8', 'f7'):
        st.pop(v, None)
    st.update({'e4': 'P', 'c4': 'B', 'f7': 'Q', 'e5': 'p', 'c6': 'n', 'f6': 'n'})
    s = T(150, 16, 'Het herdersmat (4 zetten)', 13, b=True)
    s += bord(st, stippel=[('h5', 'f7')], pijlen=[('c4', 'f7')], licht=['e8'], x0=34, y0=26, sq=28)
    s += T(150, 280, 'dame slaat op f7, gedekt door de loper op c4', 11, op=.8)
    s += T(150, 295, 'de koning kan nergens heen: mat', 11, op=.8)
    return s

@fig('s2-4', 300, 300, 'Pat: de zwarte koning op a8 staat niet schaak, maar a7, b7 en b8 worden door de witte dame bestreken')
def _():
    st = {'a8': 'k', 'b6': 'Q', 'c6': 'K'}
    s = T(150, 16, 'Pat: niet schaak, en toch geen zet', 13, b=True)
    s += bord(st, kruis=['a7', 'b7', 'b8'], licht=['a8'], x0=34, y0=26, sq=28)
    s += T(150, 280, 'zwart is aan zet: elke koningszet gaat naar een', 11, op=.8)
    s += T(150, 295, 'aangevallen veld (rood). Uitslag: remise', 11, op=.8)
    return s

@fig('s2-5', 300, 300, 'Rokeren: kort = koning van e1 naar g1 en toren van h1 naar f1; lang = koning naar c1 en toren naar d1')
def _():
    st = {'e1': 'K', 'h1': 'R', 'a1': 'R', 'f2': 'P', 'g2': 'P', 'h2': 'P', 'a2': 'P', 'b2': 'P', 'c2': 'P', 'e8': 'k'}
    s = T(150, 16, 'Rokeren: kort en lang', 13, b=True)
    s += bord(st, pijlen=[('e1', 'g1', -.3), ('e1', 'c1', -.3)], stippel=[('h1', 'f1', .3), ('a1', 'd1', .3)], x0=34, y0=26, sq=28, trim=.3)
    s += T(150, 280, 'oranje: koning 2 opzij · grijs: toren eroverheen', 11, op=.8)
    s += T(150, 295, 'kort (O-O) naar rechts, lang (O-O-O) naar links', 11, op=.8)
    return s

@fig('s2-6', 300, 300, 'Promotie: een witte pion gaat van e7 naar e8 en wordt een dame')
def _():
    st = {'e7': 'P', 'e1': 'K', 'a8': 'k'}
    x0, y0, sq = 34, 26, 28
    s = T(150, 16, 'Promotie: de pion wordt een dame', 13, b=True)
    s += bord(st, pijlen=[('e7', 'e8')], licht=['e8'], x0=x0, y0=y0, sq=sq)
    s += T(150, 280, 'op de laatste rij kies je: dame, toren, loper of paard', 11, op=.8)
    s += T(150, 295, 'bijna altijd een dame (♛); nooit een koning', 11, op=.8)
    return s

@fig('s2-7', 300, 300, 'En passant: de zwarte pion zet van d7 naar d5, naast de witte pion op e5; wit slaat schuin naar d6 en haalt de pion op d5 weg')
def _():
    st = {'e5': 'P', 'd5': 'p', 'e1': 'K', 'e8': 'k'}
    s = T(150, 16, 'En passant: slaan in het voorbijgaan', 13, b=True)
    s += bord(st, stippel=[('d7', 'd5', 0, -.3)], pijlen=[('e5', 'd6')], kruis=['d5'], x0=34, y0=26, sq=28, trim=.35)
    s += T(150, 280, 'zwart zet net d7-d5 (grijs). Wit slaat meteen naar d6,', 11, op=.8)
    s += T(150, 295, 'en de pion op d5 gaat van het bord (rood)', 11, op=.8)
    return s

def main():
    OUT.mkdir(exist_ok=True)
    for name, (w, h, label, f) in FIGS.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}" '
               f'font-family="inherit" style="color:inherit">{f()}</svg>')
        (OUT / f'{name}.svg').write_text(svg + '\n')
    print(f'{len(FIGS)} bordjes geschreven naar {OUT}: {", ".join(FIGS)}')

if __name__ == '__main__':
    main()
