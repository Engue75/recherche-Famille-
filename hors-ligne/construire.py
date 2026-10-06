# Fabrique hors-ligne/carte-hors-ligne.html à partir de carte.html : Leaflet intégré, fond OpenStreetMap
# vectoriel (data/osm-fond.json) à la place des tuiles satellite/plan. Un seul fichier, aucun accès réseau.
# Usage : python3 hors-ligne/construire.py   (à relancer après toute modification de carte.html)
# Version anglaise : LANGUE=en python3 hors-ligne/construire.py (part de en/carte-en.html, écrit en/carte-offline-en.html)
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HL = os.path.join(ROOT, 'hors-ligne')
EN = os.environ.get('LANGUE') == 'en'
h = open(os.path.join(ROOT, 'en', 'carte-en.html') if EN else os.path.join(ROOT, 'carte.html'), encoding='utf-8').read()
T = dict(
    titre=('Grove / Tullaghanbrogue — monuments map', 'Grove / Tullaghanbrogue — offline map') if EN else ('Grove / Tullaghanbrogue — carte des monuments', 'Grove / Tullaghanbrogue — carte hors ligne'),
    rangee='Base map' if EN else 'Fond de carte',
    off=('<b>Offline version.</b> OpenStreetMap base map built into the file (roads, tracks, hedges, buildings, streams, woods). No satellite imagery. The “Official record” links and the old maps need the internet.' if EN else
         '<b>Version hors ligne.</b> Fond de plan OpenStreetMap intégré au fichier (routes, chemins, haies, bâtiments, cours d’eau, bois). Pas d’image satellite. Les liens « Fiche officielle » et les cartes anciennes demandent internet.'),
    anciennes=('<h2>Old maps (open separately)</h2>', '<h2>Old maps (internet needed)</h2>') if EN else ("<h2>Cartes anciennes (s'ouvrent à part)</h2>", '<h2>Cartes anciennes (internet requis)</h2>'),
    fond="Base map © OpenStreetMap (ODbL, 1/10/2026)" if EN else 'Fond © OpenStreetMap (ODbL, 1/10/2026)',
    lien='<a class="lang" href="https://carte-grove-production.up.railway.app/">Version française</a>' if EN else '<a class="lang" href="https://carte-grove-production.up.railway.app/en/">English version</a>')
css = open(os.path.join(HL, 'leaflet.css'), encoding='utf-8').read()
js = open(os.path.join(HL, 'leaflet.js'), encoding='utf-8').read()
osm = open(os.path.join(ROOT, 'data', 'osm-fond.json'), encoding='utf-8').read()

def sub(old, new, count=1):
    global h
    if h.count(old) < 1:
        sys.exit('Motif introuvable dans carte.html : ' + old[:80])
    h = h.replace(old, new, count)

sub('<title>' + T['titre'][0] + '</title>', '<title>' + T['titre'][1] + '</title>')
sub('\n  ' + T['lien'], '')
sub('<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />', '<style>\n' + css + '\n</style>')
sub('<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>',
    '<script>\n' + js.replace('</script', '<\\/script') + '\n</script>\n<script>\nconst OSM = ' + osm + ';\n</script>')
sub('.leaflet-container{background:#0b0d0e;font:inherit}', '.leaflet-container{background:#f1eee6;font:inherit}\n  .off{font-size:11.5px;line-height:1.45;background:#212a2e;border:1px solid var(--line);border-radius:8px;padding:8px 10px;margin:4px 0 6px;color:var(--mute)}\n  .off b{color:var(--txt)}')

sub(re.search(r'  <div class="row" role="group" aria-label="' + T['rangee'] + r'">.*?</div>\n', h, re.S).group(0),
    '  <div class="off">' + T['off'] + '</div>\n')
sub(*T['anciennes'])

base = re.search(r"  const sat = L\.tileLayer\(.*?document\.getElementById\('b-plan'\)\.onclick = \(\) => setBase\('plan'\);\n", h, re.S).group(0)
sub(base, "  map.attributionControl.addAttribution('" + T['fond'] + "');" + r"""
  map.attributionControl.addAttribution('Monuments © National Monuments Service (CC BY 4.0) · NIAH · Townlands © Tailte Éireann (CC BY 4.0)');
  (function fond() {
    const R = L.canvas({ padding: 0.5 });
    const dec = d => { const p = []; let a = 0, b = 0; for (let i = 0; i < d.length; i += 2) { a += d[i]; b += d[i + 1]; p.push([a / 1e5, b / 1e5]); } return p; };
    const ST = {
      field:  { z: 13, area: 1, s: { color: '#c9c3ae', weight: 0.8, fillColor: '#ece9d8', fillOpacity: 1 } },
      urban:  { z: 0,  area: 1, s: { color: '#d4cfc7', weight: 0.5, fillColor: '#e2ddd5', fillOpacity: 1 } },
      scrub:  { z: 0,  area: 1, s: { color: '#bcd3a6', weight: 0.5, fillColor: '#d3e3c0', fillOpacity: 1 } },
      wood:   { z: 0,  area: 1, s: { color: '#9cbf88', weight: 0.6, fillColor: '#b9d4a3', fillOpacity: 1 } },
      water:  { z: 0,  area: 1, s: { color: '#8db8d8', weight: 0.6, fillColor: '#aad3ee', fillOpacity: 1 } },
      hedge:  { z: 14, s: { color: '#7fa86b', weight: 1.4 } },
      stream: { z: 12, s: { color: '#7fb2dc', weight: 1.4 } },
      river:  { z: 0,  s: { color: '#7fb2dc', weight: 3.5 } },
      rail:   { z: 0,  s: { color: '#8a8a8a', weight: 2, dashArray: '6 4' } },
      bld:    { z: 15, area: 1, s: { color: '#b9ab9a', weight: 0.6, fillColor: '#d9cfc2', fillOpacity: 1 } },
      r5:     { z: 15, s: { color: '#b0705a', weight: 1.1, dashArray: '3 3' } },
      r4:     { z: 14, s: { color: '#ffffff', weight: 2.2 }, c: { color: '#bfb8ac', weight: 3.6 } },
      r3:     { z: 0,  s: { color: '#ffffff', weight: 3.4 }, c: { color: '#a9a296', weight: 5.2 } },
      r2:     { z: 0,  s: { color: '#f7d58b', weight: 4.6 }, c: { color: '#b8954a', weight: 6.6 } },
      r1:     { z: 0,  s: { color: '#f2a65a', weight: 5.6 }, c: { color: '#a8682b', weight: 7.6 } }
    };
    const layers = [];
    const add = (k, casing) => {
      const st = ST[k]; if (!OSM[k]) return;
      const g = L.layerGroup();
      OSM[k].forEach(f => {
        const p = dec(f.p || f), o = Object.assign({ renderer: R, interactive: false }, casing ? st.c : st.s);
        (st.area ? L.polygon(p, o) : L.polyline(p, o)).addTo(g);
      });
      layers.push([g, st.z]);
    };
    ['field', 'urban', 'scrub', 'wood', 'water', 'hedge', 'stream', 'river', 'rail', 'bld', 'r5'].forEach(k => add(k));
    ['r4', 'r3', 'r2', 'r1'].forEach(k => ST[k].c && add(k, true));
    ['r4', 'r3', 'r2', 'r1'].forEach(k => add(k));
    const show = () => { const z = map.getZoom(); layers.forEach(([g, mz]) => { if (z >= mz) { if (!map.hasLayer(g)) g.addTo(map); } else if (map.hasLayer(g)) map.removeLayer(g); }); };
    map.on('zoomend', show); show();
    const names = L.layerGroup(); const seen = {};
    ['r1', 'r2', 'r3'].forEach(k => (OSM[k] || []).forEach(f => {
      if (!f.n) return; const p = dec(f.p); const m = p[Math.floor(p.length / 2)];
      const key = f.n + Math.round(m[0] * 100) + Math.round(m[1] * 100); if (seen[key]) return; seen[key] = 1;
      L.marker(m, { interactive: false, icon: L.divIcon({ className: 'road-lbl', html: f.n, iconSize: null }) }).addTo(names);
    }));
    (OSM.place || []).forEach(([la, lo, k, n]) => L.marker([la, lo], { interactive: false, icon: L.divIcon({ className: 'place-lbl', html: n, iconSize: null }) }).addTo(names));
    const showN = () => { if (map.getZoom() >= 15) names.addTo(map); else map.removeLayer(names); };
    map.on('zoomend', showN); showN();
  })();
""")
sub("  .hide-topo .topo-lbl{display:none}", "  .hide-topo .topo-lbl{display:none}\n  .road-lbl{font-size:10.5px;color:#5a5448;white-space:nowrap;text-shadow:0 0 3px #fff,0 0 3px #fff;transform:translate(-50%,-50%);width:auto!important;height:auto!important}\n  .place-lbl{font-size:13px;font-weight:700;color:#3d3a33;white-space:nowrap;text-shadow:0 0 3px #fff,0 0 3px #fff;transform:translate(-50%,-50%)}")

for bad in ('unpkg.com', 'arcgisonline', 'tile.openstreetmap.org'):
    if bad in h:
        sys.exit('Reste une dépendance réseau : ' + bad)
out = os.path.join(ROOT, 'en', 'carte-offline-en.html') if EN else os.path.join(HL, 'carte-hors-ligne.html')
open(out, 'w', encoding='utf-8').write(h)
print(out, round(len(h.encode()) / 1e6, 2), 'Mo')
