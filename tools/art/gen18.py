# The end of the Liturgy (Mina, 2026-12-04): after lifting the paten, water is poured into Abouna's hands and he
# throws it back over his head; then he goes out to the people and sprinkles water on them.
import math
from gen9 import S, body, cloth, face, crown
from gen10 import K, arm, kid_head
from gen11 import bg, mom_head
import hands

def _spline(n):
    return ';'.join(['.45 0 .25 1'] * n)

def water_hands():
    kt = '0;.08;.4;.52;.6;.74;1'
    T = f'dur="9s" repeatCount="indefinite" calcMode="spline" keyTimes="{kt}" keySplines="{_spline(6)}"'
    up = [0, 0, 0, 1, 1, 0, 0]
    def pts(s, u):
        return [(150 + 34*s, 170), (150 + 62*s, 262) if not u else (150 + 86*s, 112), (150 + 34*s, 226) if not u else (150 + 40*s, 40)]
    a = body() + f'<g>{cloth()}{face()}{crown()}<animateTransform attributeName="transform" type="rotate" values="{";".join("-3 150 130" if u else "3 150 130" for u in up)}" {T}/></g>'
    from limbs import limb
    for s in (-1, 1):
        a += limb([pts(s, u) for u in up], 'open', s, T, 24)          # hands cupped together in front, fingers up
    # the water in his cupped hands while they are low
    a += f'<ellipse cx="150" cy="204" rx="11" ry="4" fill="#BFE3F5" opacity="0"><animate attributeName="opacity" values="0;0;.95;0;0;0;0" keyTimes="{kt}" dur="9s" repeatCount="indefinite"/></ellipse>'
    # a gold jug comes in from the right and pours, held by a deacon's hand
    jug = ('<path d="M-14 -20Q-18 4 -10 18H10Q18 4 14 -20Z" fill="#E3BC62"/><path d="M4 -20H14Q18 4 10 18H4Z" fill="#B98A34"/>'
           '<path d="M-14 -16Q-30 -24 -34 -34L-28 -34Q-24 -26 -12 -22Z" fill="#E3BC62"/><path d="M14 -10Q28 -8 24 8L18 6Q22 -4 14 -4Z" fill="#B98A34"/>'
           '<rect x="-16" y="-24" width="32" height="5" rx="2" fill="#F6E1A6"/>')
    jt = 'keyTimes="0;.08;.36;.44;1" dur="9s" repeatCount="indefinite"'
    a += (f'<g><g><g>{jug}<animateTransform attributeName="transform" type="rotate" values="0;-38;-38;0;0" {jt}/></g>'
          f'<g transform="translate(30 0) scale(.6)">{hands.grip().replace(S["skin"], K["skin"]).replace(S["skinS"], K["skinS"])}</g></g>'
          f'<animateTransform attributeName="transform" type="translate" values="470 300;224 196;224 196;470 300;470 300" {jt}/></g>')
    a += (f'<path d="M188 188Q170 196 158 210" stroke="#BFE3F5" stroke-width="4" fill="none" stroke-linecap="round" stroke-dasharray="6 5" opacity="0">'
          f'<animate attributeName="stroke-dashoffset" values="0;-44" dur=".6s" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values="0;0;.9;.9;0;0" keyTimes="0;.1;.12;.34;.36;1" dur="9s" repeatCount="indefinite"/></path>')
    # when he throws it back, drops fly up over his head
    for i in range(12):
        ang = math.radians(-150 + i * 10)
        dx, dy = 70 * math.cos(ang), 70 * math.sin(ang) - 40
        a += (f'<circle cx="150" cy="0" r="{2 + i % 3}" fill="#BFE3F5" opacity="0">'
              f'<animate attributeName="cx" values="150;150;{150+dx:.0f}" keyTimes="0;.5;.66" dur="9s" repeatCount="indefinite"/>'
              f'<animate attributeName="cy" values="0;0;{dy:.0f}" keyTimes="0;.5;.66" dur="9s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;.5;.53;.68;1" dur="9s" repeatCount="indefinite"/></circle>')
    from gen17 import altar_front
    g = bg() + f'<g transform="translate(95 46) scale(.7)">{a}</g>' + altar_front()
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Water is poured into Abouna\'s hands and he throws it back over his head">{g}</svg>'

def sprinkle():
    """Abouna walks out among the people and sprinkles water on them; they smile and close their eyes."""
    T = 'dur="2.4s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.35;.5;1" keySplines=".5 0 .5 1;.2 0 .4 1;.4 0 .4 1"'
    g = bg(stands=())
    g += '<path d="M0 300V250H400V300Z" fill="#B3202C"/><path d="M0 250H400V254H0Z" fill="#8A1620"/>'
    # rows of people on the right, behind their pew backs
    rows = ((236, 214, .3), (276, 236, .32), (316, 258, .34))
    for r, (x0, y0, sc) in enumerate(rows):
        for k in range(3):
            x = x0 + k * 46 - r * 10
            head = mom_head() if (k + r) % 3 == 1 else kid_head(girl=(k + r) % 3 == 2)
            body_c = ('#8FA3C0', '#E3B654', '#C9707E')[(k + r) % 3]
            g += (f'<g transform="translate({x - 150*sc:.1f} {y0 - 90*sc:.1f}) scale({sc})">'
                  f'<path d="M106 176Q150 160 194 176L206 300H94Z" fill="{body_c}"/>{head}</g>')
        g += f'<rect x="{x0 - 30 - r*10}" y="{y0 + 30}" width="180" height="12" fill="#9A6229"/><rect x="{x0 - 30 - r*10}" y="{y0 + 30}" width="180" height="4" fill="#C98B4B"/>'
    # Abouna on the left, his right arm sweeping toward the people
    a = body() + f'<g>{cloth()}{face()}{crown()}<animateTransform attributeName="transform" type="rotate" values="0 150 130;-4 150 130;-4 150 130;0 150 130" {T}/></g>'
    from limbs import limb
    a += limb([((116, 170), (100, 236), (116, 266))], 'open', -1, None, 24)
    sw = [((184, 170), (220, 214), (236, 246)), ((184, 170), (240, 150), (282, 112)), ((184, 170), (244, 130), (296, 92)), ((184, 170), (220, 214), (236, 246))]
    a += limb(sw, 'open', 1, T, 24)
    g += f'<g transform="translate(8 40) scale(.62)">{a}</g>'
    # the drops fly in an arc onto the people on each swing
    for i in range(14):
        tx, ty = 230 + (i * 37) % 160, 160 + (i * 23) % 70
        sx, sy = 8 + 296*.62, 40 + 92*.62
        mx, my = (sx + tx) / 2, min(sy, ty) - 40
        b = f'dur="2.4s" begin="{(i % 4) * .05:.2f}s" repeatCount="indefinite"'
        g += (f'<circle r="{1.8 + i % 2}" fill="#9FD3EE" opacity="0"><animateMotion path="M{sx:.0f} {sy:.0f}Q{mx:.0f} {my:.0f} {tx} {ty}" keyPoints="0;0;1;1" keyTimes="0;.4;.85;1" calcMode="linear" {b}/>'
              f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.4;.45;.85;1" {b}/></circle>')
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna sprinkles water on the people in the church">{g}</svg>'
