# The Sermon (Mina's photo, 2026-12-04): Abouna at the pulpit in white and gold vestments, holding a small cross up
# in one hand as he speaks, the other hand on the pulpit. The pulpit has a burgundy drape with a large gold Coptic
# cross and a gold fringe; glass candle lamps stand on both front corners.
from gen9 import S, body, cloth, face, crown
from gen10 import arm
from gen11 import bg
from gen14 import flame
from gen15 import big_cross
import hands

def sermon():
    T = 'dur="3.2s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"'
    talk = ('<ellipse cx="150" cy="115.6" rx="3.6" ry=".4" fill="#5A2620"><animate attributeName="ry" '
            'values=".4;2.4;.6;2;.4;1.6;.4;.4" dur="2.2s" repeatCount="indefinite"/></ellipse>')
    a = body() + f'<g>{cloth()}{face()}{talk}{crown()}<animateTransform attributeName="transform" type="rotate" values="-2 150 130;3 150 130;-2 150 130" {T}/></g>'
    # right hand (viewer's left) raised, holding a small dark cross; it rises and falls a little as he speaks
    from limbs import limb
    up = [((116, 170), (82, 222), (92, 160)), ((116, 170), (80, 216), (88, 148)), ((116, 170), (82, 222), (92, 160))]
    cross = ('<rect x="-2.4" y="-62" width="4.8" height="44" fill="#3B2A22"/><g transform="translate(0 -66)">'
             + ''.join(f'<g transform="rotate({r})"><rect x="-2.6" y="-15" width="5.2" height="15" fill="#3B2A22"/><circle cx="0" cy="-16" r="3.4" fill="#3B2A22"/></g>' for r in (0, 90, 180, 270))
             + '<circle r="3" fill="#C9973A"/></g>')
    a += limb(up, 'fist', -1, T, 24, extra=cross)
    # left hand (viewer's right) rests on the pulpit, fingers down over its edge
    a += limb([((184, 170), (212, 226), (194, 250))], "open", 1, None, 24)
    g = bg(stands=())
    g += f'<g transform="translate(95 34) scale(.7)">{a}</g>'
    # the pulpit: top board, burgundy drape with a gold Coptic cross and a pointed gold fringe
    g += '<path d="M112 214H288V226H112Z" fill="#6E3A16"/><path d="M112 214H288V217H112Z" fill="#9A5A2A"/>'
    g += '<path d="M118 226H282V276L200 300L118 276Z" fill="#7E1424"/><path d="M240 226H282V276L240 288Z" fill="#650F1C"/>'
    g += '<path d="M124 230H276V272L200 294L124 272Z" fill="none" stroke="#E3BC62" stroke-width="2"/>'
    g += big_cross(200, 256, .52, '#E3BC62', '#B98A34')
    g += ''.join(f'<path d="M{118 + k*4.1:.1f} {276 + (k*4.1 if k*4.1 < 82 else 164 - k*4.1)*24/82:.1f}v7" stroke="#E3BC62" stroke-width="1.8"/>' for k in range(41))
    # glass candle lamps on the front corners
    for k, x in enumerate((122, 278)):
        g += (f'<rect x="{x-9}" y="190" width="18" height="24" rx="3" fill="#FFFFFF" opacity=".35"/><rect x="{x-10}" y="206" width="20" height="8" fill="#D6A63E"/>'
              f'<rect x="{x-3}" y="196" width="6" height="10" fill="#FFFDF4"/>' + flame(x, 196, k))
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna gives the sermon at the pulpit, holding up a small cross">{g}</svg>'
