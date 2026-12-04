# Kiro in the deacon tonia from Mina's second picture (2026-12-04): white tonia, deep red sash over both shoulders and around the waist with gold crosses: white robe, cream embroidered collar band with gold and red
# motifs, a large gold-and-red Coptic cross on the chest with scrollwork below it, crosses on the upper sleeves,
# embroidered cuff bands. A boy's cartoon face, no beard.
from gen2 import SPL, keys
from gen3 import ccross
from gen4 import quatrefoil, C as P
K = dict(robe='#FFFFFF', robe2='#ECEAE6', band='#F5EBD3', gold='#D4A23A', gold2='#A97A1E', red='#8E1A2A', ink='#4A2A16', skin='#C98E62', skinS='#AE7550', hair='#2B211C')
O = K['ink']

def motifs(path_pts, r=4):
    g = ''
    for i, (x, y) in enumerate(path_pts):
        if i % 2 == 0: g += f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" rx="1.5" fill="none" stroke="{K["red"]}" stroke-width="1.6"/>'
        else: g += f'<path d="M{x-r} {y}q{r} {-r*1.6:.1f} {2*r} 0q{-r} {r*1.6:.1f} {-2*r} 0z" fill="{K["gold"]}"/>'
    return g

def cuff(x, y, w):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="14" fill="{K["band"]}" stroke="{K["gold"]}" stroke-width="1.6"/>'
            + motifs([(x + 8 + i * 12, y + 7) for i in range(int((w - 8) // 12))], 3.4))

def kiro_deacon(cymbals=False):
    g = f'<rect width="300" height="420" fill="#E9D3A3"/><path d="M50 420V150a100 100 0 0 1 200 0v270" fill="#FBF4E4"/>'
    g += f'<rect width="300" height="14" fill="{K["red"]}"/>' + ''.join(ccross(13 + i * 26, 7, 4, K['gold']) for i in range(12))
    b = ''
    # robe and wide sleeves
    b += f'<path d="M96 196Q104 170 150 166Q196 170 204 196L222 410H78Z" fill="{K["robe"]}" stroke="{O}" stroke-width="2"/>'
    b += f'<path d="M120 230L112 410H124Z" fill="{K["robe2"]}"/><path d="M180 230L188 410H176Z" fill="{K["robe2"]}"/>'
    for s in ((-1, 1) if not cymbals else ()):
        x0 = 150 + 50 * s
        b += f'<path d="M{x0} 182Q{x0 + 30*s} 230 {x0 + 34*s} 300L{x0 + 4*s} 308Q{x0 - 2*s} 250 {x0 - 10*s} 214Z" fill="{K["robe"]}" stroke="{O}" stroke-width="1.8"/>'
        b += ccross(x0 + 20 * s, 222, 8, K['gold'])
        b += f'<path d="M{x0 + 34*s} 292L{x0 + 4*s} 299" stroke="{K["gold"]}" stroke-width="3"/>'
    # the deacon's deep red sash: over both shoulders and down to the hem, with a band around the waist; gold edges, gold crosses
    for x0, x1 in ((116, 140), (160, 184)):
        b += f'<path d="M{x0+4} 172L{x1} 174L{x1+4} 410H{x0-2}Z" fill="{K["red"]}" stroke="{K["gold"]}" stroke-width="2.2"/>'
        for y in (196, 290, 320, 350, 380):
            b += ccross((x0 + x1) / 2 + (y - 172) * .01, y, 6, K['gold'])
    b += f'<path d="M100 234Q150 242 200 234L202 262Q150 270 98 262Z" fill="{K["red"]}" stroke="{K["gold"]}" stroke-width="2.2"/>'
    for x in (116, 150, 184):
        b += ccross(x, 249, 7.5, K['gold'])
    b += f'<path d="M134 172Q150 184 166 172" fill="none" stroke="{K["gold"]}" stroke-width="2.4"/>'
    if not cymbals:
        # hands folded in front
        b += f'<path d="M130 316Q128 330 142 334Q150 336 158 334Q172 330 170 316Q160 310 150 314Q140 310 130 316Z" fill="{K["skin"]}" stroke="{O}" stroke-width="1.5"/>'
    else:
        # the deacon's hand cymbals for the Hitens: Kiro's arms swing in and the two bronze discs meet on the beat.
        # Sleeves follow the hands; fingers grip each cymbal from behind, as in Mina's photo.
        beat = 'dur="1.2s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.18;.5;1" keySplines=".5 0 .5 1;.2 0 .4 1;.4 0 .6 1"'
        for s in (-1, 1):
            pos = [(150 + 40*s, 292), (150 + 40*s, 292), (150 + 13*s, 296), (150 + 40*s, 292)]
            def arm(hx, hy):
                sx, sy = 150 + 50*s, 184
                return (f'M{sx} {sy}Q{sx + 26*s} {(sy+hy)/2:.1f} {hx + 10*s} {hy - 10}L{hx + 2*s} {hy + 12}'
                        f'Q{sx - 2*s} {(sy+hy)/2 + 10:.1f} {sx - 18*s} {sy + 26}Z')
            vals = [arm(*q) for q in pos]
            b += f'<path d="{vals[0]}" fill="{K["robe"]}" stroke="{O}" stroke-width="1.8"><animate attributeName="d" values="{keys(vals)}" {beat}/></path>'
            # cymbal seen from the side (a narrow bronze disc) with the hand holding it from the outside
            cym = (f'<path d="M{8*s} 4Q{18*s} -10 {12*s} -26" fill="none" stroke="{K["gold"]}" stroke-width="2"/>'
                   f'<path d="M{6*s} 2Q{22*s} 0 {20*s} 10Q{10*s} 18 {4*s} 12Z" fill="{K["skin"]}" stroke="{O}" stroke-width="1.4"/>'
                   f'<ellipse cx="0" cy="0" rx="7" ry="27" fill="#9A7440" stroke="#5E4220" stroke-width="1.6"/><ellipse cx="{-2*s}" cy="0" rx="3.2" ry="12" fill="#C9A35C"/>'
                   f'<path d="M{2*s} -6Q{12*s} -8 {14*s} 2Q{12*s} 8 {4*s} 6" fill="{K["skin"]}" stroke="{O}" stroke-width="1.3"/>')
            b += f'<g>{cym}<animateTransform attributeName="transform" type="translate" values="{keys([f"{x} {y}" for x, y in pos])}" {beat}/></g>'
        b += (f'<g opacity="0"><circle cx="150" cy="296" r="30" fill="none" stroke="{K["gold"]}" stroke-width="2"/><circle cx="150" cy="296" r="40" fill="none" stroke="{K["gold"]}" stroke-width="1.2"/>'
              f'<animate attributeName="opacity" values="0;0;.9;0;0" keyTimes="0;.18;.22;.55;1" dur="1.2s" repeatCount="indefinite"/></g>')
    # head: a boy's face, short hair
    h = f'<rect x="140" y="150" width="20" height="22" rx="6" fill="{K["skin"]}" stroke="{O}" stroke-width="1.4"/>'
    h += f'<path d="M150 72C124 72 114 92 115 116C116 140 130 158 150 160C170 158 184 140 185 116C186 92 176 72 150 72Z" fill="{K["skin"]}" stroke="{O}" stroke-width="1.8"/>'
    for x, s in ((114, 1), (186, -1)):
        h += f'<path d="M{x} 110q{-8*s} 2 {-6*s} 16q{1*s} 6 {7*s} 4z" fill="{K["skin"]}" stroke="{O}" stroke-width="1.5"/>'
    h += f'<path d="M115 110C112 82 130 66 152 66C176 66 190 84 185 110Q178 92 160 88Q146 96 128 92Q120 98 115 110Z" fill="{K["hair"]}" stroke="{O}" stroke-width="1.4"/>'
    for x in (136, 164):
        h += (f'<g><path d="M{x-10} 118Q{x} 108 {x+10} 118Q{x} 125 {x-10} 118Z" fill="#FBF7F0" stroke="{O}" stroke-width="1.5"/><circle cx="{x}" cy="117.5" r="4.4" fill="#3A2416"/><circle cx="{x}" cy="117.5" r="2" fill="#120B07"/><circle cx="{x+1.5}" cy="116" r="1" fill="#fff"/>'
              f'<path d="M{x-11} 118Q{x} 107 {x+11} 118Q{x} 108 {x-11} 118Z" fill="{K["skin"]}"><animate attributeName="d" values="M{x-11} 118Q{x} 107 {x+11} 118Q{x} 108 {x-11} 118Z;M{x-11} 118Q{x} 107 {x+11} 118Q{x} 108 {x-11} 118Z;M{x-11} 118Q{x} 107 {x+11} 118Q{x} 126 {x-11} 118Z;M{x-11} 118Q{x} 107 {x+11} 118Q{x} 108 {x-11} 118Z;M{x-11} 118Q{x} 107 {x+11} 118Q{x} 108 {x-11} 118Z" keyTimes="0;.9;.94;.98;1" dur="4.8s" repeatCount="indefinite"/></path></g>')
        h += f'<path d="M{x-9} 105Q{x} 100 {x+9} 104" fill="none" stroke="{K["hair"]}" stroke-width="2.6" stroke-linecap="round"/>'
    h += f'<path d="M150 120Q148 130 146 132Q150 135 154 132" fill="none" stroke="{K["skinS"]}" stroke-width="1.6" stroke-linecap="round"/>'
    h += f'<path d="M139 141Q150 150 161 141" fill="none" stroke="#7A3B2C" stroke-width="2.2" stroke-linecap="round"/>'
    h += f'<circle cx="126" cy="134" r="6" fill="#E08C7A" opacity=".35"/><circle cx="174" cy="134" r="6" fill="#E08C7A" opacity=".35"/>'
    b += f'<g>{h}<animateTransform attributeName="transform" type="rotate" values="0 150 170;2 150 170;0 150 170;-2 150 170;0 150 170" dur="8s" repeatCount="indefinite"/></g>'
    g += f'<g transform="translate(0 6)">{b}<animateTransform attributeName="transform" type="translate" values="0 6;0 4;0 6" dur="4s" repeatCount="indefinite"/></g>'
    return f'<svg viewBox="0 0 300 420" width="100%" height="100%" role="img" aria-label="Kiro in his white deacon tonia with the embroidered collar, chest cross and cuffs">{g}</svg>'
