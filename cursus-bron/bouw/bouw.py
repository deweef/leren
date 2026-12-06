#!/usr/bin/env python3
"""Bouwt quantum.html en ai.html (Leerhoek) uit de bronbestanden in cursus-bron/.

Gebruik (vanuit de map leren):  python3 cursus-bron/bouw/bouw.py
De bron (de .md-bestanden en spel.json) is leidend: pas daar de inhoud aan en bouw opnieuw.
Het sjabloon (bouw/sjabloon.html) bevat de engine (afgeleid van maatschappijleer.html).
"""
import json, re, html, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]   # .../leren
BRON = ROOT / 'cursus-bron'
SJAB = (BRON / 'bouw' / 'sjabloon.html').read_text()
_sp = BRON / 'spel.json'
SPEL = json.loads(_sp.read_text()) if _sp.exists() else {'feit': {}, 'begr': {}}

# ---------------------------------------------------------------- inline markdown
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    return t

def blokken(lines):
    """Een rij markdown-regels naar html: alinea's, lijstjes, tabellen, citaten."""
    out, i = [], 0
    lines = [l.rstrip() for l in lines]
    while i < len(lines):
        l = lines[i]
        s = l.strip()
        if not s:
            i += 1; continue
        if s.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                r = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?', c) for c in r if c):
                    rows.append(r)
                i += 1
            h = '<table><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr>'
            h += ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</table>'
            out.append(h); continue
        if re.match(r'^[-*•] ', s):
            items = []
            while i < len(lines) and re.match(r'^\s*[-*•] ', lines[i]):
                items.append(re.sub(r'^\s*[-*•] ', '', lines[i])); i += 1
            out.append('<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ul>'); continue
        if re.match(r'^\d+[.)] ', s):
            items = []
            while i < len(lines) and re.match(r'^\s*\d+[.)] ', lines[i]):
                items.append(re.sub(r'^\s*\d+[.)] ', '', lines[i])); i += 1
            out.append('<ol>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ol>'); continue
        if s.startswith('>'):
            q = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                q.append(re.sub(r'^\s*>\s?', '', lines[i])); i += 1
            out.append('<div class="beeld">' + blokken(q) + '</div>'); continue
        out.append(f'<p>{inline(s)}</p>'); i += 1
    return ''.join(out)

# ---------------------------------------------------------------- kaartjes
LAB = re.compile(r'^\*\*([^*]+?)[.:]?\*\*[.:]?\s*(.*)$')

def snap_delen(t):
    t = t.strip()
    vraag, antw = t, ''
    if '→' in t:
        vraag, antw = [x.strip() for x in t.split('→', 1)]
    else:
        m = re.match(r'^(.*?[?])\s*\((.+)\)\s*$', t)
        if m:
            vraag, antw = m.group(1), m.group(2)
        else:
            m = re.match(r'^(.*?[?])\s+(Antwoord:.*)$', t)
            if m:
                vraag, antw = m.group(1), m.group(2)
    antw = re.sub(r'^(Antwoord|Bijvoorbeeld):\s*', '', antw)
    return vraag, antw

def snap_html(t):
    vraag, antw = snap_delen(t)
    h = f'<div class="snap"><div class="label">🤔 Snap je het zo?</div><p style="margin:4px 0 0">{inline(vraag)}</p>'
    if antw:
        h += f'<details><summary>Bekijk het antwoord</summary><p>{inline(antw)}</p></details>'
    return h + '</div>'

def kaartje(body):
    """body = regels onder een ### Kaartje-kop."""
    html_, buf, dieper, snaps, ruw, kies = [], [], [], [], [], []
    i = 0
    def flush():
        if buf:
            html_.append(blokken(buf)); buf.clear()
    while i < len(body):
        l = body[i]; s = l.strip()
        # Ga dieper als citaatblok:  > **Ga dieper:** ...
        if re.match(r'^>\s*\*\*Ga dieper', s):
            flush()
            q = []
            while i < len(body) and body[i].strip().startswith('>'):
                q.append(re.sub(r'^\s*>\s?', '', body[i])); i += 1
            q[0] = re.sub(r'^\*\*Ga dieper[.:]?\*\*[.:]?\s*', '', q[0])
            dieper.append(blokken(q)); continue
        m = LAB.match(s)
        if m:
            lab, rest = m.group(1).strip(), m.group(2)
            low = lab.lower()
            if low.startswith('snap je het zo'):
                flush()
                extra = [rest]
                i += 1
                while i < len(body) and body[i].strip() and not LAB.match(body[i].strip()) and not body[i].strip().startswith('>'):
                    extra.append(body[i].strip()); i += 1
                ruw.append(' '.join(extra)); snaps.append(snap_html(' '.join(extra))); continue
            if low == 'kies':   # **Kies.** Goed: kort antwoord | Fout: a | b | c  -> klikvraag i.p.v. uitklap-antwoord
                kies.append(rest); i += 1; continue
            if low.startswith('ga dieper'):
                flush()
                q = [rest]; i += 1
                while i < len(body) and not LAB.match(body[i].strip()) and not body[i].strip().startswith('### '):
                    q.append(body[i]); i += 1
                dieper.append(blokken(q)); continue
            if low == 'uitleg':
                buf.append(rest); i += 1; continue
            if low == 'beeld':
                flush(); html_.append(f'<div class="beeld">🖼️ {inline(rest)}</div>'); i += 1; continue
        buf.append(l); i += 1
    flush()
    check = None
    if kies and ruw:
        m = re.match(r'^\s*Goed:\s*(.+?)\s*\|\s*Fout:\s*(.+)$', kies[0])
        assert m, ('Kies-regel klopt niet', kies[0])
        vraag, antw = snap_delen(ruw[0])
        fout = [x.strip() for x in m.group(2).split('|') if x.strip()]
        check = [inline(vraag), m.group(1).strip(), '|'.join(fout), inline(antw)]
        snaps = snaps[1:]
    h = ''.join(html_) + ''.join(snaps)
    if dieper:
        h += '<details class="dieper"><summary>🔍 Ga dieper</summary>' + ''.join(dieper) + '</details>'
    return h, check

# ---------------------------------------------------------------- vragen
def vragen(lines, hid):
    tekst = '\n'.join(lines)
    delen = re.split(r'\n(?=\*\*(?:[MI]\d+|V\d+)\b)', '\n' + tekst)
    out = []
    for d in delen:
        d = d.strip()
        m = re.match(r'^\*\*(([MI])(\d+)|V(\d+))[^*]*\*\*\s*(.*)$', d, re.S)
        if not m:
            continue
        code = m.group(1); rest = m.group(5)
        kop = d.split('\n', 1)[0]
        invul = code.startswith('I') or 'invul' in kop
        L = rest.split('\n')
        q = {'id': f'{hid}-{code}', 'invul': invul}
        # quantum-stijl: V: / A: / Fout: / 💡 / U:
        if re.search(r'(^|\s)V:', rest):
            body = rest
            mV = re.search(r'V:\s*(.*?)(?=\s+A:)', body, re.S)
            mA = re.search(r'\sA:\s*(.*?)(?=\n|$)', body)
            mF = re.search(r'Fout:\s*(.*?)(?=\n|$)', body)
            mH = re.search(r'💡\s*(.*?)(?=\n|$)', body)
            mU = re.search(r'\nU:\s*(.*)$', body, re.S)
            q['v'] = mV.group(1).strip(); q['a'] = mA.group(1).strip()
            q['f'] = [x.strip() for x in mF.group(1).split('|')] if mF else []
            q['h'] = mH.group(1).strip() if mH else ''
            q['u'] = mU.group(1).strip() if mU else ''
        else:
            vr = [L[0]]; opts = []; h = ''; u = ''; ant = ''
            for l in L[1:]:
                s = l.strip()
                mo = re.match(r'^[-*] [A-H][.)]\s*(.*)$', s)
                if mo:
                    opts += [x.strip() for x in re.split(r'\s(?=[B-H][.)]\s)', mo.group(1))]
                    opts = [re.sub(r'^[B-H][.)]\s*', '', x) for x in opts]; continue
                if s.startswith('💡'):
                    h = re.sub(r'^💡\s*(\*Hint:\*|Hint:)?\s*', '', s); continue
                if re.match(r'^\*?Uitleg:?\*?', s):
                    u = re.sub(r'^\*?Uitleg:?\*?:?\s*', '', s); continue
                if re.match(r'^\*?Antwoord:?\*?', s):
                    ant = re.sub(r'^\*?Antwoord:?\*?:?\s*', '', s); continue
                if u:
                    u += ' ' + s
                elif s and not opts:
                    vr.append(s)
            q['v'] = ' '.join(vr).strip(); q['h'] = h; q['u'] = u
            if opts:
                goed = [o for o in opts if '✅' in o]
                if not goed:
                    sys.exit(f'geen ✅ in {q["id"]}')
                q['a'] = goed[0].replace('✅', '').strip()
                q['u'] = letters_weg(q['u'], [o.replace('✅', '').strip() for o in opts])
                q['f'] = [o.strip() for o in opts if '✅' not in o]
            else:
                q['a'] = ant; q['f'] = []
        out.append(q)
    return out

def letters_weg(u, opts):
    """Opties worden gehusseld: 'A', 'B en C:' in de uitleg vervangen door (het begin van) de optie zelf."""
    if any(re.search(r'(?<![\w’-])[A-H](?![\w’-])', o) for o in opts):
        print('  let op, letters als namen, uitleg niet aangepast:', opts[0][:50])
        return u
    def kort(t):
        w = t.split()
        return '‘' + (' '.join(w[:6]) + '…' if len(w) > 7 else t.rstrip('.')) + '’'
    def sub(m):
        i = ord(m.group(1)) - 65
        return kort(opts[i]) if i < len(opts) else m.group(0)
    u = re.sub(r'(?<![\w‘’-])([A-H])(?![\w’-])(?=\s*(?:[:.,]|en\s+[A-H]\b|klopt|kloppen|is\b|zijn\b|maakt\b|gaat\b|zegt\b))', sub, u)
    return re.sub(r'(?<=’ en )([A-H])(?![\w’-])|(?<=’, )([A-H])(?![\w’-])', lambda m: sub(type('M', (), {'group': lambda self, k: m.group(1) or m.group(2)})()), u)

def accepteer(a):
    """Uit een invul-antwoord de geaccepteerde varianten halen."""
    a = a.strip()
    ook = []
    m = re.search(r'\((?:ook (?:goed|geaccepteerd)|of)[:]?\s*([^)]*)\)', a)
    if m:
        ook = [x.strip(' *.') for x in re.split(r',|\bof\b|/', m.group(1)) if x.strip(' *.')]
        a = a[:m.start()]
    a = re.sub(r'\(.*?\)', '', a)
    hoofd = a.strip().strip('*').strip().rstrip('.').strip().strip('*').strip()
    alts = [x.strip(' *') for x in re.split(r'\s+of\s+|/', hoofd) if x.strip(' *')]
    acc = []
    for x in [hoofd] + alts + ook:
        x = x.strip().strip('"“”').strip()
        if x and x not in acc:
            acc.append(x)
    return (alts[0] if alts else hoofd), acc

# Extra goede invul-antwoorden die niet netjes uit de bron te halen zijn (id = hoofdstuk-vraagcode)
EXTRA = {'a3-V7': ('safety, security', ['safety security', 'safety en security', 'safety/security']),
         'a5-V5': ('66', ['65', '66', '65,6', '65,61'])}

# ---------------------------------------------------------------- hoofdstuk lezen
def hoofdstuk(pad, hid, ic):
    L = pad.read_text().split('\n')
    m = re.match(r'# BOUW: paginanaam = (\S+) \| titel = "(.*)"', L[0])
    titel = m.group(2)
    kort = L[1].lstrip('# ').strip()
    secties, cur = {}, None
    for l in L[2:]:
        if l.startswith('## '):
            cur = l[3:].strip(); secties[cur] = []
        elif cur:
            secties[cur].append(l)
        else:
            secties.setdefault('_intro', []).append(l)
    def sec(start):
        for k, v in secties.items():
            if k.lower().startswith(start):
                return v
        return []
    # leerdoelen -> eerste kaartje
    doel = [l for l in sec('leerdoelen') if l.strip()]
    intro = [l for l in secties.get('_intro', []) if l.strip()]
    lp = [['Wat ga je leren?', (blokken(intro) if intro else '') + '<div class="doelen">' + blokken(doel) + '</div>'
           '<p class="sub">Elk kaartje heeft een <b>🤔 Snap je het zo?</b>. Wil je meer weten, klap dan <b>🔍 Ga dieper</b> open. Dat is extra: zonder kun je alles ook.</p>', None]]
    # kaartjes
    lpl = sec('leerpad'); kaart, body = None, []
    def klaar():
        if kaart:
            lp.append([kaart, *kaartje(body)])
    for l in lpl:
        if l.startswith('### '):
            klaar()
            kaart = re.sub(r'^### (Kaartje \d+\s*[—–-]\s*)?', '', l).strip(); body = []
        else:
            body.append(l)
    klaar()
    # vragen
    qs = vragen(sec('oefenvragen'), hid)
    mcq = []
    for q in qs:
        if q['invul']:
            a, acc = accepteer(q['a'])
            if q['id'] in EXTRA:
                a, ex = EXTRA[q['id']]; acc = [a] + [x for x in ex if x != a]
            mcq.append([inline(q['v']), inline(a), '', inline(q['u']), inline(q['h']), acc])
        else:
            if len(q['f']) < 2:
                sys.exit(f'te weinig foute opties in {q["id"]}')
            mcq.append([inline(q['v']), inline(q['a']), '|'.join(inline(x) for x in q['f']), inline(q['u']), inline(q['h'])])
    # bergnaam uit de eindcheck (Naam: "..." of bergnaam: "...")
    berg = ' '.join(sec('eindcheck'))
    mb = re.search(r'(?:[Bb]ergnaam|[Nn]aam)[^"“]*["“]([^"”]+)["”]', berg)
    kamp = mb.group(1) if mb else titel.split(':')[-1].strip()
    # bronnen (en LACUNE-regels) -> voor 'alles nog eens lezen'
    bron = sec('bronnen')
    los = [l for l in L if l.startswith('> LACUNE')]
    if not bron:  # AI-bestanden: *Bronnen / datering ...* staat onder de eindcheck
        bron = [l for l in sec('eindcheck') if 'Bronnen' in l or 'bron' in l.lower()[:20]]
    bron_html = blokken([l for l in bron if not l.startswith('> LACUNE')])
    if los:
        bron_html += ''.join(f'<p class="lacune">{inline(l[2:])}</p>' for l in los)
    # LACUNE-regels uit de leerstof halen (staan al bij de bronnen)
    for c in lp:
        c[1] = re.sub(r'<div class="beeld"><p>LACUNE.*?</div>', '', c[1])
    # plaatjes: cursus-bron/fig/<hid>-<n>.svg komt bovenaan kaartje n (n = nummer van het kaartje in de bron, 1 = eerste na 'Wat ga je leren?')
    for n, c in enumerate(lp[1:], start=1):
        fp = BRON / 'fig' / f'{hid}-{n}.svg'
        if fp.exists():
            c[1] = '<div class="lpfig">' + fp.read_text().strip() + '</div>' + c[1]
    kale = titel.split(':', 1)[-1].strip() if ':' in titel else titel
    kale = kale[0].upper() + kale[1:]
    return {'id': hid, 't': f'{hid[1:]} · {kale}', 'kort': kort, 'ic': ic,
            'lp': lp, 'bron': bron_html}, mcq, kamp

# ---------------------------------------------------------------- pagina's
DELEN = {
    'quantum': dict(
        titel='Quantum & AI · Deel A Quantum', key='quantum-ai-a-v1', map='quantum', pre='q',
        ics=['🧮', '🪙', '🧪', '🏁', '🔓', '🛡️', '⚖️', '🤝'],  # index = nummer van het bestand (0-voorkennis.md = q0)
        sub='Wat is een quantumcomputer, wat kan hij (nog) niet, en wat betekent dat voor versleuteling, crypto en banken? '
            'Voor iedereen zonder voorkennis: gewone taal, en “Ga dieper” als je meer wilt. Geen beleggingsadvies.',
        intro='<b>Deel A: Quantum.</b> Van bits en qubits, via de twee recepten (Shor en Grover) en de race om de eerste bruikbare machine, '
              'naar wat er openligt bij crypto en banken, hoe we ons verdedigen, de morele vragen rond verloren munten en de wisselwerking met AI. '
              'Stand van zaken: begin december 2026.',
        berg='De koude koelkast', bergic='🧊', top='een bruikbare quantumcomputer',
        # gewicht per hoofdstuk [leerpad, oefenronde, kamp, podcast per deel] en eind [feit, blitz, proeftoets]; alles samen 100
        gw={'q0': [4, 4, 2, 0], '*': [4, 3, 2, 1]}, eind=[5, 4, 4],
        extra='<a class="mode" href="film-qubit.html" style="text-decoration:none;color:inherit"><h3>🎬 Filmpje: wat is een qubit?</h3><p>Anderhalve minuut met plaatjes en een voorlezer (proefversie).</p></a>',
        kleur=['#D6EAF8', '#AED6F1', '#85C1E9', '#5DADE2', '#3498DB', '#2E86C1', '#2471A3', '#1B4F72']),
    'ai': dict(
        titel='Quantum & AI · Deel B AI', key='quantum-ai-b-v1', map='ai', pre='a',
        ics=[None, '🧠', '🏟️', '🔐', '🏢', '🤖', '🫧'],
        sub='Hoe werkt een taalmodel, wie zijn de spelers, wat kan er misgaan en hoe laat je AI’s veilig samenwerken? '
            'Plus: is het een bubbel? Voor iedereen zonder voorkennis, met “Ga dieper” als je meer wilt. Geen beleggingsadvies.',
        intro='<b>Deel B: AI.</b> Wat een taalmodel is, de spelers eerlijk vergeleken (deze cursus is met Claude gemaakt: daar staat een eerlijk kaartje over), '
              'veiligheid, jouw eigen werkomgeving en gegevens, meerdere AI’s laten samenwerken en de vraag of het een bubbel is. Stand van zaken: begin december 2026.',
        berg='De servertoren', bergic='🗼', top='de wolk',
        gw={'*': [5, 4, 2, 1]}, eind=[8, 7, 7],
        extra='<a class="mode" href="film-taalmodel.html" style="text-decoration:none;color:inherit"><h3>🎬 Filmpje: hoe werkt een taalmodel?</h3><p>Anderhalve minuut: het volgende woord raden, met kansen (proefversie).</p></a>',
        kleur=[None, '#D2B4DE', '#BB8FCE', '#A569BD', '#8E44AD', '#7D3C98', '#6C3483']),
    'nieuws': dict(
        titel='Nieuws uitgelegd · week 49', key='nieuws-v1', map='nieuws', pre='n',
        ics=[None, '🎁', '🔐'],
        sub='Echte berichten van deze week, uitgelegd in gewone taal: wat gebeurde er, wat staat vast, wat is nog een claim, en wat leer je ervan?',
        intro='<b>Nieuws uitgelegd.</b> Twee berichten uit de eerste week van december 2026: de hack die de cadeaukaarten platlegde, '
              'en de haast met quantumveilige versleuteling (NSA-advies en de verklaring van twee AI-bedrijven). Feiten en claims staan los van elkaar. '
              'Sluit aan op Quantum & AI. Stand: 6 december 2026.',
        berg='De nieuwstoren', bergic='📰', top='de krant van morgen',
        kleur=[None, '#FAD7A0', '#F5B041']),
    'veilig': dict(
        titel='Veilig online', key='veilig-online-v1', map='veilig', pre='v',
        ics=[None, '🕵️', '🔑', '🏦', '📱', '✅', '🏢', '🚨'],
        sub='Hoe denken oplichters, hoe bescherm je je wachtwoorden, je bankrekening en je apparaten, wat doe je op je werk, en wat als het toch misgaat?',
        intro='<b>Veilig online.</b> Zeven hoofdstukken voor thuis en werk: aanvallers begrijpen, sleutels (wachtwoorden, 2FA, passkeys), bankfraude, '
              'apparaten en back-ups, een zelfcheck in blokjes van 10 minuten, veilig werken en een draaiboek voor als het gebeurt. '
              'Sluit aan op AI hoofdstuk 3-5 en Quantum hoofdstuk 4-5. Stand: december 2026.',
        berg='De vesting', bergic='🏰', top='de wachttoren',
        kleur=[None, '#F9E79F', '#F7DC6F', '#F4D03F', '#F1C40F', '#D4AC0D', '#B7950B', '#9A7D0A']),
    'muziek': dict(
        titel='Muziek · Beginnetje', key='muziek-begin-v1', map='muziek', pre='m',
        ics=[None, '🥁', '🎼'],
        sub='Hoog en laag, ritme en maat meetellen, en noten lezen zonder paniek. Geen instrument nodig.',
        intro='<b>Muziek: een beginnetje.</b> Twee hoofdstukken voor wie nooit les had: wat een toon, een tel en een maat zijn, '
              'en hoe je de notenbalk leest. Geluid komt later; de plaatjes laten nu zien wat je zou horen.',
        berg='De toonladder', bergic='🎹', top='het slotakkoord',
        kleur=[None, '#A3E4D7', '#48C9B0']),
    'schaak': dict(
        titel='Schaken · Beginnetje', key='schaak-begin-v1', map='schaak', pre='s',
        ics=[None, '♟️', '👑'],
        sub='Het bord, hoe elk stuk loopt, en wat schaak, mat en pat betekenen. Plus rokeren, promotie en en passant.',
        intro='<b>Schaken: een beginnetje.</b> Twee hoofdstukken: eerst het bord en de stukken, dan de regels om een partij te kunnen spelen en winnen.',
        berg='De toren', bergic='♜', top='schaakmat',
        kleur=[None, '#D5DBDB', '#99A3A4']),
    'italiaans': dict(
        titel='Italiaans · Beginnetje', key='italiaans-begin-v1', map='italiaans', pre='i',
        ics=[None, '👋', '☕'],
        sub='Uitspraak, groeten en jezelf voorstellen, en op het terras bestellen, tellen en afrekenen.',
        intro='<b>Italiaans: een beginnetje.</b> Twee hoofdstukken voor de vakantie: ciao zeggen zonder blunder, en koffie bestellen en betalen op het terras.',
        berg='De Spaanse Trappen', bergic='🏛️', top='de top van de trappen',
        kleur=[None, '#ABEBC6', '#F1948A']),
}

# naast elkaar leren: één volgorde door beide delen, met steeds de link tussen de twee (op beide pagina's hetzelfde)
SAMEN = [
    ['q0', 'Begin hier: bits en kansen. Die heb je bij allebei nodig.'],
    ['a1', 'Een taalmodel kiest het volgende woord met kansen: precies wat je net in de voorkennis zag.'],
    ['q1', 'Van gewone kansen naar pijltjes: hoe een qubit met kansen rekent.'],
    ['a2', 'Wie bouwt AI? Een paar van dezelfde grote bedrijven bouwen ook quantumcomputers.'],
    ['q2', 'Wat kan een quantumcomputer straks wel en niet: de twee recepten.'],
    ['q3', 'Wie ligt voor in de race, en hoe lees je de claims (net als bij AI-ranglijsten)?'],
    ['a3', 'Veiligheid bij AI. Zet het straks naast de quantumdreiging voor versleuteling.'],
    ['q4', 'Wat ligt er open bij crypto en banken als quantum doorbreekt?'],
    ['q5', 'Hoe we ons verdedigen: nieuwe sloten, op tijd beginnen.'],
    ['a4', 'Wat jij zelf regelt: je eigen AI-omgeving en gegevens, net als nieuwe sloten.'],
    ['a5', 'AI’s die samenwerken (agents) en waarom ingelogde accounts gevoelig zijn.'],
    ['q6', 'Geld en moraal: wat doe je met munten waarvan de eigenaar weg is?'],
    ['a6', 'Hype en geld: is AI een bubbel? Hier komt ook quantum weer langs.'],
    ['q7', 'De afsluiter: waar quantum en AI elkaar raken.'],
]

def bouw(naam):
    c = DELEN[naam]
    files = sorted((BRON / c['map']).glob('*.md'), key=lambda p: int(p.name.split('-')[0]))
    H, MCQ, KC, FEIT, BEGR, POD = [], {}, [], {}, [], {}
    _eig = BRON / c['map'] / 'spel.json'   # nieuwe cursussen hebben een eigen spel.json in hun map
    sp = json.loads(_eig.read_text()) if _eig.exists() else SPEL
    for f in files:
        n = int(f.name.split('-')[0])
        hid = f'{c["pre"]}{n}'
        h, mcq, kamp = hoofdstuk(f, hid, c['ics'][n])
        H.append(h); MCQ[hid] = mcq
        KC.append([hid, kamp, c['kleur'][n]])
        FEIT[hid] = sp['feit'].get(hid, [])
        BEGR += [[b[0], b[1], hid] for b in sp['begr'].get(hid, [])]
        pp = BRON / 'podcast' / f'{hid}.json'   # podcast: [{"t": titel, "s": [["E"|"D", tekst], ...], "q": [...]}]
        if pp.exists():
            POD[hid] = json.loads(pp.read_text())
    if 'gw' not in c:   # automatisch: eind [feit 6, blitz 6, proeftoets 8 + rest], per hoofdstuk lp/pr/kamp 2 + podcast 1 per deel
        nh = len(H); per = 80 // nh
        c = dict(c, gw={'*': [0, 0, 2, 0]}, eind=[6, 6, 8 + 80 - per * nh])
        for h in H:
            np_ = len(POD.get(h['id'], [])); r = per - 2 - np_
            c['gw'][h['id']] = [r - r // 2, r // 2, 2, 1 if np_ else 0]
    GW = {h['id']: c['gw'].get(h['id'], c['gw']['*']) for h in H}
    tot = sum(w[0] + w[1] + w[2] + w[3] * len(POD.get(hid, [])) for hid, w in GW.items()) + sum(c['eind'])
    assert tot == 100, (naam, tot)
    T = {}
    for nm, cc in DELEN.items():   # titels van beide delen (voor het samen-plan)
        for f in sorted((BRON / cc['map']).glob('*.md'), key=lambda p: int(p.name.split('-')[0])):
            n = int(f.name.split('-')[0]); t = f.read_text().split('\n')[0]
            t = t.split('titel = "')[1].rstrip('"'); t = t.split(':', 1)[-1].strip()
            T[f'{cc["pre"]}{n}'] = [f'{n} · {t[0].upper() + t[1:]}', cc['ics'][n], nm, cc['key']]
    D = dict(kcamps=KC, intro=c['intro'], gw=GW, eind=c['eind'], naam=naam,
             samen=[[h, w] + T[h] for h, w in SAMEN] if naam in ('quantum', 'ai') else [])
    data = ('const D=' + json.dumps(D, ensure_ascii=False) + ';\n'
            'const H=' + json.dumps(H, ensure_ascii=False) + ';\n'
            'const MCQ=' + json.dumps(MCQ, ensure_ascii=False) + ';\n'
            'const FEIT=' + json.dumps(FEIT, ensure_ascii=False) + ';\n'
            'const BEGR=' + json.dumps(BEGR, ensure_ascii=False) + ';\n'
            'const POD=' + json.dumps(POD, ensure_ascii=False) + ';\n')
    out = SJAB.replace('/*DATA*/', data.replace('</', '<\\/'))
    for k, v in {'TITEL': c['titel'], 'SUB': c['sub'], 'KEY': c['key'], 'BERG': c['berg'], 'BERGIC': c['bergic'],
                 'TOP': c['top'], 'EXTRA': c.get('extra', ''), 'STAND': 'Stand van zaken: begin december 2026. Bij elk hoofdstuk staan de bronnen onder “Alles nog eens lezen”.'}.items():
        out = out.replace('{{' + k + '}}', v)
    assert '{{' not in out
    (ROOT / f'{naam}.html').write_text(out)
    nq = sum(len(v) for v in MCQ.values())
    print(f'{naam}.html: {len(H)} hoofdstukken, {sum(len(h["lp"]) for h in H)} kaartjes, {nq} vragen, gewicht {GW} {c["eind"]}')

if __name__ == '__main__':
    for n in (sys.argv[1:] or DELEN):
        bouw(n)
