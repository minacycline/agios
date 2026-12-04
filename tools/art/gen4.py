# Abouna as a cartoon of real Coptic liturgical vestments (from Mina's reference photo, 2026-12-04):
# domed white-and-gold embroidered crown with a jewelled cross, white cloth at the sides, cream brocade cape,
# deep red front bands with gold vine-and-grape embroidery, gold stole in the middle, big gold quatrefoil crosses
# on the shoulders, hands folded holding a small hand cross. A generic friendly face, not the person in the photo.
import math, gen3
from gen2 import SPL, keys
from gen3 import ccross, qorban, stars, border
C = dict(gen3.C); C.update(cape='#F6EEDC', cape2='#E9DCC0', burg='#7A1424', burg2='#5E0F1B', gold='#D4A23A', gold2='#A97A1E', jewel='#C0213A', ink='#4A2A16',
                       skin='#C98E62', skinS='#AE7550', beard='#2E2622', beardL='#4A3F38', cloth='#FFFFFF')
O = C['ink']

def quatrefoil(cx, cy, s):
    """The big embroidered Coptic cross on the cape: four rounded lobes, gold scrolls, a red jewel."""
    g = f'<g transform="translate({cx} {cy})">'
    for a in range(4):
        g += (f'<g transform="rotate({a*90})"><path d="M0 {-s*.18:.1f}C{-s*.42:.1f} {-s*.35:.1f} {-s*.42:.1f} {-s*.95:.1f} 0 {-s:.1f}C{s*.42:.1f} {-s*.95:.1f} {s*.42:.1f} {-s*.35:.1f} 0 {-s*.18:.1f}Z" '
              f'fill="{C["gold"]}" stroke="{C["gold2"]}" stroke-width="1.2"/><path d="M0 {-s*.3:.1f}C{-s*.2:.1f} {-s*.45:.1f} {-s*.2:.1f} {-s*.75:.1f} 0 {-s*.8:.1f}C{s*.2:.1f} {-s*.75:.1f} {s*.2:.1f} {-s*.45:.1f} 0 {-s*.3:.1f}Z" fill="{C["burg"]}"/></g>')
    g += f'<circle r="{s*.2:.1f}" fill="{C["gold"]}" stroke="{C["gold2"]}"/><circle r="{s*.1:.1f}" fill="{C["jewel"]}"/>'
    return g + '</g>'

def band(x0, x1, y0, y1):
    """A deep red front band with gold vines, grape clusters and small cross medallions."""
    g = f'<path d="M{x0} {y0}L{x1} {y0}L{x1+4} {y1}L{x0-4} {y1}Z" fill="{C["burg"]}" stroke="{C["gold"]}" stroke-width="2.4"/>'
    mx = (x0 + x1) / 2
    y = y0 + 20
    k = 0
    while y < y1 - 14:
        if k % 2 == 0:
            g += f'<circle cx="{mx}" cy="{y}" r="7" fill="{C["burg2"]}" stroke="{C["gold"]}" stroke-width="1.4"/>' + ccross(mx, y, 3.6, C['cape'])
        else:
            for dx, dy in ((-3, -2), (3, -2), (0, 2), (-3, 5), (3, 5), (0, 8)):
                g += f'<circle cx="{mx+dx}" cy="{y-4+dy}" r="2" fill="{C["cape"]}"/>'
            g += f'<path d="M{mx-8} {y-8}q8 -6 16 0" fill="none" stroke="{C["gold"]}" stroke-width="1.4"/>'
        y += 26; k += 1
    return g

def crown():
    g = f'<path d="M113 70C108 34 128 8 150 6C172 8 192 34 187 70Q150 60 113 70Z" fill="{C["cape"]}" stroke="{C["gold"]}" stroke-width="4"/>'
    g += f'<path d="M119 64C116 36 132 16 150 14C168 16 184 36 181 64" fill="none" stroke="{C["gold2"]}" stroke-width="1.4" stroke-dasharray="3 3"/>'
    g += f'<path d="M113 70Q150 60 187 70" fill="none" stroke="{C["gold"]}" stroke-width="5"/>'
    g += quatrefoil(150, 34, 15)
    return g

def face(smile=True):
    g = ''
    for x, s in ((118, 1), (182, -1)):   # white cloth at the sides of the head, then ears
        g += f'<path d="M{x+2*s} 66q{-10*s} 18 {-4*s} 48q{6*s} 4 {10*s} -6z" fill="{C["cloth"]}" stroke="#D8D8D8" stroke-width="1"/>'
    g += f'<path d="M150 58C128 58 120 72 121 90C122 108 131 124 150 128C169 124 178 108 179 90C180 72 172 58 150 58Z" fill="{C["skin"]}" stroke="{O}" stroke-width="1.8"/>'
    g += f'<path d="M121 90C122 108 131 124 150 128C139 120 132 108 130 92Z" fill="{C["skinS"]}" opacity=".45"/>'
    for x in (138, 162):
        g += (f'<g><path d="M{x-9} 86Q{x} 78 {x+9} 86Q{x} 91 {x-9} 86Z" fill="#FBF7F0" stroke="{O}" stroke-width="1.5"/><circle cx="{x}" cy="85.6" r="3.8" fill="#3A2416"/><circle cx="{x}" cy="85.6" r="1.7" fill="#120B07"/><circle cx="{x+1.3}" cy="84.4" r=".9" fill="#fff"/>'
              f'<path d="M{x-10} 86Q{x} 77 {x+10} 86Q{x} 78 {x-10} 86Z" fill="{C["skin"]}"><animate attributeName="d" values="M{x-10} 86Q{x} 77 {x+10} 86Q{x} 78 {x-10} 86Z;M{x-10} 86Q{x} 77 {x+10} 86Q{x} 78 {x-10} 86Z;M{x-10} 86Q{x} 77 {x+10} 86Q{x} 93 {x-10} 86Z;M{x-10} 86Q{x} 77 {x+10} 86Q{x} 78 {x-10} 86Z;M{x-10} 86Q{x} 77 {x+10} 86Q{x} 78 {x-10} 86Z" keyTimes="0;.9;.94;.98;1" dur="5.5s" repeatCount="indefinite"/></path></g>')
        g += f'<path d="M{x-10} 77Q{x} 72 {x+10} 76" fill="none" stroke="{C["beard"]}" stroke-width="3" stroke-linecap="round"/>'
    g += f'<path d="M150 84Q148 98 145 101Q150 104 155 101" fill="none" stroke="{C["skinS"]}" stroke-width="1.8" stroke-linecap="round"/>'
    # short trimmed beard along the jaw, moustache, smile
    g += f'<path d="M122 92C122 112 132 132 150 136C168 132 178 112 178 92C176 104 170 114 162 116Q150 120 138 116C130 114 124 104 122 92Z" fill="{C["beard"]}" stroke="{O}" stroke-width="1.4"/>'
    g += f'<path d="M138 107Q144 102 150 105Q156 102 162 107Q156 110 150 108Q144 110 138 107Z" fill="{C["beard"]}"/>'
    g += f'<path d="M142 112Q150 118 158 112" fill="none" stroke="#7A3B2C" stroke-width="2" stroke-linecap="round"/>' if smile else ''
    for d in ('M128 108q4 10 10 16', 'M172 108q-4 10 -10 16', 'M150 122v10'):
        g += f'<path d="{d}" fill="none" stroke="{C["beardL"]}" stroke-width="1.2" stroke-linecap="round"/>'
    return g + crown()

def cape():
    g = f'<path d="M58 182Q72 146 150 140Q228 146 242 182L254 420H46Z" fill="{C["cape"]}" stroke="{O}" stroke-width="2"/>'
    for i in range(7):          # faint brocade pattern
        for j in range(9):
            x = 64 + i * 30 + (j % 2) * 15; y = 176 + j * 28
            g += f'<path d="M{x} {y-5}L{x+5} {y}L{x} {y+5}L{x-5} {y}Z" fill="none" stroke="{C["cape2"]}" stroke-width="1.2"/>'
    g += f'<path d="M46 412Q150 400 254 412" fill="none" stroke="{C["gold"]}" stroke-width="5"/>'
    g += quatrefoil(86, 246, 26) + quatrefoil(214, 246, 26)
    g += band(112, 136, 140, 420) + band(164, 188, 140, 420)
    g += f'<path d="M138 140L162 140L164 420H136Z" fill="{C["gold"]}" stroke="{C["gold2"]}" stroke-width="1.4"/>'
    for y in (170, 210, 250, 290, 330, 370):
        g += ccross(150, y, 5, C['burg'])
    g += f'<path d="M126 138Q150 152 174 138L170 130Q150 142 130 130Z" fill="{C["burg"]}" stroke="{C["gold"]}" stroke-width="1.6"/>'
    return g

def folded_hands(cx, cy):
    g = f'<g transform="translate({cx} {cy})"><path d="M-2 -40h4v36h-4z" fill="#6B3E22"/>' + ccross(0, -44, 7, '#6B3E22')
    g += f'<path d="M-20 -4Q-22 10 -8 14Q0 16 8 14Q22 10 20 -4Q10 -10 0 -6Q-10 -10 -20 -4Z" fill="{C["skin"]}" stroke="{O}" stroke-width="1.5"/>'
    g += f'<path d="M-12 2q12 6 24 0M-10 8q10 5 20 0" fill="none" stroke="{C["skinS"]}" stroke-width="1.3"/></g>'
    return g

def portrait():
    g = f'<rect width="300" height="420" fill="{C["ochre"]}"/><path d="M50 420V150a100 100 0 0 1 200 0v270" fill="#FBF4E4"/>' + border(300, 420)
    p = cape() + folded_hands(150, 330)
    p += f'<g>{face()}<animateTransform attributeName="transform" type="rotate" values="0 150 130;1.5 150 130;0 150 130;-1.5 150 130;0 150 130" dur="9s" repeatCount="indefinite"/></g>'
    g += f'<g transform="translate(15 26) scale(.9)"><g>{p}<animateTransform attributeName="transform" type="translate" values="0 0;0 -2;0 0" dur="4.5s" repeatCount="indefinite"/></g></g>'
    return f'<svg viewBox="0 0 300 420" width="100%" height="100%" role="img" aria-label="Abouna in his Liturgy vestments, smiling, hands folded with a small cross">{g}</svg>'

def offering():
    """Abouna, in the same vestments, looks down, lifts the chosen Qorban with both hands, sets it down."""
    T = 'keyTimes="0;.15;.32;.5;.72;.88;1" dur="8s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(6) + '"'
    hp = lambda k, s: {0: (150 + 30*s, 230), 1: (150 + 16*s, 236), 2: (150 + 18*s, 170)}[k]
    seq = [0, 1, 1, 2, 2, 1, 0]
    g = f'<rect width="400" height="300" fill="{C["ochre"]}"/><path d="M100 300V118a100 100 0 0 1 200 0v182" fill="#FBF4E4"/>' + border(400, 300)
    for x in (60, 340):
        g += f'<path d="M{x} 14v40" stroke="{O}" stroke-width="1.2"/><ellipse cx="{x}" cy="64" rx="9" ry="12" fill="#FBF6EA" stroke="{O}" stroke-width="1.4"/><circle cx="{x}" cy="80" r="3" fill="{C["gold"]}"/>'
    g += f'<circle cx="200" cy="172" r="64" fill="#FFE7A3" opacity="0"><animate attributeName="opacity" values="0;0;0;.6;.6;0;0" {T}/></circle>'
    pr = cape()
    for s in (-1, 1):   # white sleeves come out of the cape's front opening
        vals = []
        for k in seq:
            hx, hy = hp(k, s); sx = 150 + 30*s; sy = 250
            vals.append(f'M{sx-8} {sy}Q{(sx+hx)/2 - 10*s:.1f} {(sy+hy)/2:.1f} {hx-8*s} {hy-4}L{hx+6*s} {hy+6}Q{(sx+hx)/2 + 6*s:.1f} {(sy+hy)/2 + 10:.1f} {sx+8} {sy+14}Z')
        pr += f'<path d="{vals[0]}" fill="#FFFFFF" stroke="{O}" stroke-width="1.4"><animate attributeName="d" values="{keys(vals)}" {T}/></path>'
    pr += f'<g>{face()}<animateTransform attributeName="transform" type="rotate" values="0 150 130;0 150 130;4 150 130;-2 150 130;-2 150 130;4 150 130;0 150 130" {T}/></g>'
    g += f'<g transform="translate(62 20) scale(.92)">{pr}'
    for s in (-1, 1):
        g += (f'<g><path d="M-8 -4Q-9 6 -2 9Q6 10 9 3Q10 -4 4 -7Q-4 -8 -8 -4Z" fill="{C["skin"]}" stroke="{O}" stroke-width="1.4"/>'
              f'<animateTransform attributeName="transform" type="translate" values="{keys([" ".join(map(str, hp(k, s))) for k in seq])}" {T}/></g>')
    g += '</g>'
    g += f'<rect x="70" y="236" width="260" height="64" fill="{C["burg"]}" stroke="{O}" stroke-width="1.6"/><path d="M70 240h260M70 292h260" stroke="{C["gold"]}" stroke-width="3"/>' + ccross(200, 266, 12, C['gold'])
    g += f'<path d="M108 236Q200 214 292 236L280 262Q200 276 120 262Z" fill="#B8864A" stroke="{O}" stroke-width="1.4"/>'
    g += f'<path d="M112 238Q150 206 200 214Q250 206 288 238Q250 230 200 236Q150 230 112 238Z" fill="#FFFFFF" stroke="#D9D4CA" stroke-width="1.2"/>'
    for i, x in enumerate((146, 166, 186, 214, 234, 254)):
        g += qorban(x, 222 - (4 if i in (2, 3) else 0), 15)
    by = [228, 228, 228, 166, 166, 228, 228]
    g += f'<g>{qorban(200, 0, 16)}<animateTransform attributeName="transform" type="translate" values="{keys([f"0 {y+6}" for y in by])}" {T}/></g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="Abouna lifts the chosen Qorban with both hands">{g}</svg>'
