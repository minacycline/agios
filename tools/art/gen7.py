# The Fraction, close up, from Mina's photo (2026-12-04): Abouna's hands in white sleeves with gold embroidered cuffs
# break the Qorban over the silver paten; red altar cloth, a lace cover at the side. The bread breaks in two, a few
# crumbs fall onto the paten, then the halves come back together. 8 seconds, loops.
import math
from gen2 import SPL, keys
from gen3 import ccross
F = dict(cloth='#A8141F', cloth2='#86101A', lace='#F6F1E6', paten='#D7DBE2', paten2='#A6ADBA', crust='#D9963E', crust2='#B9752A', crumb='#F3D9A0',
         skin='#C98E62', skinS='#AE7550', sleeve='#FFFFFF', cuff='#F0E2BC', gold='#D4A23A', ink='#4A2A16', red='#7A1424')
O = F['ink']

def half(side):
    """One half of the loaf (side -1 left, 1 right), seen from a little above, with a torn inner edge."""
    r, ry = 52, 40; s = side
    jag = ' '.join(f'L{s*(3 if i % 2 else -2):.1f} {-ry + i*ry*2/9:.1f}' for i in range(10))
    outer = f'M0 {-ry}A{r} {ry} 0 0 {1 if s > 0 else 0} 0 {ry}'
    g = f'<path d="{outer}{jag[jag.index("L"):] if False else ""}Z" fill="{F["crust"]}" stroke="{F["crust2"]}" stroke-width="1.6"/>'
    g = f'<path d="{outer} ' + ' '.join(f'L{s*(3 if i % 2 else -2):.1f} {ry - i*ry*2/9:.1f}' for i in range(10)) + f'Z" fill="{F["crust"]}" stroke="{F["crust2"]}" stroke-width="1.6"/>'
    g += f'<path d="M{s*4} {-ry+6} ' + ' '.join(f'L{s*(7 if i % 2 else 3):.1f} {-ry + 6 + i*(2*ry-12)/9:.1f}' for i in range(10)) + f'L{s*12} {ry-8}L{s*14} {-ry+10}Z" fill="{F["crumb"]}"/>'
    g += f'<ellipse cx="{s*26}" cy="-14" rx="16" ry="8" fill="#E9B266" opacity=".7"/>'
    g += f'<path d="M{s*4} -14L{s*18} 0L{s*4} 14Z" fill="#C98845" stroke="{F["crust2"]}" stroke-width=".9"/>'   # half of the square stamp
    g += f'<path d="M{s*4} -7L{s*11} 0L{s*4} 7" fill="none" stroke="{F["crust2"]}" stroke-width=".7"/>'
    g += f'<path d="M0 -26A{26} {20} 0 0 {1 if s > 0 else 0} 0 26" fill="none" stroke="#B9783A" stroke-width="1.1"/>'
    return g

def hand_sleeve(side):
    """A hand holding the half from the outside, thumb on top, coming out of a white sleeve with a gold cuff."""
    s = side
    g = f'<path d="M{s*120} 150Q{s*90} 70 {s*62} 40L{s*36} 62Q{s*62} 110 {s*80} 170Z" fill="{F["sleeve"]}" stroke="{O}" stroke-width="1.6"/>'
    g += f'<path d="M{s*68} 46L{s*40} 66L{s*48} 80L{s*76} 58Z" fill="{F["cuff"]}" stroke="{F["gold"]}" stroke-width="1.6"/>'
    for k in range(3):
        g += f'<circle cx="{s*(48 + k*9)}" cy="{70 - k*7}" r="2.4" fill="{F["gold"]}"/>'
    g += f'<path d="M{s*58} 34Q{s*72} 6 {s*58} -12Q{s*44} -22 {s*36} -6Q{s*30} 16 {s*36} 50Z" fill="{F["skin"]}" stroke="{O}" stroke-width="1.5"/>'
    g += f'<path d="M{s*40} -14Q{s*30} -30 {s*16} -32Q{s*8} -30 {s*12} -22Q{s*24} -18 {s*34} -2Z" fill="{F["skin"]}" stroke="{O}" stroke-width="1.5"/>'   # thumb on top of the bread
    g += f'<path d="M{s*52} 6q{-s*6} 6 {-s*4} 14M{s*54} 22q{-s*6} 6 {-s*4} 12" fill="none" stroke="{F["skinS"]}" stroke-width="1.4"/>'
    return g

def fraction():
    T = 'keyTimes="0;.18;.38;.62;.82;1" dur="8s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(5) + '"'
    g = f'<rect width="400" height="300" fill="{F["cloth"]}"/>'
    for i in range(9):
        g += f'<path d="M{i*48} 0v300" stroke="{F["cloth2"]}" stroke-width="1" opacity=".5"/>'
    g += f'<path d="M260 0H400V96Q330 110 260 80Z" fill="{F["lace"]}"/>'
    for i in range(9):
        g += f'<circle cx="{268 + i*16}" cy="{86 + 8*math.sin(i)}" r="6" fill="none" stroke="#D8D0C0" stroke-width="1.2"/>'
    g += f'<ellipse cx="205" cy="200" rx="150" ry="62" fill="{F["paten2"]}"/><ellipse cx="205" cy="194" rx="146" ry="58" fill="{F["paten"]}"/><ellipse cx="205" cy="200" rx="110" ry="40" fill="#C6CBD4"/>'
    g += f'<ellipse cx="150" cy="180" rx="40" ry="8" fill="#FFFFFF" opacity=".5"/>'
    # crumbs that fall onto the paten while the halves are apart
    for k, (x, y) in enumerate(((196, 160), (206, 158), (201, 166), (210, 164))):
        g += (f'<circle cx="{x}" cy="{y}" r="2.6" fill="{F["crumb"]}" stroke="{F["crust2"]}" stroke-width=".6" opacity="0">'
              f'<animate attributeName="cy" values="{y};{y};{y};{y+40};{y+40};{y}" {T}/><animate attributeName="opacity" values="0;0;1;1;0;0" {T}/></circle>')
    for s in (-1, 1):
        moves = [f'0 0', '0 0', f'{24*s} -4', f'{24*s} -4', '0 0', '0 0']
        turns = ['0', '0', f'{14*s}', f'{14*s}', '0', '0']
        g += (f'<g transform="translate(205 150)"><g>'
              f'<g>{half(s)}{hand_sleeve(s)}<animateTransform attributeName="transform" type="rotate" values="{keys(turns)}" {T}/></g>'
              f'<animateTransform attributeName="transform" type="translate" values="{keys(moves)}" {T}/></g></g>')
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="Abouna\'s hands break the Qorban in two over the silver paten">{g}</svg>'
