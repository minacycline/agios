# The holy vessels on the altar, from Mina's two photos (2026-12-04): the eight-sided wooden ark with plain gold
# panels (no figures), the gold chalice with engraved bands, the round paten on a red cloth under the dome of two
# crossed arches with a small cross on top, the spoon, the small gold box, the open book on its stand and two
# gold candlesticks. Shine sweeps gently across the gold; the candles flicker.
from gen3 import ccross
from gen14 import flame

G = dict(gold='#E6BE5E', goldL='#F8E3A4', goldS='#B98A34', goldD='#8C6420', wood='#8A4E22', woodL='#B06A34', woodD='#5E3214',
         top='#F2F0EB', topS='#DEDAD2', wall='#F1E9DA', wallS='#E2D7C3', red='#B11E2E', redD='#86141F', silver='#DDE1E7', silverS='#A9B0BA')

def P(d, f, extra=''):
    return f'<path d="{d}" fill="{f}" {extra}/>'

def chalice(cx, base):
    g = f'<ellipse cx="{cx}" cy="{base}" rx="26" ry="6" fill="{G["goldS"]}"/>'
    g += P(f'M{cx-24} {base}Q{cx-22} {base-30} {cx-6} {base-56}H{cx+6}Q{cx+22} {base-30} {cx+24} {base}Z', G['gold'])
    g += P(f'M{cx+2} {base-56}H{cx+6}Q{cx+22} {base-30} {cx+24} {base}H{cx+8}Q{cx+12} {base-30} {cx+2} {base-56}Z', G['goldS'])
    for k in range(4):
        y = base - 8 - k * 11
        g += f'<path d="M{cx-20 + k*4} {y}Q{cx} {y+3} {cx+20 - k*4} {y}" stroke="{G["goldD"]}" stroke-width="1" fill="none" opacity=".6"/>'
    g += f'<ellipse cx="{cx}" cy="{base-62}" rx="9" ry="8" fill="{G["gold"]}"/><ellipse cx="{cx-3}" cy="{base-64}" rx="3" ry="3.4" fill="{G["goldL"]}"/>'
    g += P(f'M{cx-22} {base-112}Q{cx-22} {base-74} {cx} {base-70}Q{cx+22} {base-74} {cx+22} {base-112}Z', G['gold'])
    g += P(f'M{cx+8} {base-112}H{cx+22}Q{cx+22} {base-74} {cx} {base-70}Q{cx+12} {base-80} {cx+8} {base-112}Z', G['goldS'])
    g += f'<rect x="{cx-22}" y="{base-98}" width="44" height="8" fill="{G["goldS"]}" opacity=".7"/>'
    for k in range(6):
        g += f'<circle cx="{cx-17 + k*6.8:.1f}" cy="{base-94}" r="2" fill="{G["goldL"]}" opacity=".8"/>'
    g += f'<ellipse cx="{cx}" cy="{base-112}" rx="22" ry="5" fill="{G["goldD"]}"/><ellipse cx="{cx}" cy="{base-113}" rx="19" ry="3.6" fill="{G["goldS"]}"/>'
    g += P(f'M{cx-16} {base-108}Q{cx-17} {base-86} {cx-10} {base-80}', 'none', f'stroke="{G["goldL"]}" stroke-width="3" stroke-linecap="round" opacity=".8"')
    return g

def paten_with_dome(cx, cy):
    g = f'<path d="M{cx-74} {cy+6}L{cx-60} {cy-20}H{cx+60}L{cx+74} {cy+6}Z" fill="{G["red"]}"/><path d="M{cx+20} {cy-20}H{cx+60}L{cx+74} {cy+6}H{cx+30}Z" fill="{G["redD"]}"/>'
    g += f'<ellipse cx="{cx}" cy="{cy}" rx="52" ry="14" fill="{G["goldD"]}"/><ellipse cx="{cx}" cy="{cy-3}" rx="52" ry="13" fill="{G["gold"]}"/>'
    g += f'<ellipse cx="{cx}" cy="{cy-3}" rx="42" ry="9" fill="{G["goldS"]}"/><ellipse cx="{cx-12}" cy="{cy-6}" rx="16" ry="2.6" fill="{G["goldL"]}" opacity=".7"/>'
    # the dome: two crossed arches, the front one drawn as a band, a small cross on top
    g += f'<path d="M{cx-44} {cy-4}Q{cx-40} {cy-70} {cx} {cy-72}Q{cx+40} {cy-70} {cx+44} {cy-4}" fill="none" stroke="{G["goldS"]}" stroke-width="5"/>'
    g += f'<path d="M{cx-8} {cy+8}Q{cx-10} {cy-60} {cx} {cy-72}Q{cx+10} {cy-60} {cx+8} {cy+8}" fill="none" stroke="{G["gold"]}" stroke-width="7"/>'
    g += f'<path d="M{cx-2} {cy-40}v-20" stroke="{G["goldL"]}" stroke-width="2" stroke-linecap="round"/>'
    g += ccross(cx, cy - 82, 7, G['gold'])
    return g

def ark(cx, base):
    """Eight-sided wooden ark: three faces seen, plain gold arched panels, inlaid edges, a lid with a little knob."""
    g = P(f'M{cx-52} {base}V{base-74}L{cx-30} {base-84}H{cx+30}L{cx+52} {base-74}V{base}Z', G['wood'])
    g += P(f'M{cx+30} {base-84}L{cx+52} {base-74}V{base}H{cx+30}Z', G['woodD'])
    g += P(f'M{cx-52} {base-74}L{cx-30} {base-84}V{base}H{cx-52}Z', G['woodL'])
    for x0, w in ((cx - 48, 16), (cx - 22, 44), (cx + 34, 16)):
        r = w / 2
        g += f'<path d="M{x0} {base-10}V{base-58+r}a{r} {r} 0 0 1 {w} 0V{base-10}Z" fill="{G["gold"]}"/><path d="M{x0+2.4} {base-12}V{base-58+r}a{r-2.4} {r-2.4} 0 0 1 {w-4.8} 0V{base-12}Z" fill="{G["goldL"]}"/>'
    for x in (cx - 30, cx + 30):
        g += f'<rect x="{x-2}" y="{base-84}" width="4" height="84" fill="{G["gold"]}" opacity=".8"/>'
    g += P(f'M{cx-56} {base-74}L{cx-32} {base-88}H{cx+32}L{cx+56} {base-74}L{cx+50} {base-70}H{cx-50}Z', G['woodD'])
    g += P(f'M{cx-20} {base-88}L{cx-14} {base-98}H{cx+14}L{cx+20} {base-88}Z', G['wood']) + f'<rect x="{cx-10}" y="{base-104}" width="20" height="6" fill="{G["gold"]}"/>'
    for k in range(9):
        g += f'<rect x="{cx-48 + k*12}" y="{base-6}" width="6" height="4" fill="{G["gold"]}" opacity=".7"/>'
    return g

def book_stand(cx, base):
    g = f'<ellipse cx="{cx}" cy="{base}" rx="26" ry="6" fill="{G["woodD"]}"/><ellipse cx="{cx}" cy="{base-3}" rx="22" ry="4.6" fill="{G["wood"]}"/>'
    g += f'<rect x="{cx-3}" y="{base-48}" width="6" height="46" fill="{G["wood"]}"/><ellipse cx="{cx}" cy="{base-26}" rx="6" ry="4" fill="{G["woodL"]}"/>'
    g += P(f'M{cx-40} {base-60}L{cx+40} {base-74}L{cx+44} {base-52}L{cx-36} {base-38}Z', G['woodD'])
    g += P(f'M{cx-36} {base-62}Q{cx-18} {base-72} {cx+2} {base-66}L{cx+4} {base-46}Q{cx-16} {base-52} {cx-34} {base-44}Z', '#FFFDF6')
    g += P(f'M{cx+2} {base-66}Q{cx+20} {base-80} {cx+38} {base-74}L{cx+40} {base-56}Q{cx+22} {base-60} {cx+4} {base-46}Z', '#F1ECDF')
    for k in range(4):
        g += f'<path d="M{cx-30} {base-60 + k*4}L{cx-4} {base-63 + k*4}M{cx+8} {base-66 + k*4}L{cx+34} {base-71 + k*4}" stroke="#B8AD98" stroke-width="1"/>'
    return g

def candlestick(cx, base, k):
    g = f'<ellipse cx="{cx}" cy="{base}" rx="18" ry="5" fill="{G["goldS"]}"/><path d="M{cx-16} {base}Q{cx-6} {base-8} {cx-4} {base-30}H{cx+4}Q{cx+6} {base-8} {cx+16} {base}Z" fill="{G["gold"]}"/>'
    g += f'<ellipse cx="{cx}" cy="{base-34}" rx="10" ry="4" fill="{G["gold"]}"/><rect x="{cx-6}" y="{base-92}" width="12" height="58" fill="#FFFFFF"/><rect x="{cx+2}" y="{base-92}" width="4" height="58" fill="#E7E2D8"/>'
    return g + flame(cx, base - 92, k)

def vessels():
    g = f'<rect width="400" height="300" fill="{G["wall"]}"/><rect y="0" width="400" height="20" fill="{G["wallS"]}"/>'
    g += f'<path d="M0 150H400V300H0Z" fill="{G["top"]}"/><path d="M0 150H400V158H0Z" fill="{G["topS"]}"/>'
    g += candlestick(92, 168, 0) + candlestick(320, 168, 1)
    g += book_stand(56, 214) + ark(204, 186)
    g += paten_with_dome(196, 262)
    g += chalice(292, 238)
    # the spoon and the small gold box with its lid open
    g += f'<path d="M224 282L288 272" stroke="{G["gold"]}" stroke-width="3.4" stroke-linecap="round"/><ellipse cx="292" cy="271" rx="7" ry="4" fill="{G["gold"]}" transform="rotate(-9 292 271)"/>' + ccross(222, 283, 3, G['gold'])
    g += f'<rect x="336" y="232" width="44" height="26" rx="4" fill="{G["gold"]}"/><rect x="366" y="232" width="14" height="26" fill="{G["goldS"]}"/><ellipse cx="358" cy="232" rx="22" ry="5" fill="#F7EFD8"/>'
    g += f'<path d="M340 230Q344 204 372 202Q384 204 382 226Z" fill="{G["gold"]}"/><path d="M370 203Q384 206 382 226L376 226Q378 210 370 203Z" fill="{G["goldS"]}"/>'
    # a slow shine passing across the gold
    g += ('<defs><linearGradient id="shine19" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
          '<stop offset=".5" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
          '<rect x="-80" y="120" width="60" height="180" fill="url(#shine19)" transform="skewX(-20)">'
          '<animate attributeName="x" values="-80;-80;480" keyTimes="0;.6;1" dur="7s" repeatCount="indefinite"/></rect>')
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="On the altar: the ark, the gold chalice, the paten under its dome, the spoon, the gold box, the book and two candles">{g}</svg>'
