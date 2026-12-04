# The altar inside the haikal, from Mina's three photos (2026-12-04), in the new smooth style:
# a square altar with twisted corner columns, a red velvet cover with gold embroidery and fringe, a white lace cloth
# with pointed drops, the wooden ark with little windows under its lace canopy, the covered offering in front of it,
# a small gold box, two candlesticks, a patterned rug, and a blue apse wall. Two finishes from the photos: carved
# honey wood with an inlaid Coptic cross panel, or white marble with an engraved Coptic cross in a circle.
# The wall paintings are NOT drawn: only plain gold rings and stars, so no holy figure appears.
from gen3 import ccross

A = dict(wall='#4F78A8', wallL='#6A90BC', wallD='#3C5F8A', gold='#E3BC62', goldL='#F6E1A6', goldS='#B98A34',
         wood='#D9A35A', woodL='#EBC07E', woodD='#A56C2C', woodDD='#6E3F16', marble='#F1EFEA', marbleS='#D8D4CC', vein='#BDB7AC',
         velvet='#8E1626', velvetD='#650F1C', lace='#FBF8F1', laceS='#E7E0D2', rug='#B7202C', rugD='#8A1620', rugG='#E2B654',
         floor='#D9D2C6', glow='#FFE9A8', flame='#FFB12E', flameL='#FFF1B8')

def R(x, y, w, h, f, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {extra}/>'

def twisted(x, y, w, h, base, light, dark, cid):
    """A barley-twist column: diagonal bands clipped to the column, light on the left, shadow on the right."""
    g = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w/2.6:.1f}"/></clipPath><g clip-path="url(#{cid})">'
    g += R(x, y, w, h, base)
    step = w * .9
    k = 0
    yy = y - w
    while yy < y + h + w:
        g += f'<path d="M{x} {yy:.1f}L{x+w} {yy - w*.8:.1f}L{x+w} {yy - w*.8 + step*.45:.1f}L{x} {yy + step*.45:.1f}Z" fill="{light}" opacity=".75"/>'
        yy += step
    g += R(x + w*.68, y, w*.32, h, dark, 'opacity=".45"') + '</g>'
    g += R(x - 3, y - 6, w + 6, 7, light) + R(x - 3, y + h - 1, w + 6, 7, dark)
    return g

def coptic_panel_wood(x, y, w, h):
    """Inlaid geometric Coptic cross in dark wood, as on the carved altar."""
    cx, cy = x + w/2, y + h/2
    g = R(x, y, w, h, A['woodD']) + R(x + 4, y + 4, w - 8, h - 8, A['wood'])
    a = min(w, h) * .36
    t = a * .34
    g += f'<path d="M{cx-t} {cy-a}H{cx+t}V{cy-t}H{cx+a}V{cy+t}H{cx+t}V{cy+a}H{cx-t}V{cy+t}H{cx-a}V{cy-t}H{cx-t}Z" fill="{A["woodDD"]}"/>'
    t2 = t * .45
    g += f'<path d="M{cx-t2} {cy-a+5}H{cx+t2}V{cy-t2}H{cx+a-5}V{cy+t2}H{cx+t2}V{cy+a-5}H{cx-t2}V{cy+t2}H{cx-a+5}V{cy-t2}H{cx-t2}Z" fill="{A["woodL"]}"/>'
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):     # corner lattice
        g += f'<path d="M{cx + dx*(a+2)} {cy + dy*(t+4)}L{cx + dx*(t+4)} {cy + dy*(a+2)}" stroke="{A["woodDD"]}" stroke-width="3"/>'
    return g

def coptic_panel_marble(x, y, w, h):
    cx, cy = x + w/2, y + h/2
    g = R(x, y, w, h, A['marble']) + R(x + w*.72, y, w*.28, h, A['marbleS'], 'opacity=".5"')
    for d in (f'M{x+10} {y+20}Q{x+50} {y+40} {x+70} {y+90}', f'M{x+w-30} {y+8}Q{x+w-60} {y+50} {x+w-40} {y+h-10}', f'M{x+30} {y+h-6}Q{x+70} {y+h-30} {x+120} {y+h-20}'):
        g += f'<path d="{d}" fill="none" stroke="{A["vein"]}" stroke-width=".8" opacity=".7"/>'
    r = min(w, h) * .42
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8C8272" stroke-width="1.2"/>'
    a, t = r * .8, r * .26
    g += f'<path d="M{cx-t} {cy-a}H{cx+t}V{cy-t}H{cx+a}V{cy+t}H{cx+t}V{cy+a}H{cx-t}V{cy+t}H{cx-a}V{cy-t}H{cx-t}Z" fill="none" stroke="#8C8272" stroke-width="1.2"/>'
    g += ccross(cx, cy, t * .8, '#A59C8C')
    return g

def lace_edge(x0, x1, y, n, col):
    g = ''
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        g += f'<circle cx="{x:.1f}" cy="{y}" r="{(x1-x0)/n/2:.1f}" fill="{col}"/>'
    return g

def flame(x, y, k):
    """A candle flame that flickers in place (it scales from its own base)."""
    return (f'<g transform="translate({x} {y})">'
            f'<ellipse cx="0" cy="-2" rx="7" ry="9" fill="{A["glow"]}" opacity=".45"><animate attributeName="opacity" values=".35;.55;.4;.5;.35" dur="{2.2+k*.3}s" repeatCount="indefinite"/></ellipse>'
            f'<g><path d="M0 -10Q3.4 -4 0 0Q-3.4 -4 0 -10Z" fill="{A["flame"]}"/><path d="M0 -6Q1.4 -3 0 -1Q-1.4 -3 0 -6Z" fill="{A["flameL"]}"/>'
            f'<animateTransform attributeName="transform" type="scale" values="1 1;1.08 .92;.94 1.07;1 1" dur="{1.4+k*.2}s" repeatCount="indefinite"/></g></g>')

def altar(finish='wood'):
    cid = finish
    g = R(0, 0, 400, 300, A['wall'])
    g += f'<path d="M40 300V120a160 160 0 0 1 320 0V300Z" fill="{A["wallL"]}" opacity=".5"/>'
    g += f'<path d="M300 0H400V300H330Q320 150 300 0Z" fill="{A["wallD"]}" opacity=".5"/>'
    # plain gold rings and stars where the paintings are: no figure is drawn
    g += f'<circle cx="200" cy="96" r="78" fill="none" stroke="{A["gold"]}" stroke-width="5" opacity=".9"/><circle cx="200" cy="96" r="66" fill="none" stroke="{A["goldL"]}" stroke-width="2" opacity=".8"/>'
    g += f'<circle cx="200" cy="96" r="56" fill="{A["wallD"]}" opacity=".35"/>'
    for (x, y) in ((70, 40), (330, 36), (96, 90), (306, 100), (58, 130), (348, 150), (130, 24), (270, 22)):
        g += f'<path d="M{x} {y-4}L{x+1.2} {y-1.2}L{x+4} {y}L{x+1.2} {y+1.2}L{x} {y+4}L{x-1.2} {y+1.2}L{x-4} {y}L{x-1.2} {y-1.2}Z" fill="#FFF6D8" opacity=".9"/>'
    # floor and patterned rug
    g += R(0, 252, 400, 48, A['floor']) + f'<path d="M30 300L70 258H330L370 300Z" fill="{A["rugD"]}"/><path d="M44 300L80 262H320L356 300Z" fill="{A["rug"]}"/>'
    g += f'<path d="M86 266H314L338 296H62Z" fill="none" stroke="{A["rugG"]}" stroke-width="2"/>'
    for i in range(9):
        g += f'<circle cx="{98 + i*26}" cy="281" r="3.4" fill="{A["rugG"]}" opacity=".9"/>'
    # the altar body
    if finish == 'wood':
        g += R(80, 252, 240, 12, A['woodD']) + R(80, 250, 240, 4, A['woodL'])
        g += R(104, 166, 192, 86, A['wood']) + R(250, 166, 46, 86, A['woodD'], 'opacity=".3"')
        g += coptic_panel_wood(140, 176, 120, 70)
        g += twisted(86, 168, 20, 82, A['wood'], A['woodL'], A['woodDD'], 'tw1') + twisted(294, 168, 20, 82, A['woodD'], A['wood'], A['woodDD'], 'tw2')
    else:
        g += R(80, 252, 240, 12, A['marbleS']) + R(80, 250, 240, 4, '#FFFFFF')
        g += coptic_panel_marble(104, 166, 192, 86)
        g += twisted(86, 168, 20, 82, A['marble'], '#FFFFFF', A['vein'], 'tw3') + twisted(294, 168, 20, 82, A['marbleS'], A['marble'], A['vein'], 'tw4')
    # red velvet cover with gold embroidery and fringe
    g += f'<path d="M78 146H322L324 176H76Z" fill="{A["velvet"]}"/><path d="M270 146H322L324 176H272Z" fill="{A["velvetD"]}"/>'
    g += R(76, 168, 248, 4, A['gold']) + ''.join(f'<path d="M{78 + i*3.1:.1f} 176v6" stroke="{A["goldS"]}" stroke-width="1.4"/>' for i in range(80))
    for i in range(8):
        g += ccross(92 + i*31, 157, 3.6, A['gold'])
    # white lace cloth with three pointed drops and gold motifs
    g += f'<path d="M84 140H316L318 158L278 158L250 194L222 158H178L150 194L122 158H82Z" fill="{A["lace"]}"/>'
    g += f'<path d="M282 140H316L318 158H278L250 194L262 158Z" fill="{A["laceS"]}" opacity=".7"/>'
    for px in (150, 250):
        g += f'<path d="M{px-28} 158L{px} 194L{px+28} 158" fill="none" stroke="{A["gold"]}" stroke-width="2"/>'
        g += f'<path d="M{px-5} 170q5 -6 10 0q-5 6 -10 0z" fill="{A["gold"]}"/><path d="M{px} 194v6" stroke="{A["gold"]}" stroke-width="2"/><circle cx="{px}" cy="201" r="2.4" fill="{A["gold"]}"/>'
    g += lace_edge(82, 122, 159, 6, A['lace']) + lace_edge(178, 222, 159, 6, A['lace']) + lace_edge(278, 318, 159, 6, A['lace'])
    # on top: candlesticks, the ark under its lace canopy, the covered offering, the gold box
    for k, x in enumerate((104, 296)):
        g += R(x - 7, 136, 14, 4, A['gold']) + R(x - 1.6, 92, 3.2, 44, A['gold']) + R(x - .2, 92, 1.8, 44, A['goldS'])
        g += f'<ellipse cx="{x}" cy="112" rx="5" ry="2.4" fill="{A["gold"]}"/>' + R(x - 3, 70, 6, 22, '#FFFFFF') + R(x + 1, 70, 2, 22, '#E7E2D8') + flame(x, 70, k)
    g += R(166, 80, 68, 62, A['woodD']) + R(168, 82, 64, 58, A['wood']) + R(218, 82, 14, 58, A['woodD'], 'opacity=".35"')
    for i, wx in enumerate((174, 192, 210)):
        g += f'<path d="M{wx} 126V100a8 8 0 0 1 16 0V126Z" fill="{A["glow"]}"><animate attributeName="opacity" values=".8;1;.8" dur="{4 + i*.4}s" repeatCount="indefinite"/></path>'
    for cx in (171, 190, 208, 228):
        g += R(cx - 1.6, 86, 3.2, 52, A['woodDD'], 'opacity=".55"')
    g += f'<path d="M158 84Q200 58 242 84L248 94Q200 86 152 94Z" fill="{A["lace"]}"/><path d="M222 72Q238 78 242 84L248 94Q236 91 224 90Z" fill="{A["laceS"]}"/>'
    g += lace_edge(152, 248, 95, 15, A['lace']) + ccross(200, 62, 4, A['gold'])
    g += f'<path d="M156 142Q160 126 200 124Q240 126 244 142Z" fill="{A["lace"]}"/><path d="M216 125Q240 128 244 142H226Q228 132 216 125Z" fill="{A["laceS"]}"/>'
    g += f'<path d="M170 136q7 -5 14 0M216 136q7 -5 14 0" fill="none" stroke="{A["gold"]}" stroke-width="1.6"/>' + ccross(200, 134, 4.4, A['gold'])
    g += lace_edge(156, 244, 143, 14, A['lace'])
    g += R(258, 124, 22, 16, A['gold']) + f'<path d="M256 124L269 114L282 124Z" fill="{A["gold"]}"/>' + R(274, 124, 6, 16, A['goldS']) + ccross(269, 110, 2.4, A['gold'])
    names = {'wood': 'carved wood', 'marble': 'white marble'}
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="The altar of {names[finish]} with its red and lace covers, the ark, the covered offering and two candles">{g}</svg>'

def altar_wood(): return altar('wood')
def altar_marble(): return altar('marble')
