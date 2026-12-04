# One way to draw Abouna's arms and hands in every scene (2026-12-04, after Mina: "hands are all over the place").
# Rules: the hand is life size next to his face (about as long as his face), it always sits on the end of its sleeve
# and turns with the forearm, and the gold cuff is a straight band across the wrist, not a ball.
import math
import re
from gen9 import S, P
from gen10 import arm
import hands

SK, SS, SD, NAIL = S['skin'], S['skinS'], S['skinD'], '#E4B79A'
HAND = 1.15          # open hands: about 36 units long, like his face
FIST = .85           # fists: about 20 units across, like the sleeve end

def _ang(el, wr):
    return math.degrees(math.atan2(wr[1] - el[1], wr[0] - el[0]))

def grip_up():
    """A fist around an upright handle with the forearm below it (a hand cross, a candle): the back of the hand faces
    us, the fingers wrap across in four bands, the thumb crosses over the top. Wrist at (0,0), the fist above it.
    The handle runs straight up through x=0; draw it before the fist."""
    g = P('M-10 0L-11 -15Q0 -18 11 -15L10 0Z', SK) + P('M3 0L4 -16Q9 -16 11 -15L10 0Z', SS)
    for i, y in enumerate((-37, -31.4, -25.8, -20.2)):
        g += f'<rect x="-12" y="{y}" width="24" height="5.6" rx="2.8" fill="{SK if i < 3 else SS}"/>'
        g += f'<rect x="8" y="{y}" width="4" height="5.6" rx="2.8" fill="{SS}"/><path d="M6 {y+1.2}v3.2" stroke="{SD}" stroke-width=".8" stroke-linecap="round"/>'
        if i: g += f'<path d="M-10 {y}H9" stroke="{SD}" stroke-width=".7" opacity=".7"/>'
    g += P('M-12 -17Q-17 -30 -7 -39Q1 -41.5 6 -37.6Q2 -34 -4 -33.4Q-8 -27 -7 -17Z', SK)
    g += P('M1 -40.6Q5.6 -40.4 6 -37.6Q4 -36 1.4 -36.4Z', NAIL) + f'<path d="M-7 -17Q-8 -27 -4 -33.4" fill="none" stroke="{SD}" stroke-width=".8"/>'
    return g

def cuff(el, wr, width, T=None, frames=None):
    """Gold band across the wrist: a short straight piece along the forearm with square ends."""
    def d(e, w):
        a = math.atan2(w[1] - e[1], w[0] - e[0])
        bx, by = w[0] - 11 * math.cos(a), w[1] - 11 * math.sin(a)
        return f'M{bx:.1f} {by:.1f}L{w[0]:.1f} {w[1]:.1f}'
    an = f'<animate attributeName="d" values="{";".join(d(e, w) for e, w in frames)}" {T}/>' if frames else ''
    return (f'<path d="{d(el, wr)}" stroke="{S["goldS"]}" stroke-width="{width + 2}" fill="none">{an}</path>'
            f'<path d="{d(el, wr)}" stroke="{S["gold"]}" stroke-width="{width}" fill="none" transform="translate(-.6 -.6)">{an}</path>'
            f'<path d="{d(el, wr)}" stroke="{S["goldL"]}" stroke-width="{width - 8}" stroke-dasharray="2 3" fill="none">{an}</path>')

def _norm(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1
    return (-dy / L, dx / L), (dx / L, dy / L)

def sleeve_shapes(sh, el, wr, w0, w1, w2, side=1):
    """One whole sleeve: upper arm, round elbow, forearm flared open at the wrist. Returned as pieces that are first
    all stroked (one thin outline around the whole arm, open at the shoulder) and then all filled white, so the arm
    is a single continuous shape with no internal seams."""
    n0, _ = _norm(sh, el)
    n2, u2 = _norm(el, wr)
    P_ = lambda p, n, w: (p[0] + n[0] * w / 2, p[1] + n[1] * w / 2)
    f = lambda p: f'{p[0]:.1f} {p[1]:.1f}'
    r = w1 / 2
    up = f'M{f(P_(sh, n0, w0))}L{f(P_(el, n0, w1))}L{f(P_(el, n0, -w1))}L{f(P_(sh, n0, -w0))}Z'
    up_edges = f'M{f(P_(sh, n0, w0))}L{f(P_(el, n0, w1))}M{f(P_(sh, n0, -w0))}L{f(P_(el, n0, -w1))}'
    elbow = f'M{el[0] - r:.1f} {el[1]:.1f}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0Z'
    fo = f'M{f(P_(el, n2, w1))}L{f(P_(wr, n2, w2))}L{f(P_(wr, n2, -w2))}L{f(P_(el, n2, -w1))}Z'
    wc = w2 * .92
    q = (wr[0] - u2[0] * 12, wr[1] - u2[1] * 12)
    cuffp = f'M{f(P_(q, n2, wc))}L{f(P_(wr, n2, w2))}L{f(P_(wr, n2, -w2))}L{f(P_(q, n2, -wc))}Z'
    mq = ((q[0] + wr[0]) / 2, (q[1] + wr[1]) / 2)
    braid = f'M{f(P_(mq, n2, w2 * .9))}L{f(P_(mq, n2, -w2 * .9))}'
    return up, up_edges, elbow, fo, cuffp, braid

UP0, UP1 = '<!--U-->', '<!--/U-->'

def layer_fix(svg):
    """Move every upper-arm piece to just behind the front panel (where body() leaves its marker), so the shoulders
    sit under the panel and the robe, and only the forearms come in front. Without a marker, nothing moves."""
    ups = re.findall(re.escape(UP0) + r'(.*?)' + re.escape(UP1), svg, flags=re.S)
    if '<!--UPPERS-->' not in svg:
        return svg.replace(UP0, '').replace(UP1, '')
    svg = re.sub(re.escape(UP0) + r'.*?' + re.escape(UP1), '', svg, flags=re.S)
    return svg.replace('<!--UPPERS-->', ''.join(ups), 1)

def limb(frames, kind, side, T=None, width=22, fill=None, shade=None, extra='', cape=None, cape_s=None):
    """frames: list of (shoulder, elbow, wrist) keyframes (one item means it holds still).
    kind: 'open' (fingers along the forearm), 'fist' (closed around an upright handle, extra is drawn first, at the
    handle) or 'side' (standard fist with the wrist to the side and a vertical handle at x=+18, for chains).
    side: -1 for the arm on the viewer's left, +1 on the right (mirrors the thumb)."""
    fill = fill or (S['robe'] if side < 0 else S['robeS'])
    shade = shade or (S['robeS'] if side < 0 else '#C9C4BA')
    moving = len(frames) > 1 and T
    sh, el, wr = frames[0]
    # Mina's vestment photos (2026-12-04): the arms are the white tonia's own wide sleeves, tapered at the shoulder
    # and flared open at the wrist, with an embroidered gold band at the end and a small gold cross on the upper arm.
    # Both sleeves are white; the side facing down is in soft shade (no more grey arm).
    w0, w1, w2 = width * 1.1, width * 1.1, width * 1.5
    # the arm hangs from the outer shoulder, beside the front panel, so nothing has to be layered
    frames = [((f[0][0] + side * 18, f[0][1] - 2), f[1], f[2]) for f in frames]
    shapes = [sleeve_shapes(f[0], f[1], f[2], w0, w1, w2, side) for f in frames]
    def path(i, fill_, extra_=''):
        an = f'<animate attributeName="d" values="{";".join(x[i] for x in shapes)}" {T}/>' if moving else ''
        return f'<path d="{shapes[0][i]}" {fill_} {extra_}>{an}</path>'
    LINE = f'stroke="#CFC9BE" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="butt"'
    g = path(1, 'fill="none"', LINE) + path(2, 'fill="none"', LINE) + path(3, 'fill="none"', LINE)
    W = f'fill="{S["robe"]}"'
    g += path(0, W) + path(2, W) + path(3, W)
    mid = [((f[0][0] + f[1][0]) / 2, (f[0][1] + f[1][1]) / 2) for f in frames]
    orn = (f'<g transform="scale(.9)">' + ''.join(f'<g transform="rotate({r})"><path d="M0 -3L3 -7L0 -11L-3 -7Z" fill="{S["gold"]}"/></g>' for r in (0, 90, 180, 270))
           + f'<circle r="2.2" fill="{S["goldS"]}"/></g>')
    if moving:
        g += f'<g>{orn}<animateTransform attributeName="transform" type="translate" values="{";".join(f"{x:.1f} {y:.1f}" for x, y in mid)}" {T}/></g>'
    else:
        g += f'<g transform="translate({mid[0][0]:.1f} {mid[0][1]:.1f})">{orn}</g>'
    g += path(4, f'fill="{S["gold"]}"') + path(5, 'fill="none"', f'stroke="{S["goldL"]}" stroke-width="1.4" stroke-dasharray="2 2"')
    if kind == 'open':
        inner = f'<g transform="scale({-side * HAND} {HAND})">{hands.open_hand()}</g>'
        rot = [(_ang(f[1], f[2]) - 90) for f in frames]
    elif kind == 'fist':
        inner = f'{extra}<g transform="scale({-side * FIST} {FIST})">{grip_up()}</g>'
        rot = [(_ang(f[1], f[2]) + 90) for f in frames]
    else:
        inner = f'{extra}<g transform="scale({-side * FIST} {FIST}) translate(30 0)">{hands.grip()}</g>'
        rot = [0 for f in frames]
    rot_an = (f'<animateTransform attributeName="transform" type="rotate" values="{";".join(f"{r:.1f}" for r in rot)}" {T}/>' if moving else '')
    pos_an = (f'<animateTransform attributeName="transform" type="translate" values="{";".join(f"{f[2][0]:.1f} {f[2][1]:.1f}" for f in frames)}" {T}/>' if moving else '')
    if moving:
        g += f'<g><g>{inner}{rot_an}</g>{pos_an}</g>'
    else:
        g += f'<g transform="translate({wr[0]:.1f} {wr[1]:.1f}) rotate({rot[0]:.1f})">{inner}</g>'
    return g
