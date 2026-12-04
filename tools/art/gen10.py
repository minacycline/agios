# New smooth style (Mina's reference, 2026-12-04) for the kids: Kiro the deacon (white tonia, red sash over both
# shoulders and around the waist, embroidered collar) and Demi in a modest church dress. No outlines, two-tone
# shading, eyes with a shine. Generic kid faces.
from gen3 import ccross
from gen9 import S, P

K = dict(hair='#4A2E22', hairS='#33201A', hairL='#6E4836', skin='#D7A27E', skinS='#BC8662', skinD='#A06C4C',
         red='#A11E2E', redS='#7E1523', band='#F4E9D0', bandS='#DDCCA8', dress='#C9707E', dressS='#A8566A', dressD='#8F4558',
         sock='#FFFFFF', shoe='#2A2422', bow='#FFFFFF')

def kid_head(girl=False, cx=150, cy=96):
    o = lambda d: d  # coordinates written for cx=150, cy=96
    g = ''
    g += P('M120 92Q120 58 150 56Q180 58 180 92Q180 124 150 132Q120 124 120 92Z', K['skin'])
    g += P('M166 60Q180 66 180 92Q180 124 150 132Q166 120 170 96Q172 74 166 60Z', K['skinS'])
    g += P('M141 130Q150 133 159 130L159 144Q150 148 141 144Z', K['skinS'])       # neck
    for x, s in ((120, -1), (180, 1)):
        g += P(f'M{x} 90Q{x+8*s} 86 {x+8*s} 97Q{x+7*s} 108 {x} 106Z', K['skinS'] if s > 0 else K['skin'])
    # eyes: big, with iris, pupil, two shines, lids that blink
    for ex, w in ((137.5, 8), (162.5, 7.6)):
        g += P(f'M{ex-w} 97Q{ex} 89.6 {ex+w} 96.6Q{ex} 102.6 {ex-w} 97Z', '#FFFFFF')
        g += f'<circle cx="{ex+.8}" cy="96.6" r="4.3" fill="#5B3A22"/><circle cx="{ex+.8}" cy="96.6" r="2.2" fill="#140D0A"/><circle cx="{ex+2.4}" cy="94.9" r="1.3" fill="#fff"/><circle cx="{ex-.8}" cy="98.4" r=".6" fill="#fff"/>'
        g += f'<path d="M{ex-w-.6} 97Q{ex} 89 {ex+w+.6} 96.2" fill="none" stroke="#241A15" stroke-width="{2.2 if girl else 1.8}" stroke-linecap="round"/>'
        if girl:
            g += f'<path d="M{ex+w-.4} 95.6l3 -2.6M{ex+w-3} 93.4l2 -3" stroke="#241A15" stroke-width="1.2" stroke-linecap="round"/>'
        g += (f'<rect x="{ex-w-1}" y="88" width="{2*w+2}" height="0" fill="{K["skin"]}">'
              f'<animate attributeName="height" values="0;0;14;0" keyTimes="0;.94;.97;1" dur="{4.2 if girl else 5}s" repeatCount="indefinite"/></rect>')
    g += P('M129 86Q137 81 145 84Q137 83.4 129.5 87.6Z', K['hairS']) + P('M155 84Q163 81 171 86Q163 83.4 155.4 85.4Z', K['hairS'])
    g += f'<path d="M152 98Q153.5 105 156 108Q153 110 149.5 109" fill="none" stroke="{K["skinD"]}" stroke-width="1.3" stroke-linecap="round"/>'
    g += P('M143 116Q150 120.5 157 116Q155 122.5 150 122.5Q145 122.5 143 116Z', '#9C4A3E') + P('M146 120.4Q150 119 154 120.4Q152 122.4 150 122.4Q148 122.4 146 120.4Z', '#D07E70')
    g += f'<ellipse cx="131" cy="108" rx="6" ry="3.6" fill="#E08C74" opacity=".4"/><ellipse cx="168" cy="108" rx="5" ry="3.4" fill="#C9775F" opacity=".35"/>'
    if girl:   # hair framing the face, middle part, white headband
        g += P('M118 96Q114 54 150 48Q186 54 182 96Q178 70 162 62Q156 60 150 66Q144 60 138 62Q122 70 118 96Z', K['hair'])
        g += P('M118 96Q116 120 122 150L128 148Q122 120 124 90Z', K['hair']) + P('M182 96Q184 120 178 150L172 148Q178 120 176 90Z', K['hairS'])
        g += P('M162 62Q178 70 182 96Q182 70 168 56Z', K['hairS'])
        g += '<path d="M126 68Q150 50 174 68" fill="none" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round"/>'
        g += f'<path d="M134 56Q142 52 148 54" fill="none" stroke="{K["hairL"]}" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
    else:      # short tousled hair with tufts, like the example
        g += P('M117 94Q110 52 148 44Q188 44 184 92Q180 74 172 68Q166 76 154 70Q146 78 134 72Q124 78 120 94Z', K['hair'])
        g += P('M132 50Q130 40 140 40Q136 46 144 47ZM154 44Q160 36 168 42Q160 42 162 48Z', K['hair'])
        g += P('M168 52Q186 60 184 92Q180 74 172 68Z', K['hairS'])
        g += f'<path d="M132 56Q142 48 156 50M140 62Q150 56 160 60" fill="none" stroke="{K["hairL"]}" stroke-width="1.8" stroke-linecap="round" opacity=".8"/>'
    return g

def back_hair():
    return P('M118 92Q108 150 116 196Q150 206 184 196Q192 150 182 92Z', K['hairS'])

def arm(pts, fill, shade, w=21, T=None, alts=None):
    """An arm as one thick rounded stroke from shoulder to elbow to wrist, so it always stays attached.
    A slightly wider darker stroke underneath gives the shadow edge (no outlines)."""
    d = lambda q: 'M' + ' L'.join(f'{x} {y}' for x, y in q)
    an = (f'<animate attributeName="d" values="{";".join(d(a) for a in alts)}" {T}/>' if alts else '')
    return (f'<path d="{d(pts)}" fill="none" stroke="{shade}" stroke-width="{w+3}" stroke-linecap="round" stroke-linejoin="round" transform="translate(1.6 1.2)">{an}</path>'
            f'<path d="{d(pts)}" fill="none" stroke="{fill}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{an}</path>')

def clasped(cx=150, cy=256, skin=None):
    """Two hands held together in front, wide enough to cover both wrist ends."""
    g = P(f'M{cx-18} {cy-6}Q{cx} {cy-14} {cx+18} {cy-6}Q{cx+18} {cy+12} {cx} {cy+16}Q{cx-18} {cy+12} {cx-18} {cy-6}Z', K['skin'])
    g += P(f'M{cx} {cy-10}Q{cx+12} {cy-11} {cx+18} {cy-6}Q{cx+18} {cy+12} {cx} {cy+16}Q{cx+9} {cy+6} {cx+7} {cy-6}Z', K['skinS'])
    g += P(f'M{cx-17} {cy-4}Q{cx-10} {cy-12} {cx-2} {cy-8}Q{cx-8} {cy-2} {cx-14} {cy+2}Z', K['skinS'])          # thumb over the other hand
    for dx in (-9, -3, 3, 9):
        g += f'<path d="M{cx+dx} {cy+2}v{9 - abs(dx)*.3:.1f}" stroke="{K["skinD"]}" stroke-width=".9" stroke-linecap="round"/>'
    return g

def hand(x, y, s=1, shade=False):
    """A small relaxed hand pointing down, fingers drawn, for a kid."""
    g = P(f'M{x-8*s} {y}Q{x-9*s} {y+14} {x-2*s} {y+18}Q{x+6*s} {y+19} {x+8*s} {y+12}L{x+8*s} {y}Z', K['skinS'] if shade else K['skin'])
    for dx in (-3.5, 0.5, 4.5):
        g += f'<path d="M{x+dx*s} {y+9}v7" stroke="{K["skinD"]}" stroke-width=".8" stroke-linecap="round"/>'
    return g

def kiro_body():
    g = '<ellipse cx="150" cy="384" rx="54" ry="6" fill="#000" opacity=".12"/>'
    g += P('M128 370Q120 372 118 378Q120 384 138 384Q146 383 146 378L145 370Z', K['shoe']) + P('M155 370L154 378Q154 383 162 384Q180 384 182 378Q180 372 172 370Z', K['shoe'])
    # tonia
    g += P('M116 148Q150 138 184 148Q196 156 198 176L206 372Q150 380 94 372L102 176Q104 156 116 148Z', S['robe'])
    g += P('M170 144Q196 152 198 176L206 372Q190 376 176 377Q190 250 166 146Z', S['robeS'])
    for d in ('M120 260Q116 320 112 368', 'M136 280Q134 330 132 372', 'M178 270Q182 320 188 370'):
        g += f'<path d="{d}" fill="none" stroke="{S["robeS"]}" stroke-width="1.4" stroke-linecap="round"/>'
    # embroidered collar and the big cross on the chest
    g += P('M126 142Q150 132 174 142L170 156Q150 148 130 156Z', K['band']) + P('M160 138Q170 139 174 142L170 156Q166 153 160 151Z', K['bandS'])
    for x in (134, 142, 150, 158, 166):
        g += f'<circle cx="{x}" cy="{147 - (2 if x == 150 else 0)}" r="1.6" fill="{K["red"] if x % 16 == 6 else S["gold"]}"/>'
    # red sash: over both shoulders, crossing on the chest, around the waist, ends hanging down the front
    g += P('M114 152L128 146L172 230L158 236Z', K['red']) + P('M186 152L172 146L128 230L142 236Z', K['redS'])
    g += P('M106 228Q150 240 194 228L196 246Q150 258 104 246Z', K['red']) + P('M160 238Q180 236 194 228L196 246Q180 252 162 254Z', K['redS'])
    g += P('M140 246L154 248L150 330L136 328Z', K['red']) + P('M146 247L154 248L150 330L144 329Z', K['redS'])
    for (x, y) in ((126, 162), (174, 162), (150, 196), (120, 238), (180, 238), (145, 284), (143, 316)):
        g += ccross(x, y, 4.2, S['gold'])
    g += f'<path d="M136 328h14l-1 6h-12z" fill="{S["gold"]}"/>'
    return g

def kiro_arms_folded():
    g = arm([(122, 160), (110, 218), (136, 250)], S['robe'], S['robeS'], 22)
    g += arm([(178, 160), (190, 218), (164, 250)], S['robeS'], '#C9C4BA', 22)
    g += arm([(131, 246), (136, 250)], K['band'], K['bandS'], 23) + arm([(169, 246), (164, 250)], K['bandS'], '#C9B68E', 23)
    return g + clasped(150, 256)

def kiro_v():
    g = f'<rect width="300" height="400" fill="{S["bg"]}"/><path d="M40 400V170a110 110 0 0 1 220 0v230" fill="{S["bg2"]}" opacity=".6"/>'
    g += ('<g>' + kiro_body() + kiro_arms_folded()
          + f'<g>{kid_head()}<animateTransform attributeName="transform" type="rotate" values="0 150 140;2 150 140;0 150 140;-1.5 150 140;0 150 140" dur="8s" repeatCount="indefinite"/></g>'
          + '<animateTransform attributeName="transform" type="translate" values="0 0;0 -1.6;0 0" dur="4s" repeatCount="indefinite"/></g>')
    return f'<svg viewBox="0 0 300 400" width="100%" height="100%" role="img" aria-label="Kiro the deacon in his white tonia with the red sash, smiling, hands together">{g}</svg>'

def kiro_cymbals():
    """Kiro plays the cymbals for the Hitens: forearms bring the two cymbals together on the beat."""
    T = 'dur="1.4s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.42;.5;1" keySplines=".5 0 .9 .6;0 0 1 1;.2 .6 .4 1"'
    g = f'<rect width="300" height="400" fill="{S["bg"]}"/><path d="M40 400V170a110 110 0 0 1 220 0v230" fill="{S["bg2"]}" opacity=".6"/>'
    g += kiro_body()
    for s in (-1, 1):
        hx = [150 + 40*s, 150 + 15*s, 150 + 15*s, 150 + 40*s]
        q = lambda h: [(150 + 30*s, 160), (150 + 42*s, 226), (h, 206)]
        fill, shade = (S['robe'], S['robeS']) if s < 0 else (S['robeS'], '#C9C4BA')
        g += arm(q(hx[0]), fill, shade, 21, T, [q(h) for h in hx])
        cuff = lambda h: [(h + (150 + 42*s - h)*.22, 206 + 20*.22), (h, 206)]
        g += arm(cuff(hx[0]), K['band'], K['bandS'], 22, T, [cuff(h) for h in hx])
        # the cymbal faces the middle; his fist grips its strap at the back, so hand and cymbal move as one
        cym = (P(f'M{-9*s} -27Q{-21*s} 0 {-9*s} 27Q{-3*s} 0 {-9*s} -27Z', S['gold']) + P(f'M{-9*s} -27Q{-3*s} 0 {-9*s} 27Q{-6*s} 0 {-9*s} -27Z', S['goldS'])
               + f'<ellipse cx="{-12*s}" cy="-4" rx="2.2" ry="7" fill="{S["goldL"]}"/>'
               + f'<path d="M{-10*s} -4H{-3*s}" stroke="#3A2A20" stroke-width="2.2"/>'
               + P('M-8 -9Q0 -13 8 -9Q10 2 6 9Q0 12 -6 9Q-10 2 -8 -9Z', K['skin'] if s < 0 else K['skinS'])
               + ''.join(f'<path d="M{-6*s} {y}h{8*s}" stroke="{K["skinD"]}" stroke-width=".8" stroke-linecap="round"/>' for y in (-3, 1.5, 6)))
        g += f'<g><g transform="translate(0 206)">{cym}</g><animateTransform attributeName="transform" type="translate" values="{";".join(f"{h} 0" for h in hx)}" {T}/></g>'
    g += (f'<circle cx="150" cy="206" r="12" fill="none" stroke="{S["goldL"]}" stroke-width="3" opacity="0">'
          f'<animate attributeName="r" values="12;12;14;44" keyTimes="0;.48;.5;1" dur="1.4s" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values="0;0;.9;0" keyTimes="0;.48;.5;1" dur="1.4s" repeatCount="indefinite"/></circle>')
    g += f'<g>{kid_head()}<animateTransform attributeName="transform" type="rotate" values="0 150 140;2 150 140;0 150 140" dur="1.4s" repeatCount="indefinite"/></g>'
    return f'<svg viewBox="0 0 300 400" width="100%" height="100%" role="img" aria-label="Kiro the deacon plays the cymbals for the Hitens">{g}</svg>'

def demi_v():
    g = f'<rect width="300" height="400" fill="{S["bg"]}"/><path d="M40 400V170a110 110 0 0 1 220 0v230" fill="{S["bg2"]}" opacity=".6"/>'
    b = back_hair() + '<ellipse cx="150" cy="384" rx="50" ry="6" fill="#000" opacity=".12"/>'
    # legs with white socks and dark Mary Jane shoes
    b += P('M134 320L146 320L145 366L135 366Z', K['skin']) + P('M154 320L166 320L165 366L155 366Z', K['skinS'])
    b += P('M134 350H146V370H134ZM154 350H166V370H154Z', K['sock'])
    b += P('M132 368Q124 370 124 377Q126 382 140 382Q148 381 147 375L147 368Z', K['shoe']) + P('M153 368L153 375Q152 381 160 382Q174 382 176 377Q176 370 168 368Z', K['shoe'])
    # the dress: long sleeves, below the knee, white rounded collar, a soft sash at the waist
    b += P('M120 150Q150 140 180 150Q192 158 192 176L188 228Q206 290 214 330Q150 342 86 330Q94 290 112 228L108 176Q108 158 120 150Z', K['dress'])
    b += P('M168 146Q192 156 192 176L188 228Q206 290 214 330Q196 334 180 336Q190 270 170 230Q178 190 168 146Z', K['dressS'])
    for d in ('M120 250Q110 290 104 330', 'M140 252Q136 296 134 336', 'M166 252Q170 296 174 336'):
        b += f'<path d="{d}" fill="none" stroke="{K["dressD"]}" stroke-width="1.3" stroke-linecap="round"/>'
    b += P('M110 222Q150 232 190 222L190 234Q150 244 110 234Z', K['dressD'])
    b += P('M128 144Q140 140 150 146Q140 160 126 154ZM172 144Q160 140 150 146Q160 160 174 154Z', '#FFFFFF')
    b += P('M162 148Q168 146 172 144L174 154Q168 156 160 152Z', S['robeS'])
    # sleeves to the wrists, white cuffs, hands folded in front
    b += arm([(124, 158), (112, 214), (136, 244)], K['dress'], K['dressS'], 20)
    b += arm([(176, 158), (188, 214), (164, 244)], K['dressS'], K['dressD'], 20)
    b += arm([(131, 240), (136, 244)], '#FFFFFF', S['robeS'], 21) + arm([(169, 240), (164, 244)], S['robeS'], '#C9C4BA', 21)
    b += clasped(150, 250)
    g += ('<g>' + b + f'<g>{kid_head(girl=True)}<animateTransform attributeName="transform" type="rotate" values="0 150 140;-2 150 140;0 150 140;1.5 150 140;0 150 140" dur="8s" repeatCount="indefinite"/></g>'
          + '<animateTransform attributeName="transform" type="translate" values="0 0;0 -1.6;0 0" dur="4.4s" repeatCount="indefinite"/></g>')
    return f'<svg viewBox="0 0 300 400" width="100%" height="100%" role="img" aria-label="Demi in her church dress, smiling, hands folded">{g}</svg>'

def kid_head_profile(d=1):
    """A boy's head seen from the side, facing right (d=1) or left (d=-1): one eye, the nose at the front edge, the
    ear in the middle, short hair on the back of the head. Used where deacons face the person reading (2026-12-04)."""
    g = f'<g transform="translate(150 0) scale({d} 1) translate(-150 0)">'
    g += P('M144 130Q150 134 158 130L157 146Q150 149 143 146Z', K['skinS'])                                  # neck
    g += P('M122 92Q122 58 150 56Q176 58 180 86Q182 92 186 98Q186 102 181 103Q182 112 178 118Q172 130 152 130Q128 126 122 92Z', K['skin'])
    g += P('M122 92Q122 70 134 62Q128 80 132 104Q138 122 152 130Q128 126 122 92Z', K['skinS'])
    g += P('M138 92Q130 90 130 99Q131 108 139 106Z', K['skinS']) + f'<path d="M134 96q2 2 0 5" fill="none" stroke="{K["skinD"]}" stroke-width="1"/>'
    g += P('M118 96Q112 52 150 46Q178 46 182 72Q170 64 156 70Q146 64 140 76Q138 86 140 94Q132 88 128 100Q122 100 118 96Z', K['hair'])
    g += P('M118 96Q114 70 128 56Q122 78 128 100Z', K['hairS']) + f'<path d="M140 54Q156 48 170 56" fill="none" stroke="{K["hairL"]}" stroke-width="1.8" stroke-linecap="round" opacity=".8"/>'
    g += P('M162 97Q168 91.6 174 95.6Q169 100.6 162 97Z', '#FFFFFF')
    g += f'<circle cx="169.4" cy="96" r="3" fill="#5B3A22"/><circle cx="170" cy="96" r="1.6" fill="#140D0A"/><circle cx="170.8" cy="94.8" r=".9" fill="#fff"/>'
    g += f'<path d="M161.6 96.6Q167 90.4 174.4 95" fill="none" stroke="#241A15" stroke-width="1.8" stroke-linecap="round"/>'
    g += (f'<rect x="160" y="88" width="16" height="0" fill="{K["skin"]}"><animate attributeName="height" values="0;0;12;0" keyTimes="0;.94;.97;1" dur="5.4s" repeatCount="indefinite"/></rect>')
    g += P('M160 86Q167 82 174 86Q167 84.6 160.6 88Z', K['hairS'])
    g += P('M172 114Q177 116 180 114Q178 119 174 119Z', '#9C4A3E')
    g += f'<ellipse cx="168" cy="108" rx="5" ry="3.4" fill="#E08C74" opacity=".4"/>'
    return g + '</g>'
