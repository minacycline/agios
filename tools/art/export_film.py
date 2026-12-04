# Writes the scene pictures the Agios app plays (web/film/<name>.svg). Run: python3 export_film.py
import re, os, importlib
from limbs import layer_fix
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'web', 'film')
ART = dict(offering=('gen11', 'offering'), incense=('gen11', 'incense'), fraction=('gen11', 'fraction'), reading=('gen23', 'reading'),
           cymbals=('gen23', 'cymbals'), amen=('gen23', 'amen_deacon'), gospel=('gen16', 'gospel'), sermon=('gen22', 'sermon'),
           back=('gen21', 'back_scene'), haikal=('gen15', 'haikal'), altar=('gen14', 'altar_wood'), vessels=('gen19', 'vessels'),
           paten=('gen17', 'raise_paten'), water=('gen18', 'water_hands'), sprinkle=('gen18', 'sprinkle'))
os.makedirs(OUT, exist_ok=True)
tot = 0
for name, (mod, fn) in ART.items():
    svg = layer_fix(getattr(importlib.import_module(mod), fn)())
    ids = set(re.findall(r'id="([^"]+)"', svg))
    for i in sorted(ids, key=len, reverse=True):
        svg = svg.replace(f'id="{i}"', f'id="{name}-{i}"').replace(f'url(#{i})', f'url(#{name}-{i})').replace(f'href="#{i}"', f'href="#{name}-{i}"')
    if 'xmlns=' not in svg[:200]: svg = svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    svg = re.sub(r'(\d+\.\d{2})\d+', r'\1', svg)                      # shorter numbers
    open(f'{OUT}/{name}.svg', 'w').write(svg); tot += len(svg)
    print(name, len(svg))
print('total', tot)
