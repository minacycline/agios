# The Gospel reading (Mina, 2026-12-04): a deacon in the middle reads from the open Gospel book, and two deacons
# stand on both sides holding tall candles. New smooth style; arms are single strokes and every hand sits on its arm.
from gen3 import ccross
from gen9 import S
from gen10 import K, kid_head, kid_head_profile, kiro_body, arm
from gen11 import bg
from gen14 import flame
import hands

def kid_grip(sc, rot=0, flip=False):
    g = hands.grip().replace(S['skin'], K['skin']).replace(S['skinS'], K['skinS']).replace(S['skinD'], K['skinD'])
    return f'<g transform="rotate({rot}) scale({-sc if flip else sc} {sc})">{g}</g>'

def lectern():
    """The wooden Gospel stand from Mina's photo: two turned posts with round knobs, a slanted top, and a white cloth
    with red embroidered circles and crosses hanging down the front."""
    W, WL, WD = '#9A5A2A', '#B9773E', '#6E3A16'
    g = f'<rect x="96" y="226" width="108" height="180" fill="{W}"/><rect x="176" y="226" width="28" height="180" fill="{WD}" opacity=".45"/>'
    for x in (88, 204):
        g += (f'<rect x="{x}" y="208" width="10" height="200" fill="{W}"/><rect x="{x+6}" y="208" width="4" height="200" fill="{WD}" opacity=".5"/>'
              f'<ellipse cx="{x+5}" cy="214" rx="8" ry="4" fill="{WL}"/><circle cx="{x+5}" cy="200" r="7.5" fill="{W}"/><circle cx="{x+3}" cy="198" r="3" fill="{WL}"/>'
              f'<ellipse cx="{x+5}" cy="190" rx="4" ry="3" fill="{WD}"/>')
    g += f'<path d="M90 222L210 222L214 232H86Z" fill="{WD}"/>'
    g += '<path d="M100 230H200V318L150 340L100 318Z" fill="#FBF6EC"/><path d="M176 230H200V318L176 329Z" fill="#E9E1D2"/>'
    g += '<path d="M104 234H196V314L150 334L104 314Z" fill="none" stroke="#C8323C" stroke-width="2.2"/>'
    for (x, y) in ((122, 252), (150, 252), (178, 252), (122, 282), (178, 282)):
        g += f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="#C8323C" stroke-width="1.6"/>' + ccross(x, y, 4.2, '#C8323C')
    g += '<path d="M138 288L150 272L162 288L150 314Z" fill="none" stroke="#C8323C" stroke-width="2"/>' + ccross(150, 296, 4, '#D9A63A')
    return g

def reader():
    """Middle deacon behind the lectern, reading; his hands rest on the open Gospel book."""
    g = kiro_body()
    g += arm([(122, 160), (110, 204), (128, 220)], S['robe'], S['robeS'], 20)
    g += arm([(178, 160), (190, 204), (172, 220)], S['robeS'], '#C9C4BA', 20)
    g += lectern()
    # the open Gospel book lying on the slanted top
    g += '<path d="M104 222L150 226L196 222L192 196L150 202L108 196Z" fill="#C9973A"/>'
    g += '<path d="M110 196Q130 190 149 199V224Q130 218 108 220Z" fill="#FFFDF6"/><path d="M151 199Q170 190 190 196L192 220Q170 218 151 224Z" fill="#F1ECDF"/>'
    for i in range(4):
        y = 202 + i * 4.6
        g += f'<path d="M116 {y:.1f}Q130 {y-2:.1f} 144 {y+1.6:.1f}M156 {y+1.6:.1f}Q170 {y-2:.1f} 184 {y:.1f}" stroke="#B8AD98" stroke-width="1.1" fill="none"/>'
    g += '<path d="M150 224v12l3 -3 3 3v-12z" fill="#A11E2E"/>'
    g += '<ellipse cx="150" cy="208" rx="46" ry="22" fill="#FFF3C4" opacity=".25"><animate attributeName="opacity" values=".15;.35;.15" dur="4s" repeatCount="indefinite"/></ellipse>'
    # hands lying flat on the lower corners of the pages, fingers toward the middle
    for s, x in ((-1, 128), (1, 172)):
        g += f'<ellipse cx="{x}" cy="219" rx="9" ry="6" fill="{K["skin"] if s < 0 else K["skinS"]}"/>'
        for k in range(3):
            g += f'<path d="M{x - 2*s} {215 + k*3}h{-9*s}" stroke="{K["skin"] if s < 0 else K["skinS"]}" stroke-width="3" stroke-linecap="round"/>'
        g += f'<path d="M{x-6} 220h12" stroke="{K["skinD"]}" stroke-width=".7" opacity=".7"/>'
    head = (f'<g>{kid_head()}<animateTransform attributeName="transform" type="rotate" '
            'values="7 150 140;9 150 140;7 150 140;5 150 140;7 150 140" dur="5s" repeatCount="indefinite"/></g>')
    return g + head

def candle_bearer(side):
    """A side deacon turned to face the reader (Mina, 2026-12-04: they face the person reading, not us), holding a
    white candle in front of him with both hands."""
    d = -side                                  # the deacon on the left faces right, the one on the right faces left
    hx = 150 + 34 * d
    g = f'<g transform="translate(150 0) scale(.8 1) translate(-150 0)">{kiro_body()}</g>'
    g += arm([(150 - 8*d, 164), (150 + 2*d, 214), (hx - 2*d, 208)], S['robeS'], '#C9C4BA', 18)          # far arm
    g += kid_head_profile(d)
    candle = (f'<rect x="{hx-4}" y="150" width="8" height="84" rx="2" fill="#FFFFFF"/><rect x="{hx+1.5}" y="150" width="2.5" height="84" fill="#E7E2D8"/>'
              + f'<path d="M{hx-10} 214h20l-3 4h-14z" fill="#F4EFE4"/>' + flame(hx, 150, 1 if d > 0 else 2))
    near = arm([(150 + 6*d, 166), (150 + 14*d, 218), (hx - 2*d, 222)], S['robe'], S['robeS'], 19)        # near arm
    grips = (f'<g transform="translate({hx} 206)">{kid_grip(.48, 0, flip=(d < 0))}</g>'
             f'<g transform="translate({hx} 222)">{kid_grip(.48, 0, flip=(d < 0))}</g>')
    return g + candle + near + grips

def gospel():
    g = bg()
    g += '<ellipse cx="200" cy="292" rx="180" ry="10" fill="#000" opacity=".08"/>'
    for s, cx in ((-1, 132), (1, 268)):
        g += f'<g transform="translate({cx - 150*.6:.1f} 60) scale(.6)">{candle_bearer(s)}</g>'
    g += f'<g transform="translate({200 - 150*.66:.1f} 40) scale(.66)">{reader()}</g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="A deacon reads the Gospel from the open book while two deacons hold tall candles on both sides">{g}</svg>'
