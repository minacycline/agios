# Scenes in the new smooth style (2026-12-04): Offering, Incense, Fraction, Haikal. Arms are single rounded strokes
# from the sleeve to the wrist, and every hand sits on the end of its own arm and moves with it, so nothing floats.
import re
from gen3 import ccross, qorban
from gen9 import S, P, body, cloth, face, crown
from gen10 import K, arm, kid_head, back_hair
import hands
import gen5

def bg(w=400, h=300, stands=()):
    """Church backdrop (2026-12-04 look upgrade): the carved wooden haikal softly out of focus behind, with plain
    gold arched frames (no figures), a warm floor, and soft light. Candle stands only when a scene asks for them."""
    from gen14 import flame
    g = (f'<defs><filter id="bgblur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="1.6"/></filter>'
         f'<linearGradient id="bgwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3EAD8"/><stop offset="1" stop-color="#E6D7BC"/></linearGradient></defs>')
    g += f'<rect width="{w}" height="{h}" fill="url(#bgwall)"/>'
    sc = '<g filter="url(#bgblur)" opacity=".55">'
    sc += f'<rect x="0" y="70" width="{w}" height="180" fill="#C99459"/><rect x="0" y="70" width="{w}" height="6" fill="#DDB07A"/><rect x="0" y="118" width="{w}" height="5" fill="#A8743C"/>'
    for i in range(13):
        x = 6 + i * 31
        sc += f'<path d="M{x} 116V92a11 11 0 0 1 22 0V116Z" fill="#E3BC62"/><path d="M{x+3} 114V93a8 8 0 0 1 16 0V114Z" fill="#F4DFA8"/>'
    for x in (40, 150, 260, 370):
        sc += f'<path d="M{x-18} 250V160a18 18 0 0 1 36 0V250Z" fill="#8E1A2A"/>' if x in (40, 370) else f'<path d="M{x-14} 250V158a14 14 0 0 1 28 0V250Z" fill="#E3BC62"/><path d="M{x-11} 248V159a11 11 0 0 1 22 0V248Z" fill="#F4DFA8"/>'
    sc += '</g>'
    g += sc + f'<rect x="0" y="250" width="{w}" height="{h-250}" fill="#D9C6A6"/><rect x="0" y="250" width="{w}" height="3" fill="#C4AE89"/>'
    for k, x in enumerate(stands):
        g += (f'<path d="M{x-14} {h}L{x} {h-14}L{x+14} {h}Z" fill="{S["goldS"]}"/><rect x="{x-1.8}" y="96" width="3.6" height="{h-108}" fill="{S["gold"]}"/>'
              f'<path d="M{x-9} 96h18l-3 -4h-12z" fill="{S["gold"]}"/><rect x="{x-4}" y="58" width="8" height="34" fill="#FFFFFF"/>' + flame(x, 58, k))
    return g

def abouna_top(head_anim=''):
    return f'{body()}<g>{cloth()}{face()}{crown()}{head_anim}</g>'

def ahand(s, skin=None, shade=None):
    """Abouna's hand at the end of his arm, palm turned in, thumb on top, fingers drawn."""
    g = P(f'M{-6*s} -9Q{8*s} -12 {11*s} -2Q{12*s} 8 {4*s} 11Q{-6*s} 12 {-8*s} 4Z', skin or S['skin'])
    g += P(f'M{2*s} -10Q{9*s} -9 {11*s} -2Q{12*s} 8 {4*s} 11Q{8*s} 2 {5*s} -8Z', shade or S['skinS'])
    g += P(f'M{-4*s} -9Q{4*s} -16 {10*s} -11Q{6*s} -7 {0} -6Z', S['skinS'])
    for y in (0, 4.5):
        g += f'<path d="M{2*s} {y}h{8*s}" stroke="{S["skinD"]}" stroke-width=".8" stroke-linecap="round"/>'
    return g

def offering():
    # Mina's photos (2026-12-04): his hands pass over the breads to choose one, then he lifts the chosen Qorban
    T = 'dur="9s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.12;.24;.34;.46;.72;.86;1" keySplines="' + ';'.join(['.45 0 .25 1'] * 7) + '"'
    dx = [-36, 36, 0, 0, 0, 0, 0, -36]                      # hands sweep over the row of breads, choosing
    ys = [262, 262, 262, 298, 246, 246, 298, 262]           # then down to take the chosen one, up, and back
    by = [298, 298, 298, 298, 246, 246, 298, 298]           # the chosen bread only moves once it is taken
    g = bg()
    g += f'<circle cx="200" cy="150" r="70" fill="#FFE9B0" opacity="0"><animate attributeName="opacity" values="0;0;0;0;.5;.5;0;0" {T}/></circle>'
    a = abouna_top('<animateTransform attributeName="transform" type="rotate" values="6 150 130;6 150 130;6 150 130;5 150 130;-1 150 130;-1 150 130;5 150 130;6 150 130" ' + T + '/>')
    for s in (-1, 1):
        q = lambda x, y: [(150 + 44*s, 236), (150 + 42*s + x, y)]
        fill, shade = (S['robe'], S['robeS']) if s < 0 else (S['robeS'], '#C9C4BA')
        a += arm(q(dx[0], ys[0]), fill, shade, 17, T, [q(x, y) for x, y in zip(dx, ys)])
        cuff = lambda x, y: [(150 + 43*s + x, y - 5), (150 + 42*s + x, y)]
        a += arm(cuff(dx[0], ys[0]), S['gold'], S['goldS'], 17.5, T, [cuff(x, y) for x, y in zip(dx, ys)])
    a += f'<g>{qorban(150, 0, 15)}<animateTransform attributeName="transform" type="translate" values="{";".join(f"0 {y}" for y in by)}" {T}/></g>'
    for s in (-1, 1):
        a += f'<g><g transform="translate({150 + 13*s} 0) scale({.8*s} .8)">{hands.side_grip()}</g><animateTransform attributeName="transform" type="translate" values="{";".join(f"{x} {y}" for x, y in zip(dx, ys))}" {T}/></g>'
    g += f'<g transform="translate(83 4) scale(.78)">{a}</g>'
    # two deacons stand on both sides (Mina's photo, 2026-12-04); a white cloth hangs from the basket they hold
    from gen10 import kiro_body
    sc, kids, kid_arms = .55, '', ''
    for side, cx in ((-1, 84), (1, 316)):
        tx0 = cx - 150 * sc
        tgt = ((200 + 90*side - tx0) / sc, (250 - 60) / sc)
        sh = (178, 160) if side < 0 else (122, 160)
        el = (200, 250) if side < 0 else (100, 250)
        fill, shade = (S['robeS'], '#C9C4BA') if side < 0 else (S['robe'], S['robeS'])
        kids += f'<g transform="translate({tx0:.1f} 60) scale({sc})">{kiro_body()}<g>{kid_head()}</g></g>'
        grip = hands.grip().replace(S['skin'], K['skin']).replace(S['skinS'], K['skinS'])
        kid_arms += (f'<g transform="translate({tx0:.1f} 60) scale({sc})">' + arm([sh, el, tgt], fill, shade, 20)
                     + f'<g transform="translate({tgt[0]:.1f} {tgt[1]:.1f}) rotate({-90*side}) scale(.55)">{grip}</g></g>')
    g += kids
    g += P('M104 252Q100 280 86 300H314Q300 280 296 252Z', '#FFFFFF') + P('M240 252H296Q300 280 314 300H262Q262 276 240 252Z', S['robeS'])
    for d in ('M140 262Q136 284 128 300', 'M200 264V300', 'M260 262Q264 284 272 300'):
        g += f'<path d="{d}" fill="none" stroke="#D9D4CA" stroke-width="1.4"/>'
    g += P('M104 240Q200 226 296 240L284 268Q200 280 116 268Z', '#B98A52') + P('M240 236Q280 236 296 240L284 268Q262 274 240 275Z', '#9C7140')
    for x in range(118, 290, 12):
        g += f'<path d="M{x} 244Q{x+4} 256 {x+2} 268" stroke="#8C6236" stroke-width="1" opacity=".6" fill="none"/>'
    g += P('M108 240Q150 214 200 222Q250 214 292 240Q250 232 200 238Q150 232 108 240Z', '#FFFFFF') + P('M230 220Q270 222 292 240Q262 234 236 236Z', S['robeS'])
    for i, x in enumerate((146, 166, 186, 214, 234, 254)):
        g += qorban(x, 226 - (4 if i in (2, 3) else 0), 14)
    g += kid_arms
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna lifts the chosen Qorban from the basket with both hands">{g}</svg>'

def mom_head():
    g = kid_head(girl=True)
    g += P('M112 98Q108 50 150 44Q192 50 188 98Q190 140 196 176Q150 190 104 176Q110 140 112 98Z', '#FFFFFF', 'opacity="0"')  # placeholder kept invisible
    g += P('M114 104Q110 48 150 42Q190 48 186 104Q184 80 172 66Q150 54 128 66Q116 80 114 104Z', '#FFFFFF')               # white head covering over the hair
    g += P('M114 104Q112 150 106 186L126 180Q124 140 128 100ZM186 104Q188 150 194 186L174 180Q176 140 172 100Z', '#FFFFFF')
    g += P('M170 60Q186 70 186 104Q190 150 194 186L180 182Q182 120 170 60Z', '#E4E0D8')
    return g

def incense():
    T = 'dur="2.6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"'
    PX, PY, L, SW = 192, 204, 50, [-12, 30, -12]
    g = '<defs><filter id="soft2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>' + bg()
    # pew with a mother in a white head covering and her son, watching
    g += f'<g transform="translate(-48 66) scale(.62)">{mom_head()}' + P('M106 176Q150 160 194 176L206 300H94Z', '#8FA3C0') + '</g>'
    g += f'<g transform="translate(36 120) scale(.5)">{kid_head()}' + P('M112 150Q150 138 188 150L198 260H102Z', '#E3B654') + '</g>'
    g += P('M0 232H134V300H0Z', '#8A5A34') + P('M0 232H134V240H0Z', '#A9744A') + P('M96 232H134V300H96Z', '#744A2A')
    # Abouna, with his arm reaching forward to the pivot of the censer
    a = abouna_top('<animateTransform attributeName="transform" type="rotate" values="0 150 130;-3 150 130;0 150 130" ' + T + '/>')
    g += f'<g transform="translate(140 18) scale(.82)">{a}</g>'
    # the censer hangs from his fingers; hand and censer move together
    c = ''
    for dx in (-8, 0, 8):
        c += f'<path d="M0 0L{dx} {L-8}" stroke="{S["goldS"]}" stroke-width="1.2" stroke-dasharray="2.2 1.4"/>'
    for y in (14, 28, 42):
        c += f'<circle cx="{-8*y/(L-8):.1f}" cy="{y}" r="2" fill="{S["gold"]}"/><circle cx="{8*y/(L-8):.1f}" cy="{y+6}" r="2" fill="{S["gold"]}"/>'
    y = L - 8
    c += P(f'M-12 {y+10}Q-12 {y-4} 0 {y-6}Q12 {y-4} 12 {y+10}Z', S['gold']) + P(f'M4 {y-5}Q12 {y-4} 12 {y+10}H4Z', S['goldS'])
    c += ''.join(f'<circle cx="{k}" cy="{y+5}" r="1.4" fill="{S["goldS"]}"/>' for k in (-6, 0, 6)) + ccross(0, y - 10, 4.4, S['gold'])
    c += P(f'M-15 {y+10}H15L12 {y+26}Q0 {y+33} -12 {y+26}Z', '#E2B04A') + P(f'M3 {y+10}H15L12 {y+26}Q8 {y+29} 3 {y+30}Z', S['goldS'])
    c += f'<ellipse cx="-6" cy="{y+18}" rx="2.6" ry="4.4" fill="{S["goldL"]}"/>' + P(f'M-5 {y+31}h10l-2 5h-6z', S['goldS'])
    hnd = ''
    g += (f'<g transform="translate({PX} {PY})"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" {T}/>'
          f'<g>{c}<animateTransform attributeName="transform" type="rotate" values="{";".join(str(v) for v in SW)}" {T}/></g>{hnd}</g></g>')
    # his arm and fist, in Abouna's own units (group below matches his drawing); the fist grips the chain ring
    from limbs import limb
    lx, ly = (PX - 140) / .82, (PY - 18) / .82
    fr = [((116, 172), (118, 246), (lx + 25.5, ly + dd / .82)) for dd in (0, -6, 0)]
    g += f'<g transform="translate(140 18) scale(.82)">' + limb(fr, 'side', 1, T, 22, fill=S['robe'], shade=S['robeS']) + '</g>'
    # smoke rolls up from where the censer swings
    import math
    sm = ''
    for i in range(10):
        a_ = math.radians(SW[0] + (SW[1] - SW[0]) * (0.5 - 0.5*math.cos(math.pi * (i % 5) / 4)))
        x = PX - (L + 20) * math.sin(a_); y0 = PY + (L + 20) * math.cos(a_) - 8
        dx, dy, r0, r1, dur = -16 - 10*(i % 3), -112 - 12*(i % 4), 7 + i % 3, 26 + 4*(i % 3), 5.2
        b = f'begin="{-i*dur/10:.2f}s" dur="{dur}s" repeatCount="indefinite"'
        sm += (f'<circle cx="{x:.1f}" cy="{y0:.1f}" r="{r0}" fill="#F8F6F2" opacity="0">'
               f'<animate attributeName="cy" values="{y0:.1f};{y0+dy:.1f}" {b} calcMode="spline" keyTimes="0;1" keySplines=".2 .6 .4 1"/>'
               f'<animate attributeName="cx" values="{x:.1f};{x+dx/2:.1f};{x+dx:.1f}" {b}/><animate attributeName="r" values="{r0};{r1}" {b}/>'
               f'<animate attributeName="opacity" values="0;.92;.65;0" keyTimes="0;.12;.6;1" {b}/></circle>')
    g += f'<g filter="url(#soft2)"><g transform="translate(2 2)" opacity=".35">{sm.replace("#F8F6F2", "#BFB4A2")}</g>{sm}</g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna swings the gold censer toward the people and white incense smoke rolls up">{g}</svg>'

def fraction():
    T = 'dur="8s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.18;.38;.62;.82;1" keySplines="' + ';'.join(['.45 0 .25 1'] * 5) + '"'
    g = P('M0 0H400V300H0Z', '#8E1A2A') + ''.join(f'<path d="M{i*48} 0v300" stroke="#7A1424" stroke-width="2" opacity=".6"/>' for i in range(9))
    g += P('M260 0H400V92Q330 110 260 78Z', '#F4EEE2') + ''.join(f'<circle cx="{268 + i*16}" cy="{84 + (i % 2)*6}" r="6" fill="none" stroke="#DDD4C4" stroke-width="1.4"/>' for i in range(9))
    g += '<ellipse cx="205" cy="206" rx="150" ry="62" fill="#9EA5B0"/><ellipse cx="205" cy="198" rx="148" ry="58" fill="#DDE1E7"/><ellipse cx="205" cy="204" rx="110" ry="40" fill="#C6CBD4"/><ellipse cx="150" cy="182" rx="44" ry="9" fill="#FFFFFF" opacity=".55"/>'
    for (x, y) in ((196, 160), (206, 158), (201, 166), (210, 164)):
        g += (f'<circle cx="{x}" cy="{y}" r="2.6" fill="#E7B472" opacity="0"><animate attributeName="cy" values="{y};{y};{y};{y+42};{y+42};{y}" {T}/>'
              f'<animate attributeName="opacity" values="0;0;1;1;0;0" {T}/></circle>')
    for s in (-1, 1):
        moves = [0, 0, 24*s, 24*s, 0, 0]
        # one half of the Qorban, cut edge facing the middle
        half = (f'<clipPath id="h{s+1}"><rect x="{0 if s > 0 else -40}" y="-40" width="40" height="80"/></clipPath>'
                f'<g clip-path="url(#h{s+1})">{qorban(0, 0, 30)}</g>' + P(f'M{s*2} -29L{s*6} -16L{s*3} -4L{s*7} 8L{s*2} 20L{s*5} 29H0V-29Z', '#F1CD94'))
        hnd = f'<g transform="translate({28*s} 0) scale({1.1*s} 1.1)">{hands.side_grip()}</g>'
        wy = lambda m: 152 - abs(m)/6
        sq = lambda m: [(205 + s*160 + m*.3, 330), (205 + s*60 + m, wy(m) + 4)]
        g += arm(sq(0), S['robe'] if s < 0 else S['robeS'], '#C9C4BA', 34, T, [sq(m) for m in moves])
        cq = lambda m: [(205 + s*70 + m, wy(m) + 16), (205 + s*60 + m, wy(m) + 4)]
        g += arm(cq(0), S['gold'], S['goldS'], 36, T, [cq(m) for m in moves])
        g += (f'<g transform="translate(205 150)"><g>{half}{hnd}'
              f'<animateTransform attributeName="transform" type="translate" values="{";".join(f"{m} {-abs(m)/6:.1f}" for m in moves)}" {T}/></g></g>')
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" style="overflow:hidden" role="img" aria-label="Abouna\'s hands break the Qorban in two over the silver paten">{g}</svg>'

def haikal():
    svg = gen5.curtain()
    svg = re.sub(r'stroke="%s"' % re.escape(gen5.O), 'stroke="#B98A4A"', svg)
    svg = svg.replace('h5door', 'h11door')
    return svg.replace('role="img"', 'style="overflow:hidden" role="img"', 1)
