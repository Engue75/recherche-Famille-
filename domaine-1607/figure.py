# Dessine domaine-1607/domaine-1607.svg : le domaine de 1607 (data/domaine-1607.geojson), les townlands voisins
# (Tailte Éireann, Townland Boundaries Generalised 20m, CC BY 4.0) et les terres d'Ormond de 1641 à Ballykeefe.
# Usage : python3 domaine-1607/figure.py   (shapely et pyproj requis ; télécharge les limites des townlands)
import json, os, subprocess, tempfile
from shapely.geometry import shape, box
from shapely.ops import transform, unary_union
from pyproj import Transformer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN = os.environ.get('LANGUE') == 'en'   # LANGUE=en : légendes en anglais, écrit en/domaine-1607.en.svg
OUT = os.path.join(ROOT, 'en', 'domaine-1607.en.svg') if EN else os.path.join(ROOT, 'domaine-1607', 'domaine-1607.svg')
URL = 'https://services-eu1.arcgis.com/FH5XCsx8rYXqnjF5/arcgis/rest/services/Townland_Boundaries_Generalised_20m/FeatureServer/0/query'
tmp = os.path.join(tempfile.gettempdir(), 'townlands-grove.geojson')
if not os.path.exists(tmp):
    subprocess.run(['curl', '-4', '-sf', '-m', '120', '-G', URL, '--data-urlencode', 'geometry=-7.45,52.55,-7.28,52.66',
                    '--data-urlencode', 'geometryType=esriGeometryEnvelope', '--data-urlencode', 'inSR=4326',
                    '--data-urlencode', 'outFields=TD_ID,TD_ENGLISH', '--data-urlencode', 'outSR=4326',
                    '--data-urlencode', 'f=geojson', '-o', tmp], check=True)

T = Transformer.from_crs(4326, 2157, always_xy=True).transform
TL = {}
for f in json.load(open(tmp))['features']:
    TL[f['properties']['TD_ID']] = (f['properties']['TD_ENGLISH'], transform(T, shape(f['geometry'])))
DOM = json.load(open(os.path.join(ROOT, 'data', 'domaine-1607.geojson')))

PART = {  # couleur par partie du domaine (champ « part » de la couche)
    'Tullaghanbroge': ('#e9c46a', 'Tullaghanbroge (le manoir)'),
    'Lyslonyn': ('#f4a261', 'Lyslonyn / Lislonen (Desart)'),
    'Lyslonyn ?': ('#f8cfa6', 'Lyslonyn ? (bois et parc de Desart)'),
    'Derrin ou Lyslonyn ?': ('#d9d2b6', 'Derrin ou Lyslonyn ?'),
    'Dirrintoyke / Derrin': ('#a7c4a0', 'Dirrintoyke / Derrin'),
    'Ballinemony ?': ('#cfe0c3', 'Ballinemony ? (les « deux Ballinemonys »)'),
}
ORMOND = {'90153', '90156', '90155', '90934', '91211'}   # Ballykeefe, Ballykeefe Hill, Ballykeefecastle, Kilballykeefe, Muck
COWLIS = {'90551', '90154'}                              # Cooleeshal, Ballykeefe Bog
ROMAN = ['1', '2', '3', '4', '5', '6']

dom_parts = [(f['properties'], transform(T, shape(f['geometry']))) for f in DOM['features'] if f['properties']['kind'] == 'townland']
outline = [transform(T, shape(f['geometry'])) for f in DOM['features'] if f['properties']['kind'] == 'domaine'][0]
bornes = [(f['properties'], transform(T, shape(f['geometry']))) for f in DOM['features'] if f['properties']['kind'] == 'borne']

view = outline.buffer(1300).envelope
minx, miny, maxx, maxy = view.bounds
W = 1000
s = W / (maxx - minx)
H = round((maxy - miny) * s)
X = lambda x: (x - minx) * s
Y = lambda y: (maxy - y) * s

def path(g):
    polys = g.geoms if g.geom_type == 'MultiPolygon' else [g]
    d = ''
    for p in polys:
        for r in [p.exterior, *p.interiors]:
            d += 'M' + ' L'.join(f'{X(x):.1f},{Y(y):.1f}' for x, y in r.coords) + 'Z '
    return d

def label(g, txt, size=11, weight=400, color='#3b3b3b', dy=0):
    c = g.representative_point()
    return f'<text x="{X(c.x):.1f}" y="{Y(c.y) + dy:.1f}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="middle" class="h">{txt}</text>'

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica Neue, Helvetica, Arial, sans-serif">',
     '<defs><pattern id="hach" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#e3e8f0"/><line x1="0" y1="0" x2="0" y2="7" stroke="#9aa9c2" stroke-width="2"/></pattern>',
     '<pattern id="hach2" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="7" height="7" fill="#ece3f2"/><line x1="0" y1="0" x2="0" y2="7" stroke="#b49ac8" stroke-width="2"/></pattern></defs>',
     '<style>.h{paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round}</style>',
     f'<rect width="{W}" height="{H}" fill="#fbfaf6"/>']
dom_ids = set()
for tid, (name, g) in TL.items():
    if not g.intersects(view):
        continue
    inside = any(g.intersection(p).area > 0.5 * g.area for _, p in dom_parts)
    if inside:
        dom_ids.add(tid)
        continue
    fill = 'url(#hach)' if tid in ORMOND else 'url(#hach2)' if tid in COWLIS else '#f3f1ea'
    o.append(f'<path d="{path(g.intersection(view))}" fill="{fill}" stroke="#c9c4b6" stroke-width="0.8"/>')
for q, g in dom_parts:
    col = PART.get(q['part'], ('#eee', ''))[0]
    dash = ' stroke-dasharray="5 4"' if q['kind'] == 'townland_doute' else ''
    o.append(f'<path d="{path(g)}" fill="{col}" stroke="#8a6d2f" stroke-width="0.7"{dash}/>')
o.append(f'<path d="{path(outline)}" fill="none" stroke="#9a6a00" stroke-width="3.2"/>')
for tid, (name, g) in TL.items():
    if g.intersects(view) and g.intersection(view).area > 0.4 * g.area and g.area > 15e4 and tid not in COWLIS and tid != '90152':
        inside = tid in dom_ids
        nm = name.title().replace(' (Ashbrook)', '').replace('(Shillelogher By.)', '')
        o.append(label(g, nm, 10.5 if inside else 9.5, 600 if inside else 400, '#2b2b2b' if inside else '#7a776d', 12 if nm == 'Cappafaulish' else 0))
ballyk = unary_union([TL[i][1] for i in ORMOND if i in TL])
cowl = unary_union([TL[i][1] for i in COWLIS if i in TL])
for g, l1, l2, dy in [(ballyk, 'BALLYKEEFE: Ormond lands' if EN else 'BALLYKEEFE : terres d’Ormond', '831 acres in 1641' if EN else '831 acres en 1641', 22), (cowl, 'COWLISHILL', 'Cooleeshal and Ballykeefe Bog' if EN else 'Cooleeshal et Ballykeefe Bog', 0)]:
    c = g.representative_point()
    o.append(f'<text x="{X(c.x):.0f}" y="{Y(c.y) + dy:.0f}" font-size="12" font-weight="700" fill="#4a5a78" text-anchor="middle" class="h">{l1}</text>')
    o.append(f'<text x="{X(c.x):.0f}" y="{Y(c.y) + dy + 14:.0f}" font-size="10.5" fill="#4a5a78" text-anchor="middle" class="h">{l2}</text>')
order = ['Black Stick', 'Monynenemanleman', 'Ballikiffe, Derrin et Cowlishill', 'Aghsowllyn', 'Kilbehe', 'Pallagh']
for k, key in enumerate(order):
    q, g = next((q, g) for q, g in bornes if key in q['name'])
    o.append(f'<circle cx="{X(g.x):.1f}" cy="{Y(g.y):.1f}" r="11" fill="#1d1d1f" stroke="#fff" stroke-width="2"/>'
             f'<text x="{X(g.x):.1f}" y="{Y(g.y) + 4.2:.1f}" font-size="12" font-weight="700" fill="#fff" text-anchor="middle">{ROMAN[k]}</text>')
bx, by = 30, H - 30
o.append(f'<rect x="{bx}" y="{by - 6}" width="{1000 * s:.1f}" height="6" fill="#1d1d1f"/><text x="{bx}" y="{by - 12}" font-size="11" fill="#1d1d1f">1 km</text>')
o.append(f'<g transform="translate({W - 40},{50})"><path d="M0,-26 L9,6 L0,0 L-9,6 Z" fill="#1d1d1f"/><text y="22" font-size="13" font-weight="700" text-anchor="middle">N</text></g>')
o.append('</svg>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(o))
print(OUT, f'{W}x{H}')
