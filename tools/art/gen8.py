# Incense, from Mina's two photos (2026-12-04): a gold censer with a domed lid and a small cross, hung on chains
# with little bells, swung forward toward the people; thick white smoke rolls up and drifts. A woman in a white
# head covering and a child watch from the pew. Abouna is our same generic cartoon, not the priest in the photos.
import math
from gen2 import SPL, keys
from gen3 import ccross, border
from gen4 import C, O, cape, face

PX, PY, L = 178, 170, 70          # hand (pivot) and chain length
SW = [-14, 34, -14]               # swing angles, positive = toward the people

def censer():
    g = ''
    for dx in (-9, 0, 9):          # chains
        g += f'<path d="M0 0L{dx} {L-10}" stroke="{C["gold2"]}" stroke-width="1.3" stroke-dasharray="2.4 1.6"/>'
    for y in (14, 30, 46):        # little bells on the chains
        g += f'<circle cx="{-9*y/(L-10):.1f}" cy="{y}" r="2.2" fill="{C["gold"]}" stroke="{C["gold2"]}" stroke-width=".7"/>'
        g += f'<circle cx="{9*y/(L-10):.1f}" cy="{y+6}" r="2.2" fill="{C["gold"]}" stroke="{C["gold2"]}" stroke-width=".7"/>'
    g += f'<circle cx="0" cy="-3" r="5" fill="none" stroke="{C["gold"]}" stroke-width="2.4"/>'   # ring in Abouna's fingers
    y = L - 10
    g += f'<path d="M-13 {y+12}Q-13 {y-2} 0 {y-4}Q13 {y-2} 13 {y+12}Z" fill="{C["gold"]}" stroke="{O}" stroke-width="1.4"/>'          # domed lid
    for k in (-6, 0, 6):
        g += f'<circle cx="{k}" cy="{y+6}" r="1.6" fill="{C["ochre"] if "ochre" in C else "#E9D3A3"}" opacity=".8"/>'                 # holes the smoke leaves by
    g += ccross(0, y - 9, 5, C['gold'])
    g += f'<path d="M-16 {y+12}H16L13 {y+28}Q0 {y+36} -13 {y+28}Z" fill="#E4B24A" stroke="{O}" stroke-width="1.4"/>'                 # bowl
    g += f'<path d="M-15 {y+17}H15" stroke="{C["gold2"]}" stroke-width="2"/>'
    g += f'<path d="M-6 {y+33}h12l-2 6h-8z" fill="{C["gold2"]}" stroke="{O}" stroke-width="1"/>'                                       # foot
    g += f'<ellipse cx="-7" cy="{y+21}" rx="3" ry="5" fill="#FFF4D0" opacity=".7"/>'
    return g

def puffs(T0=2.4):
    """Smoke is born at the censer along its swing and rolls upward, growing and fading."""
    g = ''
    n = 10
    for i in range(n):
        a = math.radians(SW[0] + (SW[1] - SW[0]) * (0.5 - 0.5*math.cos(math.pi * (i % 5) / 4)))
        x = PX - (L + 22) * math.sin(a); y = PY + (L + 22) * math.cos(a) - 10
        dx = -18 - 10*(i % 3); dy = -110 - 12*(i % 4)
        r0, r1 = 7 + i % 3, 26 + 4*(i % 3)
        dur = 5.2
        b = f'begin="{-i*dur/n:.2f}s" dur="{dur}s" repeatCount="indefinite"'
        g += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r0}" fill="#F7F4EF" stroke="#CFC6B8" stroke-width="2" opacity="0">'
              f'<animate attributeName="cy" values="{y:.1f};{y+dy:.1f}" {b} calcMode="spline" keyTimes="0;1" keySplines=".2 .6 .4 1"/>'
              f'<animate attributeName="cx" values="{x:.1f};{x+dx/2:.1f};{x+dx:.1f}" {b}/>'
              f'<animate attributeName="r" values="{r0};{r1}" {b}/>'
              f'<animate attributeName="opacity" values="0;.95;.7;0" keyTimes="0;.12;.6;1" {b}/></circle>')
    return f'<g filter="url(#soft)">{g}</g>'

def people():
    g = f'<path d="M0 300V232H128V300Z" fill="#8A5A34" stroke="{O}" stroke-width="1.6"/><path d="M0 240H128" stroke="#A9744A" stroke-width="4"/>'
    # a mother in a white head covering, then a child beside her, both looking toward the censer
    g += f'<path d="M22 232Q22 176 52 170Q82 176 82 232Z" fill="#B7C3D6" stroke="{O}" stroke-width="1.4"/>'
    g += f'<path d="M30 176Q28 132 54 128Q80 132 78 176Q70 196 54 196Q38 196 30 176Z" fill="#FFFFFF" stroke="#CFCAC2" stroke-width="1.4"/>'
    g += f'<ellipse cx="56" cy="156" rx="14" ry="16" fill="{C["skin"]}" stroke="{O}" stroke-width="1.3"/>'
    g += f'<circle cx="62" cy="153" r="1.8" fill="{O}"/><circle cx="52" cy="153" r="1.8" fill="{O}"/><path d="M53 163q5 3 10 0" fill="none" stroke="{O}" stroke-width="1.3"/>'
    g += f'<path d="M90 232Q90 202 108 198Q126 202 126 232Z" fill="#E7B95A" stroke="{O}" stroke-width="1.4"/>'
    g += f'<circle cx="108" cy="184" r="13" fill="{C["skin"]}" stroke="{O}" stroke-width="1.3"/><path d="M95 182Q96 168 108 168Q121 168 121 180Q112 174 100 178Z" fill="#2B211C"/>'
    g += f'<circle cx="114" cy="185" r="1.8" fill="{O}"/><circle cx="105" cy="185" r="1.8" fill="{O}"/><ellipse cx="110" cy="193" rx="2.6" ry="2" fill="#7A2A1E"/>'   # a small "oh"
    return g

def incense():
    T = 'dur="2.6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines="' + SPL(2) + '"'
    g = '<defs><filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.6"/></filter></defs>'
    g += f'<rect width="400" height="300" fill="{C["ochre"] if "ochre" in C else "#E9D3A3"}"/><path d="M150 300V118a100 100 0 0 1 200 0v182" fill="#FBF4E4"/>' + border(400, 300)
    for x in (156, 344):
        g += f'<path d="M{x} 14v40" stroke="{O}" stroke-width="1.2"/><ellipse cx="{x}" cy="64" rx="9" ry="12" fill="#FBF6EA" stroke="{O}" stroke-width="1.4"/><circle cx="{x}" cy="80" r="3" fill="{C["gold"]}"/>'
    g += people()
    pr = cape()
    pr += f'<g>{face()}<animateTransform attributeName="transform" type="rotate" values="0 150 130;-3 150 130;0 150 130" {T}/></g>'
    g += f'<g transform="translate(118 26) scale(.9)">{pr}</g>'
    # Abouna's arm reaches forward out of the cape and moves a little with each swing
    def sleeve(d):
        hx, hy = PX, PY + d
        return (f'M218 184Q{hx+30} {hy-18} {hx+8} {hy-12}L{hx+2} {hy+24}Q{hx+34} {hy+40} 226 244Z')
    arm = [sleeve(d) for d in (0, -6, 0)]
    g += f'<path d="{arm[0]}" fill="#FFFFFF" stroke="{O}" stroke-width="1.5"><animate attributeName="d" values="{";".join(arm)}" {T}/></path>'
    cuf = [f'M{PX+8} {PY-12+d}L{PX+2} {PY+24+d}L{PX+10} {PY+25+d}L{PX+15} {PY-11+d}Z' for d in (0, -6, 0)]
    g += f'<path d="{cuf[0]}" fill="{C["gold"]}" stroke="{C["gold2"]}" stroke-width="1"><animate attributeName="d" values="{";".join(cuf)}" {T}/></path>'
    g += (f'<g transform="translate({PX} {PY})"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" {T}/><g>{censer()}'
          f'<animateTransform attributeName="transform" type="rotate" values="{";".join(str(a) for a in SW)}" {T}/></g>'
          f'<path d="M-8 -6Q-10 6 -1 9Q8 9 9 1Q9 -7 2 -9Q-5 -9 -8 -6Z" fill="{C["skin"]}" stroke="{O}" stroke-width="1.4"/></g></g>')
    g += puffs()
    return f'<svg viewBox="0 0 400 300" width="100%" height="100%" role="img" aria-label="Abouna swings the gold censer toward the people and white incense smoke rolls up">{g}</svg>'

if __name__ == '__main__':
    open('incense.svg', 'w').write(incense())
