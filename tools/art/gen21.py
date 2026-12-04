# Abouna seen from behind, standing at the altar (Mina's photo, 2026-12-04): the gold embroidered crown, the white
# cloth falling from it down his back, a gold embroidered back panel over his shoulders with a large cross, the white
# tonia, and the altar with its cloth and candle stands beyond him. The wall painting is a plain gold ring only.
from gen3 import ccross
from gen9 import S, P
from gen14 import flame

GD, GDS, GDL = '#D6A63E', '#B0832A', '#F0CF7A'

def back_scene():
    g = f'<rect width="400" height="300" fill="#EFE7D8"/><path d="M80 300V130a120 120 0 0 1 240 0V300Z" fill="#E4D9C4"/>'
    # no ring behind his head: it would look like a halo on the priest (Mina's rule)
    # candle stands on both sides of the altar
    for k, x in enumerate((96, 304)):
        g += (f'<path d="M{x-12} 300L{x} 288L{x+12} 300Z" fill="{GDS}"/><rect x="{x-1.6}" y="120" width="3.2" height="170" fill="{GD}"/>'
              f'<path d="M{x-8} 120h16l-3 -4h-10z" fill="{GD}"/><rect x="{x-3.6}" y="90" width="7.2" height="28" fill="#FFFFFF"/>' + flame(x, 90, k))
    # the altar beyond him: white cloth with gold edge
    g += '<path d="M70 214H330V300H70Z" fill="#F7F3EA"/><path d="M70 214H330V222H70Z" fill="#E3BC62"/>'
    for i in range(6):
        x = 92 + i * 43
        g += f'<path d="M{x-20} 222L{x} 244L{x+20} 222" fill="none" stroke="#E3BC62" stroke-width="1.6"/>'
    # Abouna from behind
    a = '<ellipse cx="200" cy="300" rx="80" ry="6" fill="#000" opacity=".1"/>'
    a += P('M150 150Q200 136 250 150Q268 160 270 190L282 300H118L130 190Q132 160 150 150Z', S['robe'])
    a += P('M226 144Q262 154 270 190L282 300H246Q256 220 226 144Z', S['robeS'])
    # sleeves hang at his sides, hands forward (hidden in front of him)
    a += P('M134 168Q116 200 120 250L140 252Q138 210 150 180Z', S['robeS']) + P('M266 168Q284 200 280 250L260 252Q262 210 250 180Z', S['robeS'])
    # back panel from Mina's photo: white with gold braid borders and gold scrolls, two round dark-blue medallions
    # with a gold flower, and a gold fringe along the bottom
    a += P('M156 150H244V226H156Z', GDS) + P('M159 150H241V223H159Z', GD) + P('M165 154H235V219H165Z', '#FBF9F4')
    a += P('M196 154H204V219H196Z', GD) + ''.join(f'<path d="M198 {158 + k*8}l2 4l2 -4" fill="none" stroke="{GDL}" stroke-width="1"/>' for k in range(8))
    for cx in (180, 220):
        a += f'<circle cx="{cx}" cy="190" r="12" fill="{GD}"/><circle cx="{cx}" cy="190" r="10" fill="#1F2A5A"/>'
        a += f'<g transform="translate({cx} 190)">' + ''.join(f'<ellipse cx="0" cy="-5" rx="2.4" ry="4.6" fill="none" stroke="#9CC3E6" stroke-width="1.1" transform="rotate({r})"/>' for r in range(0, 360, 45)) + f'<circle r="2" fill="{GDL}"/></g>'
        a += f'<path d="M{cx-8} 168q8 -8 16 0M{cx-8} 212q8 8 16 0" fill="none" stroke="{GD}" stroke-width="1.8"/>'
    a += ''.join(f'<path d="M{157 + k*2.6:.1f} 226v14" stroke="{GD}" stroke-width="1.8"/>' for k in range(34))
    # the white cloth falling from the crown down his back
    a += P('M180 110Q174 140 178 166L222 166Q226 140 220 110Z', '#FFFFFF') + P('M206 110Q226 140 222 166H210Q214 140 206 110Z', '#E7E2D8')
    a += f'<path d="M178 166Q200 172 222 166" fill="none" stroke="{GD}" stroke-width="2"/>'
    # back of the head and the gold embroidered crown
    a += P('M178 112Q176 92 200 90Q224 92 222 112Z', '#2E2926')
    a += P('M174 98Q172 56 200 50Q228 56 226 98Z', '#FBF9F4') + P('M208 52Q228 58 226 98H212Q216 70 208 52Z', '#E9E4DA')
    a += f'<g transform="translate(200 72)">' + ''.join(f'<ellipse cx="0" cy="-6" rx="3" ry="6" fill="none" stroke="{GD}" stroke-width="1.6" transform="rotate({r})"/>' for r in range(0, 360, 45)) + f'<circle r="2.4" fill="{GD}"/></g>'
    a += f'<path d="M172 92Q200 86 228 92V102Q200 96 172 102Z" fill="{GD}"/><path d="M173 97Q200 91 227 97" fill="none" stroke="{GDL}" stroke-width="1.2" stroke-dasharray="3 2"/>'
    g += f'<g>{a}<animateTransform attributeName="transform" type="translate" values="0 0;0 -1.4;0 0" dur="5s" repeatCount="indefinite"/></g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna seen from behind at the altar, with the gold crown, the white cloth down his back and the gold back panel with a cross">{g}</svg>'
