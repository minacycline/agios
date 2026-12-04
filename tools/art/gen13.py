# The haikal redrawn in the new smooth style (2026-12-04), following Mina's church photo: honey carved wood,
# a tall top arch with a plain cross, a row of arched icon frames, carved lattice bands, a wide panel over the door,
# the arched royal door with a red velvet curtain, a silver Coptic cross and gold fringe, side doors with red
# curtains, red carpet and pews. Icons stay plain gold frames: no holy figures are drawn. Carving is shown by
# bevels (a light top edge and a dark bottom edge) instead of outlines.
from gen3 import ccross

H = dict(wood='#D49A52', woodL='#E8BA78', woodD='#A9702F', woodDD='#8A5822', gold='#E3BC62', goldL='#F6E1A6', goldS='#B98A34',
         velvet='#8A1626', velvetL='#A8253A', velvetD='#5E0C19', silver='#F2F0EA', silverS='#C9C6BE', wall='#F3ECDF', wallS='#E6DCC9',
         carpet='#B3202C', carpetS='#8E1822', floor='#E9E0D0', floorS='#D8CCB8', pew='#B77A3A', pewS='#8C5A26', glow='#FFF2C8')

def R(x, y, w, h, f, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"/>'

def bevel(x, y, w, h):
    """A carved, slightly raised panel."""
    return R(x, y, w, h, H['woodD']) + R(x, y, w, h - 1.6, H['woodL']) + R(x + 1.4, y + 1.4, w - 2.8, h - 4.4, H['wood'])

def icon(x, y, w, h):
    r = w / 2
    a = lambda i: f'M{x+i} {y+h-i}V{y+r}a{r-i} {r-i} 0 0 1 {w-2*i} 0V{y+h-i}Z'
    return (f'<path d="{a(-1.6)}" fill="{H["woodDD"]}"/><path d="{a(0)}" fill="{H["gold"]}"/><path d="{a(2.4)}" fill="{H["goldL"]}"/>'
            f'<path d="M{x+r} {y+3}a{r-3} {r-3} 0 0 1 {r-3} {r-3}V{y+h-2.4}H{x+r}Z" fill="{H["gold"]}" opacity=".55"/>')

def lattice(x, y, w, h):
    g = R(x, y, w, h, H['woodDD'])
    n = int(w // 8)
    for i in range(n):
        cx = x + 4 + i * (w / n)
        g += f'<path d="M{cx:.1f} {y+1}l3.4 {h/2-1:.1f}l-3.4 {h/2-1:.1f}l-3.4 {-(h/2-1):.1f}z" fill="{H["woodL"]}"/>'
        g += f'<circle cx="{cx:.1f}" cy="{y+h/2:.1f}" r="1" fill="{H["woodD"]}"/>'
    return g

def curtain_half(side, x0, x1, top, bot):
    """One half of the red velvet curtain, with soft folds and the gold fringe."""
    g = f'<path d="M{x0} {top}H{x1}V{bot}H{x0}Z" fill="{H["velvet"]}"/>'
    w = x1 - x0
    for i in range(4):
        fx = x0 + w * (i + .5) / 4
        g += f'<path d="M{fx:.1f} {top}Q{fx-2:.1f} {(top+bot)/2:.1f} {fx:.1f} {bot}" stroke="{H["velvetL"]}" stroke-width="3" fill="none" opacity=".55"/>'
        g += f'<path d="M{fx+4:.1f} {top}Q{fx+2:.1f} {(top+bot)/2:.1f} {fx+4:.1f} {bot}" stroke="{H["velvetD"]}" stroke-width="2.4" fill="none" opacity=".5"/>'
    g += R(x0, bot - 7, w, 7, H['gold']) + ''.join(f'<path d="M{x0 + 2 + k*3.2:.1f} {bot}v5" stroke="{H["goldS"]}" stroke-width="1.4"/>' for k in range(int(w // 3.2)))
    return g

def silver_cross(cx, cy, s):
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    for a in (0, 90, 180, 270):
        g += (f'<g transform="rotate({a})"><path d="M-3 -4H3V-17H-3Z" fill="{H["silver"]}"/>'
              f'<circle cx="0" cy="-20" r="3.6" fill="{H["silver"]}"/><circle cx="-4" cy="-17" r="2.8" fill="{H["silver"]}"/><circle cx="4" cy="-17" r="2.8" fill="{H["silver"]}"/>'
              f'<path d="M1 -4H3V-17H1Z" fill="{H["silverS"]}"/></g>')
    return g + f'<circle r="5" fill="{H["silver"]}"/><circle r="2.4" fill="{H["silverS"]}"/></g>'

def haikal():
    T = 'dur="10s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.25;.42;.78;.95;1" keySplines=".45 0 .3 1;.45 0 .3 1;.45 0 .3 1;.45 0 .3 1;.45 0 .3 1"'
    g = R(0, 0, 400, 300, H['wall']) + R(0, 0, 400, 14, H['woodD']) + ''.join(bevel(10 + i*48, 2, 42, 10) for i in range(8))
    g += f'<path d="M0 14H400V20H0Z" fill="{H["wallS"]}"/>'
    # the screen body, with a shadow side on the right
    g += R(36, 64, 328, 202, H['wood']) + R(300, 64, 64, 202, H['woodD']) + f'<path d="M300 64H364V266H300Z" fill="{H["woodD"]}" opacity=".35"/>'
    g += R(36, 64, 328, 4, H['woodL'])
    # top arch with the plain wooden cross and two small icons
    g += f'<path d="M166 66V44a34 34 0 0 1 68 0V66Z" fill="{H["woodD"]}"/><path d="M169 66V44a31 31 0 0 1 62 0V66Z" fill="{H["wood"]}"/>'
    g += f'<path d="M174 66V45a26 26 0 0 1 52 0V66Z" fill="{H["glow"]}"/>'
    g += R(197.6, 22, 4.8, 40, H['woodDD']) + R(188, 32, 24, 4.6, H['woodDD'])
    g += icon(176, 46, 10, 18) + icon(214, 46, 10, 18)
    # row of arched icon frames across the top band
    for i in range(14):
        g += icon(44 + i * 22.6, 72, 16, 26)
    g += lattice(36, 101, 328, 8)
    # wide panel over the door, and side panels with icon pairs
    g += bevel(150, 112, 100, 22) + R(162, 116, 76, 14, H['goldL']) + f'<path d="M200 116V130" stroke="{H["gold"]}" stroke-width="1"/>'
    for x in (104, 254):
        g += icon(x, 114, 14, 26) + icon(x + 18, 114, 14, 26)
    for x in (66, 300):
        g += icon(x, 114, 14, 26)
    g += lattice(36, 144, 110, 7) + lattice(254, 144, 110, 7)
    # side doors with red curtains and small crosses
    for x in (46, 322):
        g += f'<path d="M{x-3} 266V188a19 19 0 0 1 38 0V266Z" fill="{H["woodDD"]}"/><path d="M{x} 266V188a16 16 0 0 1 32 0V266Z" fill="{H["velvet"]}"/>'
        g += f'<path d="M{x+20} 172a16 16 0 0 1 12 16V266H{x+20}Z" fill="{H["velvetD"]}" opacity=".6"/>' + ccross(x + 16, 214, 5, H['goldL'])
    for x in (96, 262):
        g += bevel(x, 158, 42, 106) + icon(x + 7, 166, 12, 22) + icon(x + 23, 166, 12, 22) + lattice(x + 4, 196, 34, 6)
        g += bevel(x + 6, 208, 30, 50)
    # the royal door: what is behind it (the altar in soft light), then the curtain halves
    g += f'<path d="M151 266V186a49 49 0 0 1 98 0V266Z" fill="{H["woodDD"]}"/>'
    g += f'<path d="M156 266V186a44 44 0 0 1 88 0V266Z" fill="{H["glow"]}"/>'
    g += f'<path d="M172 266V232H228V266Z" fill="#FFFFFF"/><path d="M172 232H228V238H172Z" fill="{H["gold"]}"/>' + ccross(200, 252, 6, H['gold'])
    g += R(186, 214, 3, 18, H['goldS']) + R(211, 214, 3, 18, H['goldS'])
    g += f'<ellipse cx="187.5" cy="211" rx="2" ry="3.4" fill="#FFB33A"/><ellipse cx="212.5" cy="211" rx="2" ry="3.4" fill="#FFB33A"/>'
    g += '<clipPath id="h13door"><path d="M156 266V186a44 44 0 0 1 88 0V266Z"/></clipPath><g clip-path="url(#h13door)">'
    for s, (x0, x1) in ((-1, (156, 200)), (1, (200, 244))):
        g += (f'<g>{curtain_half(s, x0, x1, 140, 266)}'
              + silver_cross(200 - 22*s if False else (x1 if s < 0 else x0), 196, .9) * 0
              + f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;{40*s} 0;{40*s} 0;0 0;0 0" {T}/></g>')
    g += '</g>'
    # the silver cross sits across the closed curtain; it fades while the curtain is open
    g += f'<g>{silver_cross(200, 196, .95)}<animate attributeName="opacity" values="1;1;0;0;1;1" {T}/></g>'
    g += f'<path d="M151 186a49 49 0 0 1 98 0" fill="none" stroke="{H["gold"]}" stroke-width="2.4"/>'
    # floor, marble step, red carpet and the front pews
    g += R(0, 266, 400, 34, H['floor']) + R(0, 266, 400, 5, H['floorS']) + f'<path d="M140 266H260L262 271H138Z" fill="#FFFFFF" opacity=".7"/>'
    g += f'<path d="M168 271H232L290 300H110Z" fill="{H["carpet"]}"/><path d="M200 271H232L290 300H236Z" fill="{H["carpetS"]}" opacity=".6"/>'
    for s in (-1, 1):
        x = 0 if s < 0 else 300
        g += R(x, 270, 100, 30, H['pew']) + R(x, 270, 100, 5, H['woodL']) + R(x if s > 0 else 90, 270, 10, 30, H['pewS'])
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="The haikal of carved wood with icon frames; the red curtain with the silver cross opens to the altar">{g}</svg>'
