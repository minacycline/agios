# Adult hands in the new smooth style (2026-12-04, after Mina: "priest hands don't look good").
# Each hand is built from a palm, four separate fingers with knuckle creases, and a thumb, with a shadow side.
# Coordinates are for a hand about 30 units long; place with translate/scale/rotate.
from gen9 import S, P

SK, SS, SD, NAIL = S['skin'], S['skinS'], S['skinD'], '#E4B79A'

def _line(d, w=.9, c=None, op=1):
    return f'<path d="{d}" fill="none" stroke="{c or SD}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'

def grip():
    """A fist closed around something upright that passes through x=0 (a cross handle, a ring, a chain).
    The back of the hand faces us, the wrist is on the left, the thumb wraps over the top."""
    g = P('M-30 -8Q-18 -15 -6 -13L-5 13Q-17 16 -30 10Z', SK)                         # back of the hand
    g += P('M-30 4Q-18 9 -5 7L-5 13Q-17 16 -30 10Z', SS)
    g += _line('M-22 -9Q-16 -6 -12 -10M-23 0Q-17 2 -12 -1', .7, SS)                   # tendons, soft
    for i, (y, x1) in enumerate(((-11, 9), (-4.6, 10), (1.8, 9.4), (8, 6.6))):         # curled fingers, index on top
        h = 6.2 if i < 3 else 5.4
        g += f'<rect x="-8" y="{y}" width="{x1 + 8}" height="{h}" rx="{h/2}" fill="{SK}"/>'
        g += f'<rect x="{x1 - 4}" y="{y}" width="4" height="{h}" rx="{h/2}" fill="{SS}"/>'       # rounded shadow on the curl
        g += _line(f'M{x1 - 5.6} {y + 1.2}v{h - 2.4}', .8)                                      # middle knuckle crease
        if i: g += _line(f'M-6 {y}H{x1 - 2}', .7, SD, .7)                                       # gap between fingers
    g += P('M-20 -12Q-10 -21 4 -17Q8 -14.5 5 -12Q-4 -12.5 -11 -6Z', SK)               # thumb over the top
    g += P('M-2 -17.6Q4 -17.4 6 -14.6Q6 -12.6 3 -12.2Z', SS) + P('M0 -16.4Q3.6 -16.6 4.6 -14.4Q3 -13.6 0.6 -14Z', NAIL)
    g += _line('M-11 -6Q-4 -12.6 5 -12', .8)
    return g

def open_hand():
    """A relaxed hand hanging down, palm toward the body, fingers together and gently curved. Wrist at (0,0)."""
    g = ''
    for x, ln, c in ((-6, 17, SK), (-2, 19.5, SK), (2, 18.5, SS), (5.8, 15, SS)):     # long fingers, slight curl inward
        g += P(f'M{x-2.2} 11L{x-2.4} {11+ln-2.2}Q{x-.4} {11+ln+.8} {x+1.8} {11+ln-2.6}L{x+2.2} 11Z', c)
        g += _line(f'M{x-1.4} {11+ln*.5:.1f}h2.8', .55, SD, .7)
        g += P(f'M{x-1.4} {11+ln-3}Q{x-.4} {11+ln-.2} {x+1.2} {11+ln-3.2}Z', NAIL)
    for x in (-4, 0, 3.9):
        g += _line(f'M{x} 14V27', .6, SD, .55)
    g += P('M-8 0Q-9 7 -8.2 12.6Q0 14.6 8 12.6Q9 6 8 0Z', SK) + P('M2.4 0H8Q9 6 8 12.6Q5 13.6 2.4 13.8Q4 7 2.4 0Z', SS)
    g += P('M-7.6 3Q-12.6 8 -13 15Q-12.4 18.6 -10 17.6Q-8.8 12 -6.4 9.4Z', SK)            # thumb, forward
    g += P('M-12.8 14.6Q-12.6 18 -10.2 17.4Q-10 15.4 -11.2 14.2Z', NAIL)
    return g

def side_grip():
    """A hand holding the side of something round (the Qorban): fingers in front curling toward the middle (to the
    left), thumb on top. The wrist is on the right; mirror with scale(-1 1) for the other side."""
    g = P('M30 -10Q18 -13 6 -9L6 11Q18 14 30 10Z', SK) + P('M30 2Q18 6 6 6L6 11Q18 14 30 10Z', SS)
    for i, (y, x0) in enumerate(((-8, -6), (-2.4, -8), (3.2, -7), (8.6, -3))):
        h = 6.2 if i < 3 else 5.4
        g += f'<rect x="{x0}" y="{y}" width="{12 - x0}" height="{h}" rx="{h/2}" fill="{SK if i < 2 else SS}"/>'
        g += P(f'M{x0 + .6} {y + 1}Q{x0 + 2.6} {y + h/2} {x0 + .6} {y + h - 1}Q{x0 + 3.4} {y + h/2} {x0 + .6} {y + 1}Z', NAIL)
        g += _line(f'M{x0 + 6} {y + 1}v{h - 2}', .7)
    g += P('M18 -11Q8 -18 -6 -15Q-9 -13 -6 -11Q4 -11 10 -7Z', SK) + P('M-2 -15.6Q-7.6 -15.4 -7 -12.4Q-5 -11.2 -2 -12Z', NAIL)
    g += _line('M10 -7Q2 -10.6 -6 -11', .8)
    return g
