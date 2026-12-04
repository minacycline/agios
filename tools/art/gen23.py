# App scenes that were missing (2026-12-04): a deacon reading at the stand, the deacon's "Amen, amen, amen, I believe"
# (he holds the cross, the lit candle and the red veil before his face: in Mina's photo this is the DEACON, not the
# priest, so the earlier priest drawing was wrong), and Kiro with the cymbals in a wide scene with Demi.
import re
from gen9 import S, P
from gen10 import K, kid_head, kiro_body, arm, kiro_cymbals, demi_v
from gen11 import bg
from gen14 import flame
from gen16 import reader, kid_grip

def _inner(svg):
    s = svg[svg.index('>') + 1: svg.rindex('</svg>')]
    s = re.sub(r'^<rect width="300" height="400"[^>]*/>', '', s)
    return re.sub(r'^<path d="M40 400V170[^>]*/>', '', s)

def W(g, label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="{label}">{g}</svg>'

def reading():
    g = bg() + '<ellipse cx="200" cy="292" rx="120" ry="8" fill="#000" opacity=".08"/>'
    g += f'<g transform="translate({200 - 150*.7:.1f} 28) scale(.7)">{reader()}</g>'
    return W(g, 'A deacon reads from the book at the wooden stand')

def cymbals():
    g = bg() + '<ellipse cx="200" cy="290" rx="150" ry="8" fill="#000" opacity=".08"/>'
    g += f'<g transform="translate(40 76) scale(.54)">{_inner(demi_v())}</g>'
    g += f'<g transform="translate(140 40) scale(.64)">{_inner(kiro_cymbals())}</g>'
    return W(g, 'Kiro the deacon plays the cymbals while Demi sings')

def amen_deacon():
    a = kiro_body() + kid_head()
    for s in (-1, 1):
        a += arm([(150 + 28*s, 162), (150 + 54*s, 196), (150 + 44*s, 128)], S['robe'] if s < 0 else S['robeS'], S['robeS'] if s < 0 else '#C9C4BA', 20)
    a += '<rect x="104" y="40" width="4" height="84" fill="#6E3A16"/><g transform="translate(106 38)">' + ''.join(
        f'<g transform="rotate({r})"><rect x="-2.4" y="-13" width="4.8" height="13" fill="#7A4218"/><circle cx="0" cy="-15" r="3.6" fill="#7A4218"/></g>' for r in (0, 90, 180, 270)) + '</g>'
    a += '<rect x="192.4" y="34" width="3.2" height="90" fill="#FFFFFF"/><rect x="194" y="34" width="1.4" height="90" fill="#E7E2D8"/>' + flame(194, 34, 1)
    veil = P('M108 108H192L150 180Z', '#B1182A') + P('M150 108H192L150 180Z', '#8E1222')
    for k in range(16):
        t = k / 15
        for x0 in (108, 192):
            x, y = x0 + (150 - x0) * t, 108 + 72 * t
            veil += f'<path d="M{x:.1f} {y:.1f}l{-4 if x0 < 150 else 4} 5" stroke="#E3BC62" stroke-width="2.2" stroke-linecap="round"/>'
    veil += '<path d="M108 108L150 180L192 108" fill="none" stroke="#E3BC62" stroke-width="3"/><rect x="108" y="106" width="84" height="5" fill="#E3BC62"/>'
    veil += '<g transform="translate(150 134)">' + ''.join(f'<g transform="rotate({r})"><path d="M-3 -4L-6 -14L0 -19L6 -14L3 -4Z" fill="#E3BC62"/></g>' for r in (0, 90, 180, 270)) + '<circle r="4" fill="#E3BC62"/></g>'
    a += f'<g>{veil}<animateTransform attributeName="transform" type="rotate" values="0 150 108;1.2 150 108;0 150 108;-1.2 150 108;0 150 108" dur="6s" repeatCount="indefinite"/></g>'
    a += f'<g transform="translate(106 118)">{kid_grip(.5)}</g><g transform="translate(194 118)">{kid_grip(.5, flip=True)}</g>'
    a += ''.join(f'<circle cx="150" cy="134" r="18" fill="#FFF1C2" opacity="0"><animate attributeName="opacity" values="0;.7;0;0" keyTimes="0;.08;.2;1" dur="6s" begin="{i*.9:.1f}s" repeatCount="indefinite"/></circle>' for i in range(3))
    g = bg() + '<ellipse cx="200" cy="292" rx="90" ry="8" fill="#000" opacity=".08"/>' + f'<g transform="translate({200 - 150*.7:.1f} 26) scale(.7)">{a}</g>'
    return W(g, 'The deacon holds the cross, the candle and the red veil and says Amen, amen, amen, I believe')
