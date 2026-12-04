# Style test from Mina's reference picture (2026-12-04): flat vector, no black outlines, real body proportions,
# two-tone shading (a darker shape on the shadow side), detailed hands, eyes with iris, pupil and a white shine,
# thin darker fold lines. Abouna in the same Liturgy vestments as gen4, full body. A generic face, not a real person.
from gen3 import ccross

S = dict(bg='#ECE2CC', bg2='#E2D5BA', skin='#CF9A76', skinS='#B5805E', skinD='#9C6A4A', lip='#A65E4E',
         beard='#2E2926', beardL='#4D4540', grey='#8E8780', crown='#F5F0E7', crownS='#DCD2C1',
         gold='#D6A63E', goldS='#B0832A', goldL='#F0CF7A', cape='#F3EBD8', capeS='#E0D2B5', capeD='#CDBD9C',
         burg='#7A1424', burgS='#5E0F1B', robe='#FBFAF7', robeS='#DCD8CF', shoe='#24211F', eye='#5A3A22', lash='#241A15')

def P(d, f, extra=''):
    return f'<path d="{d}" fill="{f}" {extra}/>'

def quatre(cx, cy, s):
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    for a in (0, 90, 180, 270):
        g += f'<g transform="rotate({a})">' + P('M0 -4C-10 -8 -10 -23 0 -24C10 -23 10 -8 0 -4Z', S['gold']) + P('M0 -8C-4.6 -11 -4.6 -18 0 -19C4.6 -18 4.6 -11 0 -8Z', S['burg']) + '</g>'
    return g + f'<circle r="5" fill="{S["gold"]}"/><circle r="2.4" fill="#C0213A"/></g>'

def cloth():
    g = ''
    for s, x in ((-1, 127), (1, 173)):   # white cloth falling from the crown behind the ears
        g += P(f'M{x} 64Q{x+14*s} 96 {x+10*s} 140L{x-6*s} 136Q{x-2*s} 104 {x-4*s} 70Z', S['robe'])
        if s > 0: g += P(f'M{x+4} 70Q{x+14} 100 {x+10} 140L{x+2} 138Q{x+6} 104 {x} 72Z', S['robeS'])
    return g

def crown():
    """White domed crown with a large gold embroidered cross on the front and a gold band (Mina's photo)."""
    g = '<g transform="translate(0 -6)">'
    g += P('M124 72Q121 30 150 23Q179 30 176 72Z', S['crown']) + P('M158 25Q179 32 176 72L162 72Q166 40 158 25Z', S['crownS'])
    g += f'<g transform="translate(150 46)">' + ''.join(
        f'<g transform="rotate({r})"><path d="M0 -3L6 -9L3 -13L0 -18L-3 -13L-6 -9Z" fill="{S["gold"]}"/><circle cx="0" cy="-19" r="2" fill="{S["gold"]}"/><path d="M0 -6L2.4 -9L0 -13L-2.4 -9Z" fill="{S["goldL"]}"/></g>' for r in (0, 90, 180, 270)) + f'<circle r="3.4" fill="{S["goldS"]}"/></g>'
    g += P('M123 64Q150 58 177 64L177 74Q150 68 123 74Z', S['gold']) + P('M160 61.5Q170 62 177 64L177 74Q170 72 160 70Z', S['goldS'])
    g += f'<path d="M124 69Q150 63 176 69" fill="none" stroke="{S["goldL"]}" stroke-width="1.4" stroke-dasharray="3 2"/>'
    return g + '</g>'

FACE = dict(skin=S['skin'], skinS=S['skinS'], skinD=S['skinD'], beard=S['beard'], beardDark='#221E1C', beardL=S['beardL'],
            grey=S['grey'], brow=S['beard'], length=1.0, glasses=False, wrinkles=False)

def face(v=None):
    """Abouna's face. v changes skin, beard colour and length, glasses and age lines (face options, 2026-12-04)."""
    v = {**FACE, **(v or {})}
    g = P('M127 80Q127 60 150 58Q173 60 173 80L172 100Q168 122 150 126Q132 122 128 100Z', v['skin'])
    g += P('M161 61Q173 64 173 80L172 100Q168 122 150 126Q161 116 164 100Q166 78 161 61Z', v['skinS'])
    for x, s in ((126, -1), (174, 1)):   # ears peeking under the cloth
        g += P(f'M{x} 86Q{x+6*s} 84 {x+6*s} 93Q{x+5*s} 101 {x} 100Z', v['skinS'] if s > 0 else v['skin'])
    # beard and moustache; the beard stretches or shortens from the chin line
    g += f'<g transform="translate(150 104) scale(1 {v["length"]}) translate(-150 -104)">'
    g += P('M127 90Q125 124 138 140Q150 152 162 140Q175 124 173 90Q171 104 163 109Q156 105 150 106Q144 105 137 109Q129 104 127 90Z', v['beard'])
    g += P('M162 108Q171 104 173 90Q175 124 162 140Q156 146 150 147Q162 134 164 116Z', v['beardDark'])
    for d in ('M136 118q2 10 8 18', 'M144 122q1 9 4 18', 'M156 122q-1 9 -4 18', 'M131 106q0 10 5 20', 'M168 106q0 10 -5 20'):
        g += f'<path d="{d}" fill="none" stroke="{v["beardL"]}" stroke-width="1.2" stroke-linecap="round"/>'
    for d in ('M140 128q2 6 5 10', 'M159 126q-1 6 -4 11'):
        g += f'<path d="{d}" fill="none" stroke="{v["grey"]}" stroke-width="1" stroke-linecap="round" opacity=".8"/>'
    g += '</g>'
    g += P('M137 109Q144 102 150 105Q156 102 163 109Q157 112 150 110Q143 112 137 109Z', v['beardDark'])
    g += P('M145 113.5Q150 112.5 155 113.5Q152.5 116.5 150 116.5Q147.5 116.5 145 113.5Z', S['lip'])
    g += '<path d="M143 112.5Q150 115 157 112.5" fill="none" stroke="#6E3328" stroke-width="1.1" stroke-linecap="round"/>'
    # nose: shadow on one side, nostrils
    g += f'<path d="M151 84Q153 94 157 99Q154 102.5 149 101.5" fill="none" stroke="{v["skinD"]}" stroke-width="1.4" stroke-linecap="round"/>'
    g += P('M152 88Q156 96 157 99Q155 100 153 99Z', v['skinS'])
    g += f'<ellipse cx="146.5" cy="100.6" rx="1.6" ry="1" fill="{v["skinD"]}"/>'
    # cheeks
    g += '<ellipse cx="137" cy="99" rx="5" ry="3" fill="#D9846C" opacity=".35"/><ellipse cx="164" cy="99" rx="4" ry="3" fill="#C2735C" opacity=".3"/>'
    # eyebrows
    g += P('M132.5 80Q139 74 146.5 77.5Q140 76.8 133 81.5Z', v['brow']) + P('M154 77.5Q161 74 167.5 79.5Q161 76.8 154.5 78.8Z', v['brow'])
    # eyes: white, iris, pupil, shine, upper lid; the lids blink
    for cx, w in ((140.5, 6.6), (160.5, 6.2)):
        g += P(f'M{cx-w} 87Q{cx} 81.2 {cx+w} 86.6Q{cx} 91.4 {cx-w} 87Z', '#FFFFFF')
        g += f'<circle cx="{cx+1}" cy="86.6" r="3.4" fill="{S["eye"]}"/><circle cx="{cx+1}" cy="86.6" r="1.7" fill="#140D0A"/><circle cx="{cx+2.2}" cy="85.3" r="1" fill="#FFFFFF"/>'
        g += f'<path d="M{cx-w-.6} 87Q{cx} 80.6 {cx+w+.6} 86.2" fill="none" stroke="{S["lash"]}" stroke-width="1.8" stroke-linecap="round"/>'
        g += f'<path d="M{cx-w+2} 89.6Q{cx} 92 {cx+w-2} 89.4" fill="none" stroke="{v["skinD"]}" stroke-width=".8" opacity=".7"/>'
        g += (f'<rect x="{cx-w-1}" y="80" width="{2*w+2}" height="0" fill="{v["skin"]}">'
              f'<animate attributeName="height" values="0;0;12;0" keyTimes="0;.94;.97;1" dur="4.6s" repeatCount="indefinite"/></rect>')
    if v['wrinkles']:
        g += f'<path d="M138 70q12 -3 24 0M141 74q9 -2 18 0M131 89l-3 1.6M169 88.6l3 1.6" fill="none" stroke="{v["skinD"]}" stroke-width=".8" stroke-linecap="round" opacity=".6"/>'
    if v['glasses']:
        g += ('<g fill="none" stroke="#3A332E" stroke-width="1.3"><rect x="131.5" y="80.6" width="18" height="12.4" rx="4.6"/>'
              '<rect x="151.6" y="80.6" width="17.4" height="12.4" rx="4.6"/><path d="M149.5 85q1 -1.4 2.1 0M131.5 84.6l-4.4 -1.2M169 84.6l4.4 -1.2"/></g>'
              '<path d="M134 83l4 -1.6" stroke="#FFFFFF" stroke-width="1.2" opacity=".6"/>')
    return g

def hand_cross():
    """Right hand (on the viewer's left) holding a small gold hand cross in front of the chest."""
    g = P('M104 256Q110 230 127 200L148 206Q142 236 130 264Q114 268 104 256Z', S['robe'])
    g += P('M138 206L148 206Q142 236 130 264Q124 266 120 265Q134 240 138 206Z', S['robeS'])
    g += P('M126 197L148 203L146 212L123 206Z', S['gold'])
    g += f'<rect x="138.5" y="148" width="3.4" height="52" rx="1.2" fill="{S["gold"]}"/><rect x="140.6" y="148" width="1.3" height="52" fill="{S["goldS"]}"/>'
    g += f'<g transform="translate(140.2 158)">' + P('M-1.8 -13H1.8V13H-1.8ZM-13 -1.8H13V1.8H-13Z', S['gold'])
    for a in (0, 90, 180, 270):
        g += f'<g transform="rotate({a})"><circle cx="0" cy="-15" r="2.4" fill="{S["gold"]}"/><circle cx="-2.6" cy="-13" r="1.8" fill="{S["gold"]}"/><circle cx="2.6" cy="-13" r="1.8" fill="{S["gold"]}"/></g>'
    g += f'<circle r="3" fill="{S["goldL"]}"/></g>'
    import hands
    g += f'<g transform="translate(140.2 186) rotate(-30) scale(.62)">{hands.grip()}</g>'
    return g

def hand_rest():
    """Left hand (on the viewer's right) at rest by his side, open and relaxed."""
    g = P('M194 232Q212 230 218 246L222 290Q206 298 190 290Z', S['robe']) + P('M208 236Q216 238 218 246L222 290Q214 294 208 292Z', S['robeS'])
    g += P('M190 284Q206 292 222 284L222 294Q206 300 190 294Z', S['gold'])
    import hands
    g += f'<g transform="translate(206 291) scale(.9)">{hands.open_hand()}</g>'
    return g

def body_burg():
    g = f'<ellipse cx="150" cy="392" rx="66" ry="7" fill="#000" opacity=".12"/>'
    g += P('M102 360L100 382Q150 388 200 382L198 360Z', S['robe']) + P('M170 360L198 360L200 382Q186 385 172 386Z', S['robeS'])   # tonia hem
    g += P('M112 380Q104 382 102 388Q104 393 126 393Q136 392 136 386L134 380Z', S['shoe'])
    g += P('M166 380L164 386Q164 392 176 393Q198 393 198 388Q196 382 188 380Z', S['shoe'])
    # the cape: light side, shadow side, folds, faint brocade
    g += P('M114 134Q150 126 186 134Q204 142 208 164L222 366Q150 378 78 366L92 164Q96 142 114 134Z', S['cape'])
    g += P('M172 132Q204 140 208 164L222 366Q204 372 186 374Q198 260 180 140Z', S['capeS'])
    for d in ('M100 210Q96 290 90 360', 'M112 250Q108 310 106 368', 'M198 220Q204 300 212 362', 'M190 268Q194 320 198 372'):
        g += f'<path d="{d}" fill="none" stroke="{S["capeD"]}" stroke-width="1.2" stroke-linecap="round"/>'
    for i in range(6):
        for j in range(8):
            x, y = 98 + i*21 + (12 if j % 2 else 0), 160 + j*26
            if 120 < x < 182: continue
            g += f'<path d="M{x} {y-4}l4 4l-4 4l-4 -4z" fill="none" stroke="{S["capeD"]}" stroke-width=".9" opacity=".6"/>'
    g += quatre(106, 192, .7) + quatre(194, 192, .7)
    # front: burgundy bands with a gold stole between them, widening a little to the hem
    g += P('M124 134L141 132L140 372L118 371Z', S['burg']) + P('M159 132L176 134L182 371L160 372Z', S['burgS'])
    g += P('M141 132L159 132L160 372L140 372Z', S['gold']) + P('M152 132L159 132L160 372L153 372Z', S['goldS'])
    for x0, x1 in ((124, 118), (141, 140), (159, 160), (176, 182)):
        g += f'<path d="M{x0} 134L{x1} 371" stroke="{S["goldL"] if x0 in (124, 176) else S["goldS"]}" stroke-width="1.6"/>'
    for y in range(160, 366, 34):
        t = (y - 132) / 240
        for cx in (132.5 - 3*t, 167.5 + 3*t):
            g += f'<circle cx="{cx:.1f}" cy="{y}" r="5.6" fill="{S["burgS"]}" stroke="{S["gold"]}" stroke-width="1.1"/>' + ccross(cx, y, 3.4, S['crown'])
            for dx, dy in ((-2.4, 12), (2.4, 12), (0, 15.6)):
                g += f'<circle cx="{cx+dx:.1f}" cy="{y+dy}" r="1.6" fill="{S["crown"]}" opacity=".9"/>'
        g += ccross(150, y + 8, 4.4, S['burg'])
    g += f'<path d="M78 366Q150 378 222 366" fill="none" stroke="{S["gold"]}" stroke-width="4"/>'
    return g

FACE_OPTIONS = {
    'A': ('Dark full beard', {}),
    'B': ('Long white beard, glasses', dict(beard='#E6E3DD', beardDark='#C7C2BA', beardL='#FFFFFF', grey='#B0AAA1', brow='#BAB4AB',
                                            length=1.5, glasses=True, wrinkles=True, skin='#D8A787', skinS='#BE8A69', skinD='#A2704F')),
    'C': ('Short black beard, glasses', dict(length=.78, glasses=True, skin='#C38A64', skinS='#A9714E', skinD='#8E5B3C')),
    'D': ('Salt and pepper beard', dict(beard='#5C5752', beardDark='#3E3A37', beardL='#A39D96', grey='#D2CDC6', length=1.15,
                                        wrinkles=True, skin='#B97F5A', skinS='#9E6847', skinD='#82533A')),
}

def face_option(key):
    name, v = FACE_OPTIONS[key]
    return (f'<svg viewBox="96 8 108 156" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna face option {key}: {name}">'
            f'<rect x="90" y="0" width="120" height="170" fill="{S["bg"]}"/>{cloth()}{face(v)}{crown()}</svg>')

def body():
    """Abouna's Liturgy vestments from Mina's photo (2026-12-04): the white tonia, and over it the long front panel:
    gold braid borders, cream brocade sides, a burgundy centre with gold scrolls and crosses (no figure is drawn),
    a gold collar at the neck, gold tassels at the shoulders and a gold fringe at the bottom of the panel."""
    BU, BUS, CR, CRS = '#7C1428', '#5E0E1E', '#F2E6C8', '#E2D2AC'
    g = f'<ellipse cx="150" cy="392" rx="66" ry="7" fill="#000" opacity=".12"/>'
    g += P('M112 380Q104 382 102 388Q104 393 126 393Q136 392 136 386L134 380Z', S['shoe']) + P('M166 380L164 386Q164 392 176 393Q198 393 198 388Q196 382 188 380Z', S['shoe'])
    # the white tonia
    g += P('M118 132Q150 124 182 132Q212 138 217 166L214 384Q150 392 86 384L83 166Q88 138 118 132Z', S['robe'])
    g += '<!--UPPERS-->'
    # the long front panel
    g += P('M116 136H184L188 360H112Z', S['goldS']) + P('M119 136H181L185 358H115Z', S['gold'])
    for k in range(18):                                    # braid pattern on the gold borders
        y = 142 + k * 12
        for x0 in (117, 183):
            x = x0 + (y - 136) * (-.017 if x0 < 150 else .017)
            g += f'<path d="M{x-2:.1f} {y}l2 4l2 -4" fill="none" stroke="{S["goldL"]}" stroke-width="1.2"/>'
    g += P('M123 138H177L181 354H119Z', CR) + P('M160 138H177L181 354H162Z', CRS, 'opacity=".7"')
    for k in range(9):                                     # brocade dots on the cream sides
        y = 150 + k * 22
        for x in (127, 173):
            g += f'<circle cx="{x}" cy="{y}" r="1.8" fill="{S["gold"]}" opacity=".7"/>'
    g += P('M133 138H167L169 350H131Z', BU) + P('M154 138H167L169 350H156Z', BUS, 'opacity=".6"')
    for y in (178, 248, 314):                              # gold scrolls and crosses down the burgundy centre
        g += f'<g transform="translate(150 {y})">' + ''.join(
            f'<g transform="rotate({r})"><path d="M0 -3L5 -9L0 -15L-5 -9Z" fill="{S["gold"]}"/><path d="M0 -6L2 -9L0 -12L-2 -9Z" fill="{S["goldL"]}"/></g>' for r in (0, 90, 180, 270)) + f'<circle r="3" fill="{S["goldL"]}"/></g>'
    for y in (208, 280, 338):
        g += f'<path d="M140 {y}q10 -10 10 -2q0 -8 10 2" fill="none" stroke="{S["gold"]}" stroke-width="1.8" stroke-linecap="round"/>'
    for y in (150, 196, 228, 266, 298):
        g += f'<path d="M136 {y}q4 -4 6 0M164 {y}q-4 -4 -6 0" fill="none" stroke="{S["gold"]}" stroke-width="1.4"/>'
    # gold fringe at the bottom of the panel
    g += P('M112 358H188V362H112Z', S['goldS']) + ''.join(f'<path d="M{113 + k*2.4:.1f} 362v12" stroke="{S["gold"]}" stroke-width="1.6"/>' for k in range(31))
    # gold collar at the neck and tassels at the shoulders
    g += P('M134 128Q150 134 166 128L168 142Q150 148 132 142Z', BU) + P('M134 128Q150 134 166 128L167 132Q150 138 133 132Z', S['gold'])
    g += P('M132 140Q150 146 168 140L168 143Q150 149 132 143Z', S['gold'])
    for x, s_ in ((114, -1), (186, 1)):
        g += f'<path d="M{x} 136l{8*s_} 2l-2 14l-4 0z" fill="{S["gold"]}"/>' + ''.join(f'<path d="M{x + 3*s_ + k*1.6*s_:.1f} 150v8" stroke="{S["goldS"]}" stroke-width="1.2"/>' for k in range(4))
    return g

def portrait_arms(cross_col=None):
    """The standing portrait's arms, drawn with the shared limb rules (2026-12-04): a fist holding the hand cross
    upright at the chest, and a relaxed open hand by his side."""
    from limbs import limb
    c = cross_col or S['gold']
    hc = (f'<rect x="-2" y="-64" width="4" height="48" fill="{c}"/><g transform="translate(0 -70)">'
          + ''.join(f'<g transform="rotate({r})"><rect x="-2.2" y="-12" width="4.4" height="12" fill="{c}"/><circle cx="0" cy="-14" r="3" fill="{c}"/></g>' for r in (0, 90, 180, 270))
          + f'<circle r="3" fill="{S["goldL"]}"/></g>')
    rest = limb([((182, 162), (200, 232), (202, 290))], 'open', 1, None, 26)
    hold = limb([((118, 162), (108, 244), (120, 200))], 'fist', -1, None, 26, extra=hc)
    return rest, hold

def abouna_v():
    g = f'<rect width="300" height="400" fill="{S["bg"]}"/><path d="M40 400V170a110 110 0 0 1 220 0v230" fill="{S["bg2"]}" opacity=".6"/>'
    rest, hold = portrait_arms()
    b = body() + rest
    head = f'<g>{cloth()}{face()}{crown()}<animateTransform attributeName="transform" type="rotate" values="0 150 130;1.6 150 130;0 150 130;-1 150 130;0 150 130" dur="9s" repeatCount="indefinite"/></g>'
    lift = '<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -5;0 -5;0 0" keyTimes="0;.3;.45;.75;1" dur="7s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .2 1;.4 0 .2 1;.4 0 .2 1;.4 0 .2 1"/>'
    g += (f'<g><g>{b}</g>{head}<g>{hold}</g>'
          '<animateTransform attributeName="transform" type="translate" values="0 0;0 -1.6;0 0" dur="4.5s" repeatCount="indefinite"/></g>')
    return f'<svg viewBox="0 0 300 400" width="100%" height="100%" role="img" aria-label="Abouna in his Liturgy vestments, drawn in the new smooth style, holding a small gold hand cross">{g}</svg>'

# Priest 2 (face B) vestments, from Mina's side-view photo (2026-12-04): an all-white tonia with wide sleeves,
# orange-gold embroidered Coptic crosses on the chest and sleeves, a narrow embroidered band down the front, and the
# white pointed hood with a gold edge and small diamond crosses instead of the domed crown.
EMB, EMBS, EMBL = '#D98A3A', '#B5652A', '#F3D7A8'

def emb_cross(cx, cy, s=1.0):
    """The square embroidered Coptic cross from the photo: four diamond arms around a diamond centre."""
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    for a in (0, 90, 180, 270):
        g += f'<g transform="rotate({a})"><path d="M0 -4L5 -10L0 -16L-5 -10Z" fill="{EMB}"/><path d="M0 -7L2.4 -10L0 -13L-2.4 -10Z" fill="{EMBL}"/></g>'
    return g + f'<path d="M0 -4L4 0L0 4L-4 0Z" fill="{EMBS}"/></g>'

def body_b():
    g = f'<ellipse cx="150" cy="392" rx="66" ry="7" fill="#000" opacity=".12"/>'
    g += P('M112 380Q104 382 102 388Q104 393 126 393Q136 392 136 386L134 380Z', S['shoe']) + P('M166 380L164 386Q164 392 176 393Q198 393 198 388Q196 382 188 380Z', S['shoe'])
    g += P('M112 134Q150 126 188 134Q204 142 206 164L216 382Q150 392 84 382L94 164Q96 142 112 134Z', S['robe'])
    g += P('M170 132Q204 140 206 164L216 382Q200 388 182 388Q196 260 176 140Z', S['robeS'])
    for d in ('M104 220Q100 300 96 376', 'M120 250Q116 320 114 380', 'M196 230Q202 300 208 374'):
        g += f'<path d="{d}" fill="none" stroke="{S["robeS"]}" stroke-width="1.3" stroke-linecap="round"/>'
    # narrow embroidered band down the front, and the gold-edged hem
    g += P('M142 136H158L160 384H140Z', EMBL) + P('M142 136H145L143 384H140ZM155 136H158L160 384H157Z', EMB)
    for y in range(150, 380, 18):
        g += f'<path d="M150 {y-6}L155 {y}L150 {y+6}L145 {y}Z" fill="{EMB}"/><circle cx="150" cy="{y}" r="1.4" fill="{EMBS}"/>'
    g += f'<path d="M84 382Q150 392 216 382" fill="none" stroke="{EMB}" stroke-width="3"/>'
    g += emb_cross(116, 176, 1.1) + emb_cross(184, 176, 1.1)
    return g

def hood_back():
    """The white pointed hood: the part behind the head, draping down over the shoulders."""
    g = P('M150 14Q122 30 118 70Q112 110 102 150L198 150Q188 110 182 70Q178 30 150 14Z', S['robe'])
    g += P('M150 14Q178 30 182 70Q188 110 198 150L174 150Q178 90 162 40Z', S['robeS'])
    return g

def hood_front():
    """The gold edge of the hood framing the face, the seam up to the point, and small embroidered crosses."""
    g = f'<path d="M126 104Q122 62 150 56Q178 62 174 104" fill="none" stroke="{EMB}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<path d="M126 104Q122 62 150 56Q178 62 174 104" fill="none" stroke="{EMBL}" stroke-width="1.6" stroke-dasharray="3 3"/>'
    g += P('M127 64Q132 34 150 16Q168 34 173 64Q160 54 150 54Q140 54 127 64Z', S['robe']) + P('M150 16Q168 34 173 64Q166 58 158 56Q160 36 150 16Z', S['robeS'])
    g += f'<path d="M150 16V54" stroke="{EMB}" stroke-width="2"/>' + emb_cross(150, 40, .62) + emb_cross(137, 56, .4) + emb_cross(163, 56, .4)
    return g

def abouna_b():
    """Priest 2 (face B) in the all-white vestments and pointed hood, holding his hand cross."""
    fb = FACE_OPTIONS['B'][1]
    g = f'<rect width="300" height="400" fill="{S["bg"]}"/><path d="M40 400V170a110 110 0 0 1 220 0v230" fill="{S["bg2"]}" opacity=".6"/>'
    rest, hold = portrait_arms()
    sk = lambda t: t.replace(S['cape'], S['robe']).replace(S['capeS'], S['robeS']).replace(S['skin'], fb['skin']).replace(S['skinS'], fb['skinS']).replace(S['gold'], EMB).replace(S['goldS'], EMBS)
    b = body_b() + sk(rest)
    head = f'<g>{hood_back()}{face(fb)}{hood_front()}<animateTransform attributeName="transform" type="rotate" values="0 150 130;1.6 150 130;0 150 130;-1 150 130;0 150 130" dur="9s" repeatCount="indefinite"/></g>'
    lift = '<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -5;0 -5;0 0" keyTimes="0;.3;.45;.75;1" dur="7s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .2 1;.4 0 .2 1;.4 0 .2 1;.4 0 .2 1"/>'
    g += (f'<g><g>{b}</g>{head}<g>{sk(hold)}</g>'
          '<animateTransform attributeName="transform" type="translate" values="0 0;0 -1.6;0 0" dur="4.5s" repeatCount="indefinite"/></g>')
    return f'<svg viewBox="0 0 300 400" width="100%" height="100%" role="img" aria-label="Priest 2 with a long white beard and glasses, in white vestments with embroidered crosses and the white pointed hood">{g}</svg>'
