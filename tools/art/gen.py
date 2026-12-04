# Draws the three look options (same scenes, different style) as SVG strings.
import math
S = {
 'A': dict(name='Storybook', bg='#FFF6E8', wall='#F3E3C7', wall2='#EAD3AE', ink='none', sw=0, skin='#C98E62', skin2='#B67A50', beard='#3B302B', robe='#FFFDF8', robe2='#EDE6DA',
           stole='#D9A441', cross='#B3262E', wood='#7A4B2A', wood2='#5E3920', curtain='#A3242C', curtain2='#7E1A21', gold='#E2B13C', cloth='#FFFFFF', bread='#D9A15F', bread2='#B5793A',
           text='#3A2A1E', grad=False, line=False),
 'B': dict(name='Soft painted', bg='#1E2647', wall='#2B355E', wall2='#222B4F', ink='none', sw=0, skin='#C98E62', skin2='#9E6843', beard='#2E2724', robe='#F7F3EA', robe2='#CFC7B8',
           stole='#E0B248', cross='#B3262E', wood='#6B4026', wood2='#4A2B18', curtain='#A3242C', curtain2='#6E141A', gold='#F2C14E', cloth='#F6F3EC', bread='#D6A062', bread2='#A86C34',
           text='#F4EEDF', grad=True, line=False),
 'C': dict(name='Coptic line art', bg='#141B38', wall='#141B38', wall2='#141B38', ink='#E8C25A', sw=2.2, skin='#2A2F52', skin2='#2A2F52', beard='#20264A', robe='#1C2346', robe2='#1C2346',
           stole='#1C2346', cross='#E8C25A', wood='#1C2346', wood2='#1C2346', curtain='#3A1D2E', curtain2='#3A1D2E', gold='#E8C25A', cloth='#1C2346', bread='#2A2F52', bread2='#2A2F52',
           text='#F4E3B0', grad=False, line=True),
}
def st(o, fill, stroke=None, sw=None):
    s = o['ink'] if o['line'] else (stroke or 'none'); w = o['sw'] if o['line'] else (sw or 0)
    return f'fill="{fill}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def defs(o, p):
    if not o['grad']: return ''
    return (f'<defs><radialGradient id="{p}sk" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#E2A97C"/><stop offset="1" stop-color="{o["skin2"]}"/></radialGradient>'
            f'<linearGradient id="{p}rb" x1="0" x2="1"><stop offset="0" stop-color="{o["robe2"]}"/><stop offset=".45" stop-color="{o["robe"]}"/><stop offset="1" stop-color="{o["robe2"]}"/></linearGradient>'
            f'<radialGradient id="{p}br" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#E9BC80"/><stop offset="1" stop-color="{o["bread2"]}"/></radialGradient>'
            f'<radialGradient id="{p}gl" r="50%"><stop offset="0" stop-color="#FFE7A3" stop-opacity=".75"/><stop offset="1" stop-color="#FFE7A3" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{p}cu" x1="0" x2="1"><stop offset="0" stop-color="{o["curtain2"]}"/><stop offset=".5" stop-color="{o["curtain"]}"/><stop offset="1" stop-color="{o["curtain2"]}"/></linearGradient></defs>')
def F(o, p, key):  # fill for a part, gradient when painted
    if o['grad']: return {'skin': f'url(#{p}sk)', 'robe': f'url(#{p}rb)', 'bread': f'url(#{p}br)', 'curtain': f'url(#{p}cu)'}.get(key, o[key])
    return o[key]

def qorban(o, p, cx, cy, r):
    """The Coptic offering bread: a round loaf, a large cross in the middle, twelve small crosses around it."""
    g = f'<g transform="translate({cx} {cy})"><circle r="{r}" {st(o, F(o,p,"bread"), o["bread2"], 1.5)}/>'
    g += f'<circle r="{r*0.72:.1f}" fill="none" stroke="{o["ink"] if o["line"] else o["bread2"]}" stroke-width="{1.2 if not o["line"] else 1.4}"/>'
    a = r * 0.28; b = a * 0.42
    g += f'<path d="M{-b} {-a}h{2*b}v{a-b}h{a-b}v{2*b}h{-(a-b)}v{a-b}h{-2*b}v{-(a-b)}h{-(a-b)}v{-2*b}h{a-b}z" {st(o, o["bread2"] if not o["line"] else "none")}/>'
    for k in range(12):
        t = k * math.pi / 6; x = r * 0.86 * math.cos(t); y = r * 0.86 * math.sin(t); c = r * 0.07
        g += f'<path d="M{x-c:.1f} {y:.1f}h{2*c:.1f}M{x:.1f} {y-c:.1f}v{2*c:.1f}" stroke="{o["ink"] if o["line"] else o["bread2"]}" stroke-width="1.1"/>'
    return g + '</g>'

def priest(o, p, holding=True):
    """Abouna, human proportions: white tonia with small crosses, gold stole, beard, black cap. Draft vestments, to be checked."""
    g = ''
    # robe
    g += f'<path d="M108 132Q150 120 192 132L214 392H86Z" {st(o, F(o,p,"robe"), "#D8D0C2", 1.5)}/>'
    for (x, y) in [(118,190),(182,190),(110,260),(190,260),(104,330),(196,330),(126,360),(174,360)]:
        g += f'<path d="M{x-4} {y}h8M{x} {y-4}v8" stroke="{o["cross"]}" stroke-width="2"/>'
    # stole (patrashil) down the front, with crosses
    g += f'<path d="M138 134L162 134L166 392H134Z" {st(o, o["stole"])}/>'
    for y in (170, 230, 290, 350):
        g += f'<path d="M{150-5} {y}h10M150 {y-5}v10" stroke="{o["cross"] if not o["line"] else o["ink"]}" stroke-width="2.4"/>'
    # neck, head
    g += f'<rect x="141" y="104" width="18" height="22" rx="6" {st(o, F(o,p,"skin"))}/>'
    g += f'<ellipse cx="150" cy="82" rx="24" ry="29" {st(o, F(o,p,"skin"))}/>'
    g += f'<ellipse cx="126" cy="86" rx="4" ry="7" {st(o, F(o,p,"skin"))}/><ellipse cx="174" cy="86" rx="4" ry="7" {st(o, F(o,p,"skin"))}/>'
    # beard and moustache
    g += f'<path d="M127 86Q128 112 140 128Q150 142 160 128Q172 112 173 86Q170 104 160 108Q150 112 140 108Q130 104 127 86Z" {st(o, o["beard"])}/>'
    g += f'<path d="M139 100Q150 95 161 100Q156 104 150 102Q144 104 139 100Z" {st(o, o["beard"])}/>'
    # eyes with a slow blink, brows, nose, mouth
    for x in (140, 160):
        g += (f'<ellipse cx="{x}" cy="80" rx="3.6" ry="2.4" fill="{"#2B201A" if not o["line"] else o["ink"]}">'
              f'<animate attributeName="ry" values="2.4;2.4;0.3;2.4;2.4" keyTimes="0;.9;.93;.96;1" dur="5s" repeatCount="indefinite"/></ellipse>')
        g += f'<path d="M{x-6} 73Q{x} 69 {x+6} 73" fill="none" stroke="{o["beard"] if not o["line"] else o["ink"]}" stroke-width="2.4" stroke-linecap="round"/>'
    g += f'<path d="M150 82Q147 91 151 92" fill="none" stroke="{o["skin2"] if not o["line"] else o["ink"]}" stroke-width="1.6" stroke-linecap="round"/>'
    # cap
    g += f'<path d="M124 70Q126 46 150 44Q174 46 176 70Q150 62 124 70Z" {st(o, "#1A1A1F" if not o["line"] else "none")}/>'
    # arms (sleeves) bent forward, hands
    if holding:
        g += f'<path d="M112 140Q100 190 128 206L140 198Q122 182 126 150Z" {st(o, F(o,p,"robe"), "#D8D0C2", 1.5)}/>'
        g += f'<path d="M188 140Q200 190 172 206L160 198Q178 182 174 150Z" {st(o, F(o,p,"robe"), "#D8D0C2", 1.5)}/>'
        g += f'<ellipse cx="134" cy="204" rx="8" ry="6" {st(o, F(o,p,"skin"))}/><ellipse cx="166" cy="204" rx="8" ry="6" {st(o, F(o,p,"skin"))}/>'
    return g

def breathe(inner, cx=150, cy=392):
    return (f'<g><animateTransform attributeName="transform" type="scale" additive="sum" values="1 1;1.006 1.012;1 1" dur="5s" repeatCount="indefinite"/>'
            f'<g transform="translate({cx} {cy})"><g transform="translate({-cx} {-cy})">{inner}</g></g></g>')

def portrait(k):
    o = S[k]; p = 'pt' + k
    halo = f'<circle cx="150" cy="210" r="140" fill="url(#{p}gl)"/>' if o['grad'] else ''
    plate = f'<ellipse cx="150" cy="200" rx="34" ry="8" {st(o, "#C9CDD6" if not o["line"] else "none", "#9AA0AD", 1.5)}/>' + qorban(o, p, 150, 188, 15)
    return (f'<svg viewBox="0 0 300 400" width="100%" height="100%" role="img" aria-label="Abouna, the priest, holding the offering bread">{defs(o,p)}'
            f'<rect width="300" height="400" fill="{o["bg"]}"/>{halo}<ellipse cx="150" cy="394" rx="80" ry="8" fill="#000" opacity=".15"/>'
            f'<g transform="translate(0 -4)">{priest(o, p)}{plate}<animateTransform attributeName="transform" type="translate" values="0 -4;0 -6;0 -4" dur="5s" repeatCount="indefinite"/></g></svg>')

def offering(k):
    o = S[k]; p = 'of' + k
    w = f'<rect width="400" height="300" fill="{o["wall"]}"/>'
    w += f'<path d="M120 300V120a80 80 0 0 1 160 0v180" fill="{o["wall2"]}" stroke="{o["ink"] if o["line"] else "none"}" stroke-width="{o["sw"]}"/>'
    glow = f'<circle cx="200" cy="178" r="60" fill="url(#{p}gl)" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.2;.4;.7;.85;1" dur="7s" repeatCount="indefinite"/></circle>' if o['grad'] else \
           f'<circle cx="200" cy="178" r="34" fill="none" stroke="{o["gold"]}" stroke-width="3" opacity="0"><animate attributeName="opacity" values="0;0;.9;.9;0;0" keyTimes="0;.2;.4;.7;.85;1" dur="7s" repeatCount="indefinite"/><animate attributeName="r" values="24;24;40;40;24;24" keyTimes="0;.2;.4;.7;.85;1" dur="7s" repeatCount="indefinite"/></circle>'
    pr = f'<g transform="translate(50 12)">{priest(o, p, holding=False)}</g>'
    table = f'<rect x="80" y="230" width="240" height="70" {st(o, o["cloth"], "#DDD6C8", 1.5)}/><path d="M80 230h240" stroke="{o["gold"]}" stroke-width="4"/>'
    table += f'<path d="M193 262h14M200 255v14" stroke="{o["cross"] if not o["line"] else o["ink"]}" stroke-width="3"/>'
    tray = f'<ellipse cx="200" cy="230" rx="78" ry="12" {st(o, "#C9CDD6" if not o["line"] else "none", "#9AA0AD", 1.5)}/>'
    breads = ''.join(qorban(o, p, x, 222, 14) for x in (148, 176, 224, 252))
    chosen = (f'<g>{qorban(o, p, 200, 222, 16)}<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -44;0 -44;0 0;0 0" '
              f'keyTimes="0;.2;.4;.7;.85;1" dur="7s" calcMode="spline" keySplines="0 0 1 1;.4 0 .2 1;0 0 1 1;.4 0 .2 1;0 0 1 1" repeatCount="indefinite"/></g>')
    hands = (f'<g><ellipse cx="183" cy="188" rx="8" ry="6" {st(o, F(o,p,"skin"))}/><ellipse cx="217" cy="188" rx="8" ry="6" {st(o, F(o,p,"skin"))}/>'
             f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.3;.4;.7;.8;1" dur="7s" repeatCount="indefinite"/></g>')
    return (f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="Abouna lifts the chosen offering bread from the tray">{defs(o,p)}{w}{pr}{glow}{table}{tray}{breads}{chosen}{hands}</svg>')

def curtain(k):
    o = S[k]; p = 'cu' + k
    g = f'<rect width="400" height="300" fill="{o["wall"]}"/>'
    # the altar behind the door: table, cloth, cross, two candles with flames
    g += f'<rect x="140" y="80" width="120" height="200" fill="{"#F5E9C8" if not o["line"] and not o["grad"] else ("#3A3360" if o["grad"] else o["bg"])}"/>'
    if o['grad']: g += f'<circle cx="200" cy="150" r="80" fill="url(#{p}gl)"/>'
    g += f'<rect x="160" y="200" width="80" height="60" {st(o, o["cloth"], "#DDD6C8", 1.5)}/><path d="M193 222h14M200 214v16" stroke="{o["cross"] if not o["line"] else o["ink"]}" stroke-width="3"/>'
    g += f'<path d="M196 150h8v-14h12v-8h-12v-12h-8v12h-12v8h12z" {st(o, o["gold"])}/>'
    for x in (172, 228):
        g += f'<rect x="{x-3}" y="170" width="6" height="30" fill="#EFE6D0"/><path d="M{x} 156c-5 6-4 11 0 12 4-1 5-6 0-12z" fill="#FFC94A"><animateTransform attributeName="transform" type="scale" additive="sum" values="1 1;.96 1.05;1 1" dur="1.4s" repeatCount="indefinite"/></path>'
    # the wooden screen with the door arch (geometric panels only)
    g += f'<path d="M40 300V60h320v240H260V130a60 60 0 0 0-120 0v170Z" {st(o, o["wood"], o["wood2"], 2)}/>'
    for x in (60, 290):
        for y in (90, 170, 230):
            g += f'<rect x="{x}" y="{y}" width="50" height="50" rx="4" {st(o, o["wood2"] if not o["line"] else "none")}/><path d="M{x+18} {y+25}h14M{x+25} {y+18}v14" stroke="{o["gold"]}" stroke-width="2.4"/>'
    # curtain halves that slide open and closed
    seq = 'keyTimes="0;.2;.42;.75;.95;1" dur="8s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;.5 0 .2 1;0 0 1 1;.5 0 .2 1;0 0 1 1"'
    def half(x, d):
        return (f'<g><path d="M{x} 75h60v225h-60z" {st(o, F(o,p,"curtain"), o["curtain2"], 2)}/>'
                + ''.join(f'<path d="M{x+12+i*12} 78v220" stroke="{o["curtain2"] if not o["line"] else o["ink"]}" stroke-width="1" opacity=".6"/>' for i in range(4))
                + f'<path d="M{x} 75h60v8h-60z" fill="{o["gold"]}"/>'
                + f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;{d} 0;{d} 0;0 0;0 0" {seq}/></g>')
    g += f'<clipPath id="{p}door"><path d="M140 300V130a60 60 0 0 1 120 0v170Z"/></clipPath><g clip-path="url(#{p}door)">{half(140,-62)}{half(200,62)}'
    g += f'<g><path d="M196 146h8v-12h10v-8h-10v-10h-8v10h-10v8h10z" fill="{o["gold"]}"/><animate attributeName="opacity" values="1;1;0;0;1;1" keyTimes="0;.2;.3;.85;.95;1" dur="8s" repeatCount="indefinite"/></g></g>'
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="The altar curtain opens and shows the altar with two candles">{defs(o,p)}{g}</svg>'
