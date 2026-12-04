# The haikal from Mina's photo (2026-12-04), as a cartoon: honey carved wood, a tall arch on top with a plain cross,
# a full row of arched icon frames, a wide panel over the door, carved lattice bands, the arched door with a deep red
# velvet curtain, a silver Coptic cross and gold fringe, side doors with red curtains, side icon frames, red carpet, pews.
# Icons are left as plain gold panels: no holy figures are drawn.
import math
from gen2 import SPL, keys
from gen3 import ccross
W = dict(wood='#D9A35A', woodL='#E8BE7C', woodD='#A8722F', ink='#6A4114', velvet='#7A1020', velvet2='#5A0A17', silver='#F1EEE6', fringe='#D8B25A',
         gold='#E7C267', gold2='#C9973A', wall='#F4EEE3', ceil='#8A5A2B', carpet='#B3202C', pew='#B97A35', pew2='#8E5A22', altar='#F9EDC9')
O = W['ink']

def icon(x, y, w, h):
    """An empty icon frame: arched gold panel with a soft inner light. No figure is drawn."""
    r = w / 2
    return (f'<path d="M{x} {y+h}V{y+r}a{r} {r} 0 0 1 {w} 0V{y+h}Z" fill="{W["gold"]}" stroke="{W["woodD"]}" stroke-width="1.2"/>'
            f'<path d="M{x+3} {y+h-3}V{y+r}a{r-3} {r-3} 0 0 1 {w-6} 0V{y+h-3}Z" fill="#F6E3B0" opacity=".7"/>'
            f'<circle cx="{x+r}" cy="{y+r+2}" r="{r*.45:.1f}" fill="{W["gold2"]}" opacity=".35"/>')

def lattice(x, y, w, h):
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{W["woodD"]}"/>'
    s = h
    for i in range(int(w // s) + 1):
        cx = x + i * s + s / 2
        if cx > x + w: break
        g += f'<path d="M{cx} {y+1}L{cx+s/2-1} {y+h/2}L{cx} {y+h-1}L{cx-s/2+1} {y+h/2}Z" fill="none" stroke="{W["woodL"]}" stroke-width="1"/>'
    return g

def silver_cross(cx, cy, s):
    """The ornate cross on the curtain: a Coptic cross with a star of rays behind it."""
    g = f'<g transform="translate({cx} {cy})">'
    for k in range(8):
        g += f'<path d="M0 0L{s*.18:.1f} {-s*.9:.1f}L0 {-s*1.05:.1f}L{-s*.18:.1f} {-s*.9:.1f}Z" fill="{W["silver"]}" opacity=".75" transform="rotate({k*45+22.5})"/>'
    return g + ccross(0, 0, s * .8, W['silver']) + '</g>'

def curtain():
    T = 'keyTimes="0;.18;.42;.75;.95;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines="' + SPL(5) + '"'
    g = f'<rect width="400" height="300" fill="{W["wall"]}"/>'
    g += f'<rect width="400" height="18" fill="{W["ceil"]}"/>' + ''.join(f'<rect x="{i*50+4}" y="3" width="42" height="12" fill="none" stroke="#B07A40" stroke-width="1"/>' for i in range(8))
    # the altar behind the door (seen when the curtain opens)
    g += f'<rect x="160" y="120" width="80" height="140" fill="{W["altar"]}"/>'
    g += f'<g opacity="0"><path d="M200 130L150 260H250Z" fill="#FFE7A3" opacity=".7"/><animate attributeName="opacity" values="0;0;1;1;0;0" {T}/></g>'
    g += f'<rect x="174" y="214" width="52" height="40" fill="{W["velvet"]}" stroke="{O}" stroke-width="1"/>' + ccross(200, 233, 8, W['gold'])
    g += ccross(200, 168, 12, W['gold'], 1.2, O)
    for x in (184, 216):
        g += (f'<rect x="{x-2}" y="190" width="4" height="22" fill="#EFE6D0"/><circle cx="{x}" cy="183" r="7" fill="#FFE7A3" opacity=".5"><animate attributeName="r" values="6;8;6" dur="1.6s" repeatCount="indefinite"/></circle>'
              f'<path d="M{x} 178c-4 5-3 9 0 10 3-1 4-5 0-10z" fill="#FFC94A"><animate attributeName="d" values="M{x} 178c-4 5-3 9 0 10 3-1 4-5 0-10z;M{x} 176c-5 6-3 11 0 12 3-1 5-6 0-12z;M{x} 178c-4 5-3 9 0 10 3-1 4-5 0-10z" dur="1.3s" repeatCount="indefinite"/></path>')
    # the haikal screen
    scr = f'M20 270V64H164V44a36 36 0 0 1 72 0V64H380V270H264V180a64 64 0 0 0-128 0V270Z'
    g += f'<path d="{scr}" fill="{W["wood"]}" stroke="{O}" stroke-width="1.6"/>'
    g += f'<path d="M168 44a32 32 0 0 1 64 0V62H168Z" fill="{W["wall"]}" stroke="{W["woodD"]}" stroke-width="1"/>'          # opening of the top arch
    g += f'<path d="M198 26h4v32h-4zM190 34h20v4h-20z" fill="{W["ink"]}"/>' + icon(181, 44, 12, 16) + icon(207, 44, 12, 16)  # a plain cross between two small icons
    g += lattice(20, 64, 360, 8)
    for i in range(6):
        g += icon(26 + i * 22.5, 74, 18, 30) + icon(240 + i * 22.5, 74, 18, 30)
    g += f'<rect x="160" y="72" width="80" height="36" fill="{W["gold"]}" stroke="{W["woodD"]}" stroke-width="1.2"/><rect x="164" y="76" width="72" height="28" fill="#F6E3B0" opacity=".7"/>'
    g += f'<path d="M170 76q30-8 60 0" fill="none" stroke="{W["velvet"]}" stroke-width="3" opacity=".5"/>'                     # the wide panel over the door (left plain)
    g += lattice(20, 108, 130, 10) + lattice(250, 108, 130, 10)
    for x in (126, 266):
        g += f'<rect x="{x}" y="118" width="8" height="152" fill="{W["woodL"]}" stroke="{W["woodD"]}" stroke-width="1"/>'
    for i in range(3):
        g += icon(62 + i * 21, 124, 18, 40) + icon(278 + i * 21, 124, 18, 40)
    g += lattice(60, 168, 64, 8) + lattice(276, 168, 64, 8) + lattice(60, 200, 64, 8) + lattice(276, 200, 64, 8)
    # side doors with small red curtains and crosses
    for x in (22, 342):
        g += f'<path d="M{x} 270V150a18 18 0 0 1 36 0V270Z" fill="{W["velvet"]}" stroke="{O}" stroke-width="1"/>' + ccross(x + 18, 190, 6, W['silver'])
    # the central curtain: deep red velvet, silver cross, gold fringe; it gathers to the sides as it opens
    def fabric(x0, w, gather):
        n = 6; pts = [(x0 + w * i / n * gather, 5 * (i % 2)) for i in range(n + 1)]
        top = ' '.join(f'L{x:.1f} 112' for x, _ in pts); bot = ' '.join(f'Q{x - 3:.1f} {262 + d} {x:.1f} 262' for x, d in reversed(pts))
        return f'M{pts[0][0]:.1f} 112{top}L{pts[-1][0]:.1f} 262{bot}Z'
    g += '<clipPath id="h5door"><path d="M136 270V180a64 64 0 0 1 128 0V270Z"/></clipPath><g clip-path="url(#h5door)">'
    for s in (-1, 1):
        x0, w = (136, 64) if s < 0 else (264, -64)
        cl, op = fabric(x0, w, 1), fabric(x0, w, .2)
        g += f'<path d="{cl}" fill="{W["velvet"]}" stroke="{W["velvet2"]}" stroke-width="1.6"><animate attributeName="d" values="{keys([cl, cl, op, op, cl, cl])}" {T}/></path>'
        fx = [x0 + w * i / 12 for i in range(13)]
        fr_c = f'M{x0} 262H{x0 + w}V270H{x0}Z'; fr_o = f'M{x0} 262H{x0 + w * .2:.1f}V270H{x0}Z'
        g += f'<path d="{fr_c}" fill="{W["fringe"]}"><animate attributeName="d" values="{keys([fr_c, fr_c, fr_o, fr_o, fr_c, fr_c])}" {T}/></path>'
    g += f'<g>{silver_cross(200, 196, 26)}<animate attributeName="opacity" values="1;1;0;0;1;1" {T}/></g></g>'
    g += f'<path d="M136 180a64 64 0 0 1 128 0" fill="none" stroke="{W["woodD"]}" stroke-width="5"/>'
    # floor: red carpet to the door, the first pews on each side
    g += f'<rect y="270" width="400" height="30" fill="#E8D7BE"/><path d="M168 270H232L262 300H138Z" fill="{W["carpet"]}"/>'
    for x, d in ((0, 1), (400, -1)):
        g += f'<path d="M{x} 262h{120*d}v38H{x}Z" fill="{W["pew"]}" stroke="{O}" stroke-width="1.2"/><path d="M{x} 274h{120*d}" stroke="{W["pew2"]}" stroke-width="3"/>'
        g += f'<path d="M{x + 120*d} 254v46" stroke="{W["pew2"]}" stroke-width="8"/>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="The haikal: carved wood, icon frames, and a red velvet curtain with a silver Coptic cross that opens to the altar">{g}</svg>'
