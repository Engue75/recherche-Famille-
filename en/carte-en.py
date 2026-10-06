# Fabrique en/carte-en.html (version anglaise de la carte) à partir de carte.html :
# textes de l'interface (en/carte-ui-en.json, paires exactes français → anglais) et des données
# (en/carte-data-en.json : monuments, noms de lieux, domaine de 1607).
# Usage : python3 en/carte-en.py   (à relancer après toute modification de carte.html)
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(ROOT, 'carte.html'), encoding='utf-8').read()
ui = json.load(open(os.path.join(ROOT, 'en', 'carte-ui-en.json'), encoding='utf-8'))
tr = json.load(open(os.path.join(ROOT, 'en', 'carte-data-en.json'), encoding='utf-8'))

def swap_const(name, fn):
    global h
    m = re.search(r'const ' + name + r' = (\{.*?\});\n', h)
    obj = fn(json.loads(m.group(1)))
    h = h[:m.start(1)] + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + h[m.end(1):]

def data(D):
    for x in D['m']:
        t = tr['m'].get(x['id'], {})
        x['c'] = t.get('c') or x['c']
        if x.get('fr'): x['fr'] = t.get('fr') or x['fr']
    for i, x in enumerate(D['t']):
        for k, v in tr['t'].get(str(i), {}).items():
            if x.get(k): x[k] = v
    return D

def domaine(M):
    for i, f in enumerate(M['features']):
        for k, v in tr['domaine'].get(str(i), {}).items():
            if isinstance(f['properties'].get(k), str): f['properties'][k] = v
    for k, v in tr.get('domaine_collection', {}).items():
        if isinstance(M.get('properties', {}).get(k), str): M['properties'][k] = v
    return M

swap_const('DATA', data)
swap_const('DOMAINE', domaine)
manque = []
for fr, en in ui:
    if fr in h: h = h.replace(fr, en)
    else: manque.append(fr[:60])
if manque:
    sys.exit('Textes introuvables dans carte.html (carte.html a changé ?) :\n  ' + '\n  '.join(manque))
# Lien vers l'autre langue : la version française est servie à la racine, l'anglaise sous /en/.
h = h.replace('<a class="lang" href="https://carte-grove-production.up.railway.app/en/">English version</a>', '<a class="lang" href="https://carte-grove-production.up.railway.app/">Version française</a>')
out = os.path.join(ROOT, 'en', 'carte-en.html')
open(out, 'w', encoding='utf-8').write(h)
print(out)
