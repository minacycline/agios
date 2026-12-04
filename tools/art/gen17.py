# Near the end, before the water sprinkling (Mina, 2026-12-04): Abouna lifts the gold paten and holds it on his head with
# both hands, saying that what just happened is above our understanding. From his photo: wide white sleeves with an
# embroidered border falling back, a dark inner sleeve at the wrist, open hands under the rim of the paten.
from gen9 import S, P, body, cloth, face, crown
from gen10 import arm
from gen11 import bg
import hands

def altar_front():
    """The altar in front of Abouna (his photo): white cloth with lace drops and gold fringe, and the ark beside him
    under its white veil with a gold fringe."""
    from gen3 import ccross
    g = '<path d="M40 222H360V300H40Z" fill="#F7F4EE"/><path d="M280 222H360V300H280Z" fill="#E6E0D4"/>'
    g += '<path d="M40 222H360V232H40Z" fill="#B11E2E"/>'
    for i in range(5):
        x = 72 + i * 64
        g += f'<path d="M{x-30} 232L{x} 262L{x+30} 232Z" fill="#FFFFFF"/><path d="M{x-30} 232L{x} 262L{x+30} 232" fill="none" stroke="#E3BC62" stroke-width="2"/>'
        g += ''.join(f'<path d="M{x-30 + k*4} {232 + k*4}v5M{x+30 - k*4} {232 + k*4}v5" stroke="#E3BC62" stroke-width="1.4"/>' for k in range(8))
    g += ccross(200, 282, 10, '#E3BC62')
    # the veiled ark on the right of the altar
    g += '<path d="M268 222V170Q300 150 332 170V222Z" fill="#FFFFFF"/><path d="M304 158Q324 162 332 170V222H306Z" fill="#E9E4DA"/>'
    g += '<path d="M262 176Q300 160 338 176L340 196Q300 184 260 196Z" fill="#F6F2EA"/>'
    g += ''.join(f'<path d="M{262 + k*3.1:.1f} {196 - abs(k - 12.5)*.9:.1f}v12" stroke="#E3BC62" stroke-width="1.6"/>' for k in range(26))
    return g

def raise_paten():
    kt = '0;.22;.42;.72;.9;1'
    T = f'dur="9s" repeatCount="indefinite" calcMode="spline" keyTimes="{kt}" keySplines="' + ';'.join(['.45 0 .25 1'] * 5) + '"'
    up = [0, 0, 1, 1, 0, 0]                                     # 0 = hands at the chest, 1 = paten above his head
    def pts(s, u):
        sh = (150 + 34*s, 170)
        el = (150 + 64*s, 250) if not u else (150 + 86*s, 120)
        wr = (150 + 38*s, 232) if not u else (150 + 40*s, 58)
        return [sh, el, wr]
    a = f'{body()}'
    a += f'<g>{cloth()}{face()}{crown()}<animateTransform attributeName="transform" type="rotate" values="{";".join("-3 150 130" if u else "2 150 130" for u in up)}" {T}/></g>'
    # soft light above, while the paten is raised
    a += (f'<g opacity="0"><circle cx="150" cy="-30" r="70" fill="#FFF1C2" opacity=".6"/>'
          + ''.join(f'<path d="M150 -30L{150 + 110*c:.0f} {-30 + 110*d:.0f}" stroke="#F6E1A6" stroke-width="5" opacity=".5"/>' for c, d in ((-1, -.2), (-.7, -.7), (0, -1), (.7, -.7), (1, -.2)))
          + f'<animate attributeName="opacity" values="{";".join(".9" if u else "0" for u in up)}" {T}/></g>')
    from limbs import limb
    for s in (-1, 1):
        a += limb([pts(s, u) for u in up], 'open', s, T, 24)
    # the silver paten rides on the fingertips; at rest it is held at the chest
    pat = ('<ellipse cx="0" cy="4" rx="40" ry="10" fill="#8C6420"/><path d="M-40 0Q0 22 40 0L36 6Q0 26 -36 6Z" fill="#B98A34"/>'
           '<ellipse cx="0" cy="0" rx="40" ry="9" fill="#E6BE5E"/><ellipse cx="0" cy="0" rx="32" ry="6.4" fill="#D2A646"/>'
           '<ellipse cx="-12" cy="-2" rx="12" ry="2.4" fill="#FFFFFF" opacity=".6"/><circle cx="0" cy="10" r="3" fill="#F8E3A4"/>')
    a += f'<g>{pat}<animateTransform attributeName="transform" type="translate" values="{";".join("150 14" if u else "150 196" for u in up)}" {T}/></g>'
    g = bg()
    g += f'<g transform="translate(95 46) scale(.7)">{a}</g>' + altar_front()
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna lifts the gold paten and holds it on his head with both hands">{g}</svg>'
