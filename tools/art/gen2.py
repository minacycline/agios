# Option A, round 2: a more human Abouna and smoother motion. Storybook colors, real proportions.
import math
C = dict(bg='#FFF6E8', wall='#F3E3C7', wall2='#EAD3AE', skin='#C98E62', skinS='#AE7550', skinL='#DDA57A', lip='#9C5A45', beard='#3B302B', beardL='#5B4D45', grey='#8C847E',
         robe='#FFFDF8', fold='#ECE5D8', fold2='#DDD4C4', stole='#D9A441', stoleS='#B98625', cross='#B3262E', cap='#1D1B22', wood='#7A4B2A', wood2='#5E3920', cur='#A3242C', cur2='#7E1A21',
         gold='#E2B13C', cloth='#FFFFFF', bread='#D9A15F', bread2='#B5793A', silver='#C9CDD6', silver2='#9AA0AD')
SPL = lambda n: ';'.join(['.45 0 .25 1'] * n)

def qorban(cx, cy, r):
    g = f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="{C["bread"]}" stroke="{C["bread2"]}" stroke-width="1.4"/>'
    g += f'<ellipse cx="{-r*.25:.1f}" cy="{-r*.3:.1f}" rx="{r*.55:.1f}" ry="{r*.35:.1f}" fill="#E8B977" opacity=".6"/>'
    g += f'<circle r="{r*.72:.1f}" fill="none" stroke="{C["bread2"]}" stroke-width="1.1"/>'
    a = r * .28; b = a * .42
    g += f'<path d="M{-b} {-a}h{2*b}v{a-b}h{a-b}v{2*b}h{-(a-b)}v{a-b}h{-2*b}v{-(a-b)}h{-(a-b)}v{-2*b}h{a-b}z" fill="{C["bread2"]}"/>'
    for k in range(12):
        t = k * math.pi / 6; x = r * .86 * math.cos(t); y = r * .86 * math.sin(t); c = r * .075
        g += f'<path d="M{x-c:.1f} {y:.1f}h{2*c:.1f}M{x:.1f} {y-c:.1f}v{2*c:.1f}" stroke="{C["bread2"]}" stroke-width="1.1"/>'
    return g + '</g>'

def head(blinkdur='5.5s'):
    """A real face: head shape, shaded cheeks, eyes with whites and irises, nose, lips, layered beard, cap, grey temples."""
    g = f'<path d="M150 44C128 44 120 62 121 82C122 100 130 118 150 124C170 118 178 100 179 82C180 62 172 44 150 44Z" fill="{C["skin"]}"/>'
    g += f'<path d="M121 82C122 100 130 118 150 124C138 116 131 102 129 84Z" fill="{C["skinS"]}" opacity=".55"/>'
    g += f'<path d="M136 62C144 58 158 58 166 63C158 60 144 60 136 66Z" fill="{C["skinL"]}" opacity=".6"/>'
    for x, s in ((119, 1), (181, -1)):
        g += f'<path d="M{x} 78q{-7*s} 2 {-5*s} 14q{1*s} 6 {6*s} 4z" fill="{C["skin"]}"/><path d="M{x-1*s} 82q{-3*s} 3 {-2*s} 8" fill="none" stroke="{C["skinS"]}" stroke-width="1.4"/>'
    g += f'<path d="M122 70Q121 60 128 54L126 74Z" fill="{C["grey"]}"/><path d="M178 70Q179 60 172 54L174 74Z" fill="{C["grey"]}"/>'
    # eyes
    for x in (139, 161):
        g += f'<g><path d="M{x-8} 80Q{x} 73 {x+8} 80Q{x} 84 {x-8} 80Z" fill="#FBF7F0"/><circle cx="{x}" cy="79.5" r="3.4" fill="#4A3426"/><circle cx="{x}" cy="79.5" r="1.6" fill="#1A120D"/><circle cx="{x+1.2}" cy="78.4" r=".8" fill="#fff"/>'
        g += f'<path d="M{x-8.5} 80Q{x} 72.5 {x+8.5} 80" fill="none" stroke="#2A1E18" stroke-width="1.8" stroke-linecap="round"/>'
        g += (f'<path d="M{x-9} 80Q{x} 72 {x+9} 80Q{x} 73 {x-9} 80Z" fill="{C["skin"]}"><animate attributeName="d" '
              f'values="M{x-9} 80Q{x} 72 {x+9} 80Q{x} 73 {x-9} 80Z;M{x-9} 80Q{x} 72 {x+9} 80Q{x} 73 {x-9} 80Z;M{x-9} 80Q{x} 72 {x+9} 80Q{x} 85 {x-9} 80Z;M{x-9} 80Q{x} 72 {x+9} 80Q{x} 73 {x-9} 80Z;M{x-9} 80Q{x} 72 {x+9} 80Q{x} 73 {x-9} 80Z" '
              f'keyTimes="0;.9;.94;.98;1" dur="{blinkdur}" repeatCount="indefinite"/></path></g>')
        g += f'<path d="M{x-10} 71Q{x} 65 {x+10} 70" fill="none" stroke="{C["beard"]}" stroke-width="3.2" stroke-linecap="round"/>'
    # nose
    g += f'<path d="M150 80Q148 92 145 97Q150 101 155 97" fill="none" stroke="{C["skinS"]}" stroke-width="1.8" stroke-linecap="round"/><path d="M146 96Q150 99 154 96" fill="{C["skinS"]}" opacity=".5"/>'
    # beard, moustache, lower lip
    g += f'<path d="M123 86C123 112 132 140 150 150C168 140 177 112 177 86C172 100 166 106 158 106L150 104L142 106C134 106 128 100 123 86Z" fill="{C["beard"]}"/>'
    for d in ('M134 112q4 14 10 26', 'M150 112v32', 'M166 112q-4 14 -10 26', 'M128 98q2 12 8 22', 'M172 98q-2 12 -8 22'):
        g += f'<path d="{d}" fill="none" stroke="{C["beardL"]}" stroke-width="1.4" stroke-linecap="round" opacity=".8"/>'
    g += f'<path d="M136 103Q143 98 150 101Q157 98 164 103Q158 108 150 106Q142 108 136 103Z" fill="{C["beard"]}"/>'
    g += f'<path d="M144 108Q150 112 156 108Q150 110 144 108Z" fill="{C["lip"]}"/>'
    # cap
    g += f'<path d="M122 66Q122 40 150 38Q178 40 178 66Q150 58 122 66Z" fill="{C["cap"]}"/><path d="M128 52Q150 46 172 52" fill="none" stroke="#33313A" stroke-width="1.4"/>'
    return g

def robe():
    g = f'<path d="M104 160Q110 140 150 136Q190 140 196 160L222 402H78Z" fill="{C["robe"]}"/>'
    for d in ('M112 200L100 400H118Z', 'M188 200L200 400H182Z', 'M130 240L124 400H134Z', 'M170 240L176 400H166Z'):
        g += f'<path d="{d}" fill="{C["fold"]}"/>'
    for (x, y) in [(112,250),(188,250),(104,320),(196,320),(120,370),(180,370)]:
        g += f'<path d="M{x-4} {y}h8M{x} {y-4}v8" stroke="{C["cross"]}" stroke-width="2"/>'
    g += f'<path d="M139 140L161 140L167 402H133Z" fill="{C["stole"]}"/><path d="M161 140L167 402H162L157 142Z" fill="{C["stoleS"]}"/>'
    for y in (180, 240, 300, 360):
        g += f'<path d="M145 {y}h10M150 {y-5}v10" stroke="{C["cross"]}" stroke-width="2.6"/>'
    g += f'<path d="M136 138Q150 150 164 138" fill="none" stroke="{C["fold2"]}" stroke-width="2"/>'
    return g

def sleeve(sx, sy, hx, hy, side):
    """A wide liturgical sleeve from the shoulder to the wrist, the same commands every time so it can be animated."""
    o = 14 * side
    return (f'M{sx} {sy}C{sx-12*side} {sy+34} {hx-o-10*side} {hy-20} {hx-o} {hy+6}Q{hx-o*.2:.1f} {hy+16} {hx+o*.5:.1f} {hy+8}'
            f'C{hx+o*.6:.1f} {hy-14} {sx+12*side} {sy+26} {sx+20*side} {sy+6}Z')

def hand(hx, hy, side):
    return (f'<g transform="translate({hx} {hy})"><path d="M-8 -4Q-9 6 -2 9Q6 10 9 3Q10 -4 4 -7Q-4 -8 -8 -4Z" fill="{C["skin"]}"/>'
            f'<path d="M{-7*side} -2q{-4*side} -5 {-1*side} -8" fill="none" stroke="{C["skinS"]}" stroke-width="2" stroke-linecap="round"/></g>')

def keys(vals):
    return ';'.join(vals)

def offering():
    """Abouna looks down at the tray, picks the best bread with both hands, lifts it, holds it up, sets it down. 8 seconds, loops."""
    T = 'keyTimes="0;.15;.32;.5;.72;.88;1" dur="8s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(6) + '"'
    low, high = (232, 230), (200, 168)    # hand x-offset from center, y
    def hpos(k, side):  # k: 0 resting, 1 at tray, 2 lifted
        return {0: (150 + 44*side, 214), 1: (150 + 16*side, 230), 2: (150 + 18*side, 168)}[k]
    seq = [0, 1, 1, 2, 2, 1, 0]
    g = f'<rect width="400" height="300" fill="{C["wall"]}"/><path d="M110 300V118a90 90 0 0 1 180 0v182" fill="{C["wall2"]}"/>'
    g += f'<circle cx="200" cy="168" r="66" fill="#FFE7A3" opacity="0"><animate attributeName="opacity" values="0;0;0;.55;.55;0;0" {T}/></circle>'
    pr = robe()
    for side in (-1, 1):
        sx = 150 + 46*side; sy = 150
        vals = [sleeve(sx, sy, *hpos(k, side), side) for k in seq]
        pr += f'<path d="{vals[0]}" fill="{C["robe"]}" stroke="{C["fold2"]}" stroke-width="1.2"><animate attributeName="d" values="{keys(vals)}" {T}/></path>'
    # head looks down at the tray, then up as the bread rises
    pr += f'<g>{head()}<animateTransform attributeName="transform" type="rotate" values="0 150 120;0 150 120;4 150 120;-2 150 120;-2 150 120;4 150 120;0 150 120" {T}/></g>'
    g += f'<g transform="translate(50 6)">{pr}'
    for side in (-1, 1):
        ps = [hpos(k, side) for k in seq]
        g += f'<g>{hand(0, 0, side)}<animateTransform attributeName="transform" type="translate" values="{keys([f"{x} {y}" for x, y in ps])}" {T}/></g>'
    g += '</g>'
    g += f'<rect x="70" y="236" width="260" height="64" fill="{C["cloth"]}"/><path d="M70 236h260" stroke="{C["gold"]}" stroke-width="4"/><path d="M193 266h14M200 259v14" stroke="{C["cross"]}" stroke-width="3"/>'
    g += f'<ellipse cx="200" cy="236" rx="84" ry="12" fill="{C["silver"]}" stroke="{C["silver2"]}" stroke-width="1.4"/>'
    g += ''.join(qorban(x, 228, 14) for x in (144, 172, 228, 256))
    by = [228, 228, 228, 168, 168, 228, 228]
    g += f'<g>{qorban(200, 0, 16)}<animateTransform attributeName="transform" type="translate" values="{keys([f"0 {y+6}" for y in by])}" {T}/></g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="Abouna looks at the breads, lifts the chosen one with both hands, and sets it down">{g}</svg>'

def portrait():
    """Abouna standing, breathing, blinking, blessing slowly with his hand cross."""
    g = f'<rect width="300" height="420" fill="{C["bg"]}"/><ellipse cx="150" cy="408" rx="84" ry="8" fill="#000" opacity=".12"/>'
    p = robe()
    p += f'<path d="{sleeve(104, 150, 128, 236, -1)}" fill="{C["robe"]}" stroke="{C["fold2"]}" stroke-width="1.2"/>' + hand(128, 236, -1)
    T = 'dur="6s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(4) + '" keyTimes="0;.25;.5;.75;1"'
    pts = [(196, 176), (196, 160), (196, 192), (184, 176), (208, 176)]   # up, down, left, right: the sign of the cross
    seq = [pts[0], pts[1], pts[2], pts[3], pts[4]]
    sv = [sleeve(196, 150, x, y, 1) for x, y in seq]
    p += f'<path d="{sv[0]}" fill="{C["robe"]}" stroke="{C["fold2"]}" stroke-width="1.2"><animate attributeName="d" values="{keys(sv)}" {T}/></path>'
    p += (f'<g>{hand(0, 0, 1)}<g transform="translate(-2 -26)"><path d="M-2.5 0h5v26h-5z" fill="{C["gold"]}"/><path d="M-9 6h18v5h-18z" fill="{C["gold"]}"/></g>'
          f'<animateTransform attributeName="transform" type="translate" values="{keys([f"{x} {y}" for x, y in seq])}" {T}/></g>')
    p += f'<g>{head()}<animateTransform attributeName="transform" type="rotate" values="0 150 120;1.5 150 120;0 150 120;-1.5 150 120;0 150 120" dur="9s" repeatCount="indefinite"/></g>'
    g += f'<g transform="translate(0 4)">{p}<animateTransform attributeName="transform" type="translate" values="0 4;0 2;0 4" dur="4.5s" repeatCount="indefinite"/></g>'
    return f'<svg viewBox="0 0 300 420" width="100%" height="100%" role="img" aria-label="Abouna blessing with his hand cross">{g}</svg>'

def curtain():
    """The curtain halves ripple as they slide open, light spills out, then they close."""
    T = 'keyTimes="0;.18;.42;.75;.95;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(5) + '"'
    g = f'<rect width="400" height="300" fill="{C["wall"]}"/><rect x="140" y="80" width="120" height="220" fill="#F7EBCB"/>'
    g += f'<g opacity="0"><path d="M200 100L120 300H280Z" fill="#FFE7A3" opacity=".5"/><animate attributeName="opacity" values="0;0;1;1;0;0" {T}/></g>'
    g += f'<rect x="160" y="206" width="80" height="60" fill="{C["cloth"]}" stroke="#DDD6C8"/><path d="M193 228h14M200 220v16" stroke="{C["cross"]}" stroke-width="3"/>'
    g += f'<path d="M196 152h8v-14h12v-8h-12v-12h-8v12h-12v8h12z" fill="{C["gold"]}"/>'
    for x in (172, 228):
        g += (f'<rect x="{x-3}" y="176" width="6" height="30" fill="#EFE6D0"/><circle cx="{x}" cy="166" r="9" fill="#FFE7A3" opacity=".5"><animate attributeName="r" values="8;10;8" dur="1.6s" repeatCount="indefinite"/></circle>'
              f'<path d="M{x} 160c-5 6-4 11 0 12 4-1 5-6 0-12z" fill="#FFC94A"><animate attributeName="d" values="M{x} 160c-5 6-4 11 0 12 4-1 5-6 0-12z;M{x} 158c-6 7-4 13 0 14 4-1 6-7 0-14z;M{x} 160c-5 6-4 11 0 12 4-1 5-6 0-12z" dur="1.3s" repeatCount="indefinite"/></path>')
    g += f'<path d="M40 300V60h320v240H260V130a60 60 0 0 0-120 0v170Z" fill="{C["wood"]}" stroke="{C["wood2"]}" stroke-width="2"/>'
    for x in (60, 290):
        for y in (90, 170, 230):
            g += f'<rect x="{x}" y="{y}" width="50" height="50" rx="4" fill="{C["wood2"]}"/><path d="M{x+18} {y+25}h14M{x+25} {y+18}v14" stroke="{C["gold"]}" stroke-width="2.4"/>'
    def fabric(x0, w, gather):   # a curtain half with soft folds; "gather" squeezes it toward its side
        n = 6; pts = []
        for i in range(n + 1):
            pts.append((x0 + w * i / n * gather, 6 * (i % 2)))
        top = ' '.join(f'L{x:.1f} {75}' for x, _ in pts)
        bot = ' '.join(f'Q{x - 4:.1f} {300 + d} {x:.1f} 300' for x, d in reversed(pts))
        return f'M{pts[0][0]:.1f} 75{top}L{pts[-1][0]:.1f} 300{bot}Z'
    g += '<clipPath id="a2door"><path d="M140 300V130a60 60 0 0 1 120 0v170Z"/></clipPath><g clip-path="url(#a2door)">'
    for side in (-1, 1):
        if side < 0: closed, opened = fabric(140, 60, 1), fabric(140, 60, .22)
        else:        closed, opened = fabric(260, -60, 1), fabric(260, -60, .22)
        vals = [closed, closed, opened, opened, closed, closed]
        g += f'<path d="{closed}" fill="{C["cur"]}" stroke="{C["cur2"]}" stroke-width="2"><animate attributeName="d" values="{keys(vals)}" {T}/></path>'
    g += '</g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="The altar curtain ripples open, light spills out, and it closes again">{g}</svg>'
