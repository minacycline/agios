# Option A, Coptic round: Coptic crosses (three points on every arm), a haikal with inlaid stars,
# icon frames (empty, no figures), egg lamps, an embroidered curtain, and a Coptic-art face for Abouna.
import math, gen2
from gen2 import C, SPL, keys, sleeve
C = dict(C); C.update(ink='#4A2A16', wood='#6B3E22', wood2='#4E2B15', inlay='#F1E2BE', gold='#D9A63A', red='#9E1F2A', red2='#741520', cream='#F7EEDB', ochre='#E9D3A3')

def ccross(cx, cy, s, fill, sw=0, stroke='none'):
    """A Coptic cross: four equal arms, each ending in three round points."""
    w = s * .32; g = f'<g transform="translate({cx} {cy})" fill="{fill}" stroke="{stroke}" stroke-width="{sw}">'
    g += f'<rect x="{-w/2:.1f}" y="{-s*.78:.1f}" width="{w:.1f}" height="{s*1.56:.1f}" rx="{w*.3:.1f}"/><rect x="{-s*.78:.1f}" y="{-w/2:.1f}" width="{s*1.56:.1f}" height="{w:.1f}" rx="{w*.3:.1f}"/>'
    r = s * .17
    for a in range(4):
        t = a * math.pi / 2; ux, uy = math.cos(t), math.sin(t); px, py = -uy, ux
        e = s * .86
        for dx, dy in ((0, 0), (1, 0), (-1, 0)):
            x = ux * (e + (0 if dx == 0 else -r * .35)) + px * dx * r * 1.25; y = uy * (e + (0 if dx == 0 else -r * .35)) + py * dx * r * 1.25
            g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>'
    return g + '</g>'

def qorban(cx, cy, r):
    """The Qorban as in Mina's photo: rounded golden loaf, darker rim, a stamped ring and a square grid stamp in the middle."""
    g = f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="#D99A4E" stroke="#A9692A" stroke-width="1.4"/>'
    g += f'<circle r="{r*.82:.1f}" fill="#E7B472"/><ellipse cx="{-r*.2:.1f}" cy="{-r*.3:.1f}" rx="{r*.45:.1f}" ry="{r*.25:.1f}" fill="#F2CB8E" opacity=".6"/>'
    g += f'<circle r="{r*.5:.1f}" fill="none" stroke="#B9783A" stroke-width="1.1"/>'
    q = r * .28
    g += f'<rect x="{-q:.1f}" y="{-q:.1f}" width="{2*q:.1f}" height="{2*q:.1f}" fill="#C98845" stroke="#A9692A" stroke-width=".9" transform="rotate(45)"/>'
    for i in (-1, 0, 1):
        g += f'<path d="M{-q:.1f} {i*q*.55:.1f}H{q:.1f}M{i*q*.55:.1f} {-q:.1f}V{q:.1f}" stroke="#A9692A" stroke-width=".7" transform="rotate(45)"/>'
    return g + '</g>'

def stars(x, y, w, h):
    """Inlaid ivory eight-point stars, the pattern carved into Coptic haikal screens."""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{C["wood2"]}"/>'
    n = max(1, int(w // 22)); m = max(1, int(h // 22)); dx = w / n; dy = h / m
    for i in range(n):
        for j in range(m):
            cx = x + dx * (i + .5); cy = y + dy * (j + .5); r = min(dx, dy) * .34
            pts = ' '.join(f'{cx + (r if k % 2 == 0 else r*.45) * math.cos(k*math.pi/8):.1f},{cy + (r if k % 2 == 0 else r*.45) * math.sin(k*math.pi/8):.1f}' for k in range(16))
            g += f'<polygon points="{pts}" fill="{C["inlay"]}" opacity=".85"/>'
    return g

def head():
    """Coptic-art face: warm outline, large almond eyes, arched brows, long straight nose, full beard, black cap."""
    o = C['ink']; g = ''
    g += f'<path d="M150 44C128 44 120 62 121 82C122 100 130 118 150 124C170 118 178 100 179 82C180 62 172 44 150 44Z" fill="{C["skin"]}" stroke="{o}" stroke-width="2"/>'
    for x, s in ((119, 1), (181, -1)):
        g += f'<path d="M{x} 78q{-7*s} 2 {-5*s} 14q{1*s} 6 {6*s} 4z" fill="{C["skin"]}" stroke="{o}" stroke-width="1.6"/>'
    for x in (138, 162):
        g += (f'<g><path d="M{x-11} 80Q{x} 70 {x+11} 80Q{x} 86 {x-11} 80Z" fill="#FBF7F0" stroke="{o}" stroke-width="1.8"/>'
              f'<circle cx="{x}" cy="79" r="4.6" fill="#3A2416"/><circle cx="{x}" cy="79" r="2" fill="#120B07"/><circle cx="{x+1.6}" cy="77.6" r="1" fill="#fff"/>'
              f'<path d="M{x-12} 80Q{x} 69 {x+12} 80Q{x} 70 {x-12} 80Z" fill="{C["skin"]}"><animate attributeName="d" values="M{x-12} 80Q{x} 69 {x+12} 80Q{x} 70 {x-12} 80Z;M{x-12} 80Q{x} 69 {x+12} 80Q{x} 70 {x-12} 80Z;M{x-12} 80Q{x} 69 {x+12} 80Q{x} 88 {x-12} 80Z;M{x-12} 80Q{x} 69 {x+12} 80Q{x} 70 {x-12} 80Z;M{x-12} 80Q{x} 69 {x+12} 80Q{x} 70 {x-12} 80Z" keyTimes="0;.9;.94;.98;1" dur="5.5s" repeatCount="indefinite"/></path></g>')
        g += f'<path d="M{x-12} 70Q{x} 62 {x+12} 69" fill="none" stroke="{C["beard"]}" stroke-width="3" stroke-linecap="round"/>'
    g += f'<path d="M150 68L147 96Q150 99 154 97" fill="none" stroke="{o}" stroke-width="1.8" stroke-linecap="round"/>'
    g += f'<path d="M123 86C123 112 132 142 150 152C168 142 177 112 177 86C172 100 166 106 158 106L150 104L142 106C134 106 128 100 123 86Z" fill="{C["beard"]}" stroke="{o}" stroke-width="1.6"/>'
    for d in ('M134 112q4 14 10 28', 'M150 112v34', 'M166 112q-4 14 -10 28', 'M128 98q2 12 8 22', 'M172 98q-2 12 -8 22'):
        g += f'<path d="{d}" fill="none" stroke="{C["beardL"]}" stroke-width="1.4" stroke-linecap="round"/>'
    g += f'<path d="M136 103Q143 98 150 101Q157 98 164 103Q158 108 150 106Q142 108 136 103Z" fill="{C["beard"]}"/><path d="M144 108Q150 112 156 108Q150 110 144 108Z" fill="{C["lip"]}"/>'
    g += f'<path d="M121 66Q121 38 150 36Q179 38 179 66Q150 57 121 66Z" fill="{C["cap"]}" stroke="{o}" stroke-width="1.6"/>'
    return g

def robe():
    o = C['ink']
    g = f'<path d="M104 160Q110 140 150 136Q190 140 196 160L222 402H78Z" fill="{C["robe"]}" stroke="{o}" stroke-width="2"/>'
    for d in ('M112 200L100 400H118Z', 'M188 200L200 400H182Z', 'M130 240L124 400H134Z', 'M170 240L176 400H166Z'):
        g += f'<path d="{d}" fill="{C["fold"]}"/>'
    for (x, y) in [(112,250),(188,250),(104,320),(196,320),(120,370),(180,370)]:
        g += ccross(x, y, 6, C['red'])
    g += f'<path d="M139 140L161 140L167 402H133Z" fill="{C["gold"]}" stroke="{o}" stroke-width="1.6"/>'
    for y in (180, 240, 300, 360):
        g += ccross(150, y, 7, C['red'])
    return g

def hand(hx, hy, side):
    return (f'<g transform="translate({hx} {hy})"><path d="M-8 -4Q-9 6 -2 9Q6 10 9 3Q10 -4 4 -7Q-4 -8 -8 -4Z" fill="{C["skin"]}" stroke="{C["ink"]}" stroke-width="1.4"/></g>')

def border(w, h):
    """A thin Coptic band of small crosses along the top, as on church walls and book covers."""
    g = f'<rect width="{w}" height="14" fill="{C["red"]}"/>'
    for i in range(int(w // 26)):
        g += ccross(13 + i * 26, 7, 4, C['gold'])
    return g

def portrait():
    g = f'<rect width="300" height="420" fill="{C["ochre"]}"/><path d="M60 420V150a90 90 0 0 1 180 0v270" fill="{C["cream"]}"/>' + border(300, 420)
    g += f'<ellipse cx="150" cy="408" rx="84" ry="8" fill="#000" opacity=".12"/>'
    p = robe()
    p += f'<path d="{sleeve(104, 150, 128, 236, -1)}" fill="{C["robe"]}" stroke="{C["ink"]}" stroke-width="1.6"/>' + hand(128, 236, -1)
    T = 'dur="6s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(4) + '" keyTimes="0;.25;.5;.75;1"'
    seq = [(196, 176), (196, 160), (196, 192), (184, 176), (208, 176)]
    sv = [sleeve(196, 150, x, y, 1) for x, y in seq]
    p += f'<path d="{sv[0]}" fill="{C["robe"]}" stroke="{C["ink"]}" stroke-width="1.6"><animate attributeName="d" values="{keys(sv)}" {T}/></path>'
    p += (f'<g>{hand(0, 0, 1)}{ccross(0, -26, 10, C["gold"], 1.2, C["ink"])}<path d="M-2 -14h4v14h-4z" fill="{C["gold"]}" stroke="{C["ink"]}" stroke-width="1"/>'
          f'<animateTransform attributeName="transform" type="translate" values="{keys([f"{x} {y}" for x, y in seq])}" {T}/></g>')
    p += f'<g>{head()}<animateTransform attributeName="transform" type="rotate" values="0 150 120;1.5 150 120;0 150 120;-1.5 150 120;0 150 120" dur="9s" repeatCount="indefinite"/></g>'
    g += f'<g transform="translate(0 4)">{p}<animateTransform attributeName="transform" type="translate" values="0 4;0 2;0 4" dur="4.5s" repeatCount="indefinite"/></g>'
    return f'<svg viewBox="0 0 300 420" width="100%" height="100%" role="img" aria-label="Abouna blessing with his Coptic hand cross">{g}</svg>'

def offering():
    T = 'keyTimes="0;.15;.32;.5;.72;.88;1" dur="8s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(6) + '"'
    hp = lambda k, s: {0: (150 + 44*s, 214), 1: (150 + 16*s, 230), 2: (150 + 18*s, 168)}[k]
    seq = [0, 1, 1, 2, 2, 1, 0]
    g = f'<rect width="400" height="300" fill="{C["ochre"]}"/><path d="M110 300V118a90 90 0 0 1 180 0v182" fill="{C["cream"]}"/>' + border(400, 300)
    for x in (60, 340):   # hanging egg lamps
        g += f'<path d="M{x} 14v40" stroke="{C["ink"]}" stroke-width="1.2"/><ellipse cx="{x}" cy="64" rx="9" ry="12" fill="#FBF6EA" stroke="{C["ink"]}" stroke-width="1.4"/><circle cx="{x}" cy="80" r="3" fill="{C["gold"]}"/>'
    g += f'<circle cx="200" cy="168" r="66" fill="#FFE7A3" opacity="0"><animate attributeName="opacity" values="0;0;0;.6;.6;0;0" {T}/></circle>'
    pr = robe()
    for s in (-1, 1):
        vals = [sleeve(150 + 46*s, 150, *hp(k, s), s) for k in seq]
        pr += f'<path d="{vals[0]}" fill="{C["robe"]}" stroke="{C["ink"]}" stroke-width="1.6"><animate attributeName="d" values="{keys(vals)}" {T}/></path>'
    pr += f'<g>{head()}<animateTransform attributeName="transform" type="rotate" values="0 150 120;0 150 120;4 150 120;-2 150 120;-2 150 120;4 150 120;0 150 120" {T}/></g>'
    g += f'<g transform="translate(50 6)">{pr}'
    for s in (-1, 1):
        g += f'<g>{hand(0, 0, s)}<animateTransform attributeName="transform" type="translate" values="{keys([" ".join(map(str, hp(k, s))) for k in seq])}" {T}/></g>'
    g += '</g>'
    g += f'<rect x="70" y="236" width="260" height="64" fill="{C["red"]}" stroke="{C["ink"]}" stroke-width="1.6"/><path d="M70 240h260M70 292h260" stroke="{C["gold"]}" stroke-width="3"/>' + ccross(200, 266, 12, C['gold'])
    g += f'<ellipse cx="200" cy="236" rx="84" ry="12" fill="{C["silver"]}" stroke="{C["ink"]}" stroke-width="1.4"/>'
    g += ''.join(qorban(x, 228, 14) for x in (144, 172, 228, 256))
    by = [228, 228, 228, 168, 168, 228, 228]
    g += f'<g>{qorban(200, 0, 16)}<animateTransform attributeName="transform" type="translate" values="{keys([f"0 {y+6}" for y in by])}" {T}/></g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="Abouna lifts the chosen Qorban with both hands">{g}</svg>'

def curtain():
    T = 'keyTimes="0;.18;.42;.75;.95;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(5) + '"'
    g = f'<rect width="400" height="300" fill="{C["ochre"]}"/>' + border(400, 300)
    g += f'<rect x="142" y="100" width="116" height="200" fill="#F9EDC9"/><g opacity="0"><path d="M200 120L124 300H276Z" fill="#FFE7A3" opacity=".6"/><animate attributeName="opacity" values="0;0;1;1;0;0" {T}/></g>'
    g += f'<rect x="162" y="214" width="76" height="56" fill="{C["red"]}" stroke="{C["ink"]}" stroke-width="1.4"/>' + ccross(200, 240, 10, C['gold'])
    g += ccross(200, 160, 16, C['gold'], 1.4, C['ink'])
    for x in (176, 224):
        g += (f'<rect x="{x-3}" y="186" width="6" height="28" fill="#EFE6D0" stroke="{C["ink"]}" stroke-width="1"/><circle cx="{x}" cy="176" r="9" fill="#FFE7A3" opacity=".5"><animate attributeName="r" values="8;10;8" dur="1.6s" repeatCount="indefinite"/></circle>'
              f'<path d="M{x} 170c-5 6-4 11 0 12 4-1 5-6 0-12z" fill="#FFC94A"><animate attributeName="d" values="M{x} 170c-5 6-4 11 0 12 4-1 5-6 0-12z;M{x} 168c-6 7-4 13 0 14 4-1 6-7 0-14z;M{x} 170c-5 6-4 11 0 12 4-1 5-6 0-12z" dur="1.3s" repeatCount="indefinite"/></path>')
    # the haikal: carved wood with inlaid stars, a row of icon frames along the top, a Coptic cross on top
    g += f'<path d="M30 300V70h340v230H260V150a60 60 0 0 0-120 0v150Z" fill="{C["wood"]}" stroke="{C["ink"]}" stroke-width="2"/>'
    for i in range(7):
        x = 44 + i * 46
        g += f'<path d="M{x} 104V86a16 16 0 0 1 32 0v18Z" fill="{C["gold"]}" opacity=".85" stroke="{C["ink"]}" stroke-width="1.2"/>'
    g += ccross(200, 52, 14, C['gold'], 1.4, C['ink'])
    for x in (46, 270):
        g += stars(x, 116, 84, 84) + stars(x, 210, 84, 80)
    for x in (100, 300):
        g += f'<path d="M{x} 70v18" stroke="{C["ink"]}" stroke-width="1"/><ellipse cx="{x}" cy="96" rx="6" ry="8" fill="#FBF6EA" stroke="{C["ink"]}" stroke-width="1.2"/>'
    def fabric(x0, w, gather):
        n = 6; pts = [(x0 + w * i / n * gather, 6 * (i % 2)) for i in range(n + 1)]
        top = ' '.join(f'L{x:.1f} 92' for x, _ in pts); bot = ' '.join(f'Q{x - 4:.1f} {300 + d} {x:.1f} 300' for x, d in reversed(pts))
        return f'M{pts[0][0]:.1f} 92{top}L{pts[-1][0]:.1f} 300{bot}Z'
    g += '<clipPath id="a3door"><path d="M140 300V150a60 60 0 0 1 120 0v150Z"/></clipPath><g clip-path="url(#a3door)">'
    for s in (-1, 1):
        x0, w = (140, 60) if s < 0 else (260, -60)
        cl, op = fabric(x0, w, 1), fabric(x0, w, .22)
        emb = ccross(x0 + w * .55, 200, 14, C['gold'])   # each half carries half of the big embroidered cross
        g += (f'<g><path d="{cl}" fill="{C["red"]}" stroke="{C["red2"]}" stroke-width="2"><animate attributeName="d" values="{keys([cl, cl, op, op, cl, cl])}" {T}/></path>'
              f'<g>{ccross(200, 205, 26, C["gold"])}<animate attributeName="opacity" values="1;1;0;0;1;1" {T}/></g></g>')
    g += '</g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="The haikal curtain with a Coptic cross opens to show the altar">{g}</svg>'
