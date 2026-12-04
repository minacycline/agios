# The haikal, second pass (2026-12-04), from Mina's newer photos: the curtain closed and the altar opened.
# Big carved central arch with rosettes and a round medallion on top; a plain gold panel inside the arch (no figures);
# a large rectangular red velvet curtain with a big gold Coptic cross, four small gold crosses and a gold fringe;
# side sections with rows of arched icon frames (plain gold), arched side doors with red curtains, carved pillars,
# pews with rosette ends and the red carpet. When the curtain opens: a light apse, a plain gold ring, the marble
# altar with its covers and candles, tall gold candle stands, and hanging lamps.
from gen3 import ccross
from gen14 import A, flame, lace_edge

H = dict(wood='#CE9150', woodL='#E4B074', woodD='#9E6326', woodDD='#764316', gold='#E3BC62', goldL='#F8E6B0', goldS='#B98A34',
         velvet='#9A1628', velvetL='#B32A3E', velvetD='#6C0D1B', ceil='#F4F1EA', ceilS='#E2DDD2', apse='#D6E4F0', apseS='#BBCFE2',
         marble='#F2F0EB', marbleS='#D9D5CD', carpet='#B3202C', carpetD='#8A1620', pew='#C98B4B', pewD='#9A6229')

def R(x, y, w, h, f, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {extra}/>'

def rosette(cx, cy, r, c1=None, c2=None):
    c1, c2 = c1 or H['woodL'], c2 or H['woodD']
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c2}"/><circle cx="{cx}" cy="{cy-.6}" r="{r*.82:.1f}" fill="{c1}"/>'
    for k in range(8):
        g += f'<ellipse cx="{cx}" cy="{cy - r*.45:.1f}" rx="{r*.18:.1f}" ry="{r*.32:.1f}" fill="{c2}" opacity=".6" transform="rotate({k*45} {cx} {cy})"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="{r*.22:.1f}" fill="{c2}"/>'

def icon(x, y, w, h):
    r = w / 2
    a = lambda i: f'M{x+i} {y+h-i}V{y+r}a{r-i} {r-i} 0 0 1 {w-2*i} 0V{y+h-i}Z'
    return (f'<path d="{a(-2)}" fill="{H["woodDD"]}"/><path d="{a(0)}" fill="{H["gold"]}"/><path d="{a(2.2)}" fill="{H["goldL"]}"/>'
            f'<path d="M{x+r} {y+2.4}a{r-2.4} {r-2.4} 0 0 1 {r-2.4} {r-2.4}V{y+h-2.2}H{x+r}Z" fill="{H["gold"]}" opacity=".5"/>')

def carved_arch(cx, top, w, h, band=4):
    r = w / 2
    return (f'<path d="M{cx-r-band} {top+h}V{top+r}a{r+band} {r+band} 0 0 1 {2*(r+band)} 0V{top+h}H{cx+r}V{top+r}a{r} {r} 0 0 0 {-2*r} 0V{top+h}Z" fill="{H["woodD"]}"/>'
            f'<path d="M{cx-r-band} {top+r}a{r+band} {r+band} 0 0 1 {2*(r+band)} 0" fill="none" stroke="{H["woodL"]}" stroke-width="1.4"/>')

def big_cross(cx, cy, s, col, col2):
    """The large embroidered Coptic cross on the curtain: four flared arms with points, a knot in the middle."""
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    for a in (0, 90, 180, 270):
        g += (f'<g transform="rotate({a})"><path d="M-6 -6L-9 -26L-14 -30L0 -40L14 -30L9 -26L6 -6Z" fill="{col}"/>'
              f'<path d="M-3 -8L-5 -26L0 -32L5 -26L3 -8Z" fill="{col2}"/><circle cx="0" cy="-36" r="2.4" fill="{col2}"/></g>')
    return g + f'<circle r="9" fill="{col}"/><circle r="5" fill="{col2}"/><circle r="2" fill="{col}"/></g>'

def curtain(x0, x1, top, bot):
    g = R(x0, top, x1 - x0, bot - top, H['velvet'])
    for i in range(12):                      # soft vertical folds
        fx = x0 + (x1 - x0) * (i + .5) / 12
        g += f'<path d="M{fx:.1f} {top}V{bot}" stroke="{H["velvetL"] if i % 2 else H["velvetD"]}" stroke-width="3.4" opacity=".45"/>'
    cx, cy = (x0 + x1) / 2, (top + bot) / 2 - 4
    g += big_cross(cx, cy, 1.0, H['gold'], H['goldS'])
    for dx, dy in ((-46, -36), (46, -36), (-46, 40), (46, 40)):
        g += ccross(cx + dx, cy + dy, 5, H['gold'])
    g += f'<path d="M{cx-1} {cy-56}l1 -5l1 5zM{cx-1} {cy+52}l1 5l1 -5z" fill="{H["gold"]}"/>'
    g += R(x0, bot - 6, x1 - x0, 6, H['gold']) + ''.join(f'<path d="M{x0 + 1.5 + k*3:.1f} {bot}v4" stroke="{H["goldS"]}" stroke-width="1.3"/>' for k in range(int((x1 - x0) // 3)))
    return g

def apse_and_altar():
    """What you see when the curtain opens: the sanctuary with the altar."""
    g = R(122, 128, 156, 112, H['apse']) + f'<path d="M122 128H278V140Q200 132 122 140Z" fill="{H["apseS"]}"/>'
    g += f'<circle cx="200" cy="168" r="26" fill="none" stroke="{H["gold"]}" stroke-width="3"/><circle cx="200" cy="168" r="21" fill="{H["goldL"]}" opacity=".7"/>'
    for x in (140, 160, 240, 260):           # hanging lamps
        g += f'<path d="M{x} 128v{10 + (x % 3)*3}" stroke="{H["goldS"]}" stroke-width=".8"/><path d="M{x-3} {138 + (x % 3)*3}h6l-3 7z" fill="{H["gold"]}"/>'
    g += f'<path d="M150 240L160 226H240L250 240Z" fill="{A["rugD"]}"/><path d="M156 240L164 229H236L244 240Z" fill="{A["rug"]}"/>'
    # marble altar with lace cover and red cloth, ark and covered offering, two candles
    g += R(170, 196, 60, 32, H['marble']) + R(214, 196, 16, 32, H['marbleS']) + f'<circle cx="200" cy="212" r="9" fill="none" stroke="#A39A8B" stroke-width=".9"/>' + ccross(200, 212, 5, '#A39A8B')
    g += R(166, 190, 68, 7, H['velvet']) + f'<path d="M166 186H234V192L218 192L208 204L198 192H186L176 204L170 192H166Z" fill="#FBF8F1"/>'
    g += R(188, 168, 24, 19, H['wood']) + R(191, 172, 6, 12, H['goldL']) + R(203, 172, 6, 12, H['goldL']) + f'<path d="M184 170Q200 158 216 170Z" fill="#FBF8F1"/>'
    g += f'<path d="M190 187Q192 178 200 178Q208 178 210 187Z" fill="#FBF8F1"/>'
    for k, x in enumerate((174, 226)):
        g += R(x - 1, 172, 2, 14, H['gold']) + R(x - 1.6, 164, 3.2, 8, '#FFFFFF')
        g += f'<g transform="translate(0 {-2})">{flame(x, 164, k).replace("rx=\"7\" ry=\"9\"", "rx=\"4\" ry=\"5\"")}</g>'
    for x in (150, 250):                     # tall gold candle stands beside the altar
        g += R(x - 1.4, 176, 2.8, 58, H['gold']) + f'<path d="M{x-7} 236h14l-7 -6z" fill="{H["gold"]}"/>' + f'<path d="M{x-6} 176h12l-2 -4h-8z" fill="{H["gold"]}"/>'
        g += R(x - 1.6, 162, 3.2, 10, '#FFFFFF') + flame(x, 162, 2 if x > 200 else 3)
    return g

def haikal():
    T = 'dur="10s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.25;.42;.78;.95;1" keySplines=".45 0 .3 1;.45 0 .3 1;.45 0 .3 1;.45 0 .3 1;.45 0 .3 1"'
    g = R(0, 0, 400, 300, H['ceil']) + ''.join(R(x, 0, 60, 4, H['ceilS']) for x in (30, 310))
    # the screen body, full width
    g += R(0, 44, 400, 196, H['wood']) + R(0, 44, 400, 4, H['woodL']) + R(0, 48, 400, 4, H['woodD'])
    for s in (-1, 1):                        # side sections: a row of icon frames, then a side door and a tall icon
        x0 = 0 if s < 0 else 292
        for i in range(4):
            ix = x0 + 6 + i * 26
            g += carved_arch(ix + 10, 56, 20, 38, 3) + icon(ix, 58, 20, 36)
        g += R(x0, 98, 108, 6, H['woodD']) + ''.join(rosette(x0 + 10 + k*22, 101, 3) for k in range(5))
        door_x = x0 + 16 if s < 0 else x0 + 60
        tall_x = x0 + 60 if s < 0 else x0 + 16
        g += carved_arch(door_x + 16, 110, 32, 128, 4)
        g += f'<path d="M{door_x} 238V126a16 16 0 0 1 32 0V238Z" fill="{H["velvet"]}"/><path d="M{door_x+20} 111a16 16 0 0 1 12 15V238H{door_x+20}Z" fill="{H["velvetD"]}" opacity=".55"/>'
        g += ccross(door_x + 16, 150, 4, H['gold']) + ccross(door_x + 16, 190, 6, H['gold'])
        g += carved_arch(tall_x + 16, 112, 32, 126, 4) + icon(tall_x, 114, 32, 124)
        for px in (x0 + 2, x0 + 54, x0 + 104):
            g += R(px, 104, 4, 136, H['woodD'])
    # the great central arch with rosettes and a round medallion; a plain gold panel inside
    g += f'<path d="M100 128V118a100 100 0 0 1 200 0V128Z" fill="{H["woodD"]}"/><path d="M106 128V118a94 94 0 0 1 188 0V128Z" fill="{H["wood"]}"/>'
    for k in range(13):
        import math
        a = math.pi * (k + .5) / 13
        g += rosette(200 - 86 * math.cos(a), 118 - 86 * math.sin(a), 4.2)
    g += f'<path d="M122 128V118a78 78 0 0 1 156 0V128Z" fill="{H["woodDD"]}"/><path d="M125 126V118a75 75 0 0 1 150 0V126Z" fill="{H["gold"]}"/>'
    g += f'<path d="M134 124V118a66 66 0 0 1 132 0V124Z" fill="{H["goldL"]}"/><ellipse cx="200" cy="100" rx="40" ry="18" fill="#FFFFFF" opacity=".35"/>'
    g += f'<circle cx="200" cy="30" r="15" fill="{H["woodDD"]}"/><circle cx="200" cy="30" r="12" fill="{H["gold"]}"/><circle cx="200" cy="30" r="9" fill="{H["goldL"]}"/>' + ccross(200, 30, 5, H['goldS'])
    g += R(118, 126, 164, 8, H['woodD']) + R(118, 126, 164, 2, H['woodL'])
    for px in (106, 278):                    # carved pillars beside the door
        g += R(px, 134, 16, 106, H['woodD']) + R(px + 2, 134, 12, 106, H['wood']) + ''.join(rosette(px + 8, 150 + k*22, 4.6) for k in range(4))
    # behind the curtain: the sanctuary and the altar; then the two curtain halves that slide apart
    g += '<clipPath id="h15door"><rect x="122" y="134" width="156" height="106"/></clipPath><g clip-path="url(#h15door)">' + apse_and_altar()
    for s in (-1, 1):
        cid = f'h15c{s+1}'
        g += (f'<clipPath id="{cid}"><rect x="{122 if s < 0 else 200}" y="130" width="78" height="112"/></clipPath>'
              f'<g><g clip-path="url(#{cid})">{curtain(122, 278, 134, 240)}</g>'
              f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;{80*s} 0;{80*s} 0;0 0;0 0" {T}/></g>')
    g += '</g>'
    # floor: marble in the middle, red carpet, pews with rosette ends
    g += R(0, 240, 400, 60, H['carpet']) + f'<path d="M150 240H250L268 300H132Z" fill="{H["marble"]}"/><path d="M200 240H250L268 300H220Z" fill="{H["marbleS"]}" opacity=".6"/>'
    g += R(0, 240, 400, 3, H['woodDD'])
    for s in (-1, 1):
        for k in range(2):                   # pews seen from behind: a long back, then a carved end panel by the aisle
            y = 250 + k*24
            x0, x1 = (0, 128 - k*6) if s < 0 else (272 + k*6, 400)
            g += R(x0, y, x1 - x0, 20, H['pewD']) + R(x0, y, x1 - x0, 6, H['pew']) + R(x0, y + 6, x1 - x0, 2, H['woodL'])
            ex = x1 - 18 if s < 0 else x0 - 2
            g += f'<path d="M{ex} 300V{y-6}a10 10 0 0 1 20 0V300Z" fill="{H["pew"]}"/><path d="M{ex+14} 300V{y-4}a10 10 0 0 0 -2 -8V300Z" fill="{H["pewD"]}" opacity=".5"/>' + rosette(ex + 10, y + 4, 6, H['woodL'], H['pewD'])
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="The haikal with the big carved arch; the red curtain with the gold Coptic cross opens to show the altar">{g}</svg>'
