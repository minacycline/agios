# The end of the Liturgy, when the deacon says "Amen, amen, amen" (Mina's photo, 2026-12-04): Abouna holds up the
# red triangular veil with the gold cross and gold fringe before his face, a hand cross in one hand and a thin lit
# candle in the other. Three soft gold pulses mark the three Amens.
from gen3 import ccross
from gen9 import S, P, body, cloth, face, crown
from gen10 import arm
from gen11 import bg
from gen14 import flame
import hands

def amen():
    a = body() + f'<g>{cloth()}{face()}{crown()}</g>'
    # the red veil, its top edge held between the two hands, the point hanging down, gold fringe on the slanted sides
    veil = P('M104 100H196L150 176Z', '#B1182A') + P('M150 100H196L150 176Z', '#8E1222')
    for k in range(18):
        t = k / 17
        for x0, x1 in ((104, 150), (196, 150)):
            x, y = x0 + (x1 - x0) * t, 100 + 76 * t
            dx = -4 if x0 < 150 else 4
            veil += f'<path d="M{x:.1f} {y:.1f}l{dx} 5" stroke="#E3BC62" stroke-width="2.4" stroke-linecap="round"/>'
    veil += '<path d="M104 100L150 176L196 100" fill="none" stroke="#E3BC62" stroke-width="3"/><rect x="104" y="98" width="92" height="5" fill="#E3BC62"/>'
    veil += f'<g transform="translate(150 128)">' + ''.join(
        f'<g transform="rotate({r})"><path d="M-3 -4L-6 -15L0 -20L6 -15L3 -4Z" fill="#E3BC62"/><circle cx="0" cy="-22" r="2" fill="#E3BC62"/></g>' for r in (0, 90, 180, 270)) + '<circle r="4" fill="#E3BC62"/></g>'
    a += f'<g>{veil}<animateTransform attributeName="transform" type="rotate" values="0 150 100;1.2 150 100;0 150 100;-1.2 150 100;0 150 100" dur="6s" repeatCount="indefinite"/></g>'
    # arms come up from the elbows; each fist holds a corner of the veil and an upright handle: the wooden hand cross
    # on the left, the thin candle on the right (handles drawn in the fist's own frame, straight up)
    from limbs import limb
    hc = ('<rect x="-2.5" y="-70" width="5" height="52" fill="#6E3A16"/><rect x="0" y="-70" width="2" height="52" fill="#4E2810"/>'
          '<g transform="translate(0 -74)">' + ''.join(f'<g transform="rotate({r})"><rect x="-2.6" y="-14" width="5.2" height="14" fill="#7A4218"/><circle cx="0" cy="-16" r="4" fill="#7A4218"/></g>' for r in (0, 90, 180, 270)) + '</g>')
    cd = ('<rect x="-1.7" y="-96" width="3.4" height="78" fill="#FFFFFF"/><rect x="0" y="-96" width="1.4" height="78" fill="#E7E2D8"/>' + flame(0, -96, 1))
    a += limb([((116, 170), (94, 206), (104, 120))], 'fist', -1, None, 24, extra=hc)
    a += limb([((184, 170), (206, 206), (196, 120))], 'fist', 1, None, 24, extra=cd)
    # three Amens: three soft gold pulses
    # three Amens: the gold cross on the veil glows softly three times (no rings around his head: they looked like
    # a halo, which we never draw on the priest)
    glow = ''.join(f'<circle cx="150" cy="128" r="20" fill="#FFF1C2" opacity="0"><animate attributeName="opacity" values="0;.7;0;0" keyTimes="0;.08;.2;1" dur="6s" begin="{i*.9:.1f}s" repeatCount="indefinite"/></circle>' for i in range(3))
    pulses = ''
    a = a.replace('<g>' + 'VEILMARK', '')
    g = bg() + f'<g transform="translate(95 46) scale(.7)">{a}{glow}</g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna holds up the red veil with the gold cross, a hand cross and a candle, while the deacon says Amen, amen, amen">{g}</svg>'
