#!/usr/bin/env bash
# Met en page le journal de recherche : journal/journal.md → journal/journal.html (page web) + journal/journal.pdf.
# À relancer après chaque nouvelle entrée du journal (le hook .githooks/pre-commit l'exige).
# Réglages dans famille.conf (titre, sous-titre, image, dossier où copier le résultat).
# Page web : entrées repliées (titre + types), plus récentes en haut, recherche et filtre par type.
# PDF : la même page ouverte avec « ?impression » (tout déplié, ordre chronologique, sommaire en tête).
set -euo pipefail

REPO="$(git rev-parse --show-toplevel)"
[ -f "$REPO/famille.conf" ] && . "$REPO/famille.conf"
FAMILLE="${FAMILLE:-}"
export TITRE_JOURNAL="${TITRE_JOURNAL:-Journal de recherche${FAMILLE:+ $FAMILLE}}"
export SOUS_TITRE="${SOUS_TITRE:-}"
export PIED="${PIED:-$TITRE_JOURNAL}"
export IMAGE_ALT="${IMAGE_ALT:-}"
IMAGE="${IMAGE:-}"
COPIE_DANS="${COPIE_DANS:-}"

# Chrome : celui du Mac, sinon le Chromium des sessions cloud (/opt/pw-browsers), ou CHROME=… pour un autre chemin.
if [ -n "${CHROME:-}" ]; then :
elif [ -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ]; then CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
elif command -v google-chrome >/dev/null; then CHROME="$(command -v google-chrome)"
elif command -v chromium >/dev/null; then CHROME="$(command -v chromium)"
else CHROME="$(ls -d /opt/pw-browsers/chromium-*/chrome-linux*/chrome 2>/dev/null | head -1)"; fi
[ -x "$CHROME" ] || { echo "Chrome introuvable (définir CHROME=…)" >&2; exit 1; }

LANGUE="${LANGUE:-fr}"
DOSSIER="$REPO/journal"; SOURCE="$DOSSIER/journal.md"; NOM="journal"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

npx --yes marked@12 --gfm -i "$SOURCE" -o "$TMP/corps.html"
# Image d'en-tête facultative (blason, photo de famille…), réduite à 220 px.
: > "$TMP/blason.jpg"
if [ -n "$IMAGE" ] && [ -f "$REPO/$IMAGE" ]; then
  if command -v sips >/dev/null; then sips -s format jpeg -Z 220 "$REPO/$IMAGE" --out "$TMP/blason.jpg" >/dev/null
  elif command -v convert >/dev/null; then convert "$REPO/$IMAGE" -resize 220x220 "$TMP/blason.jpg"
  else python3 -c 'import sys; from PIL import Image; i=Image.open(sys.argv[1]).convert("RGB"); i.thumbnail((220,220)); i.save(sys.argv[2], quality=90)' "$REPO/$IMAGE" "$TMP/blason.jpg"; fi
fi

python3 - "$TMP/corps.html" "$TMP/blason.jpg" "$DOSSIER/$NOM.html" "$LANGUE" <<'PY'
import base64, collections, datetime, json, os, re, sys
corps, blason, sortie, langue = sys.argv[1:]
EN = langue == 'en'
t = open(corps, encoding='utf-8').read()

MOIS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
JOURS = 'lundi mardi mercredi jeudi vendredi samedi dimanche'.split()
def date_fr(iso, jour=True):
    d = datetime.date.fromisoformat(iso)
    if EN:
        s = f"{d.day} {d.strftime('%B')} {d.year}"
        return f"{d.strftime('%A')} {s}" if jour else s
    s = f"{d.day}{'er' if d.day == 1 else ''} {MOIS[d.month - 1]} {d.year}"
    return f"{JOURS[d.weekday()]} {s}" if jour else s

TYPES = {'Découverte': 'decouverte', 'Correction': 'correction', 'Mise à jour': 'maj',
         'Nouveau document': 'document', 'Carte': 'carte', 'Dossier': 'dossier', 'Piste': 'piste'}
if EN:
    TYPES = {'Discovery': 'decouverte', 'Correction': 'correction', 'Update': 'maj',
             'New document': 'document', 'Map': 'carte', 'Folder': 'dossier', 'Lead': 'piste'}
L = dict(remarque='Note', fichiers='Files:', entree='entry', entrees='entries', titre=os.environ['TITRE_JOURNAL'],
         maj='last updated', lang='en', nouveau='New', sommaire='Contents',
         alt=os.environ['IMAGE_ALT'], pied=os.environ['PIED'],
         chercher='Search a name, a place, a year…', chercher_aria='Search the journal', filtres_aria='Filter by type', tout='All',
         legende='<span class="ecran">Click a title to read the entry.</span> <span class="statut fait">FACT</span> seen in the source '
                 '<span class="statut verifier">TO BE VERIFIED</span> plausible, not confirmed '
                 '<span class="statut hypothese">HYPOTHESIS</span> deduction without a source '
                 '<span class="cle">Note</span> the caveat or the next lead',
         js=dict(recent='Newest first', ancien='Oldest first', ouvrir='Expand all', replier='Collapse all',
                 rien='No entry matches.', trouve1='1 entry found', trouveN='{n} entries found')) if EN else \
    dict(remarque='Remarque', fichiers='Fichiers :', entree='entrée', entrees='entrées', titre=os.environ['TITRE_JOURNAL'],
         maj='dernière mise à jour le', lang='fr', nouveau='Nouveau', sommaire='Sommaire',
         alt=os.environ['IMAGE_ALT'], pied=os.environ['PIED'],
         chercher='Chercher un nom, un lieu, une année…', chercher_aria='Chercher dans le journal', filtres_aria='Filtrer par type', tout='Tout',
         legende='<span class="ecran">Cliquer sur un titre pour lire l\'entrée.</span> <span class="statut fait">FAIT</span> vu dans la source '
                 '<span class="statut verifier">À VÉRIFIER</span> plausible, non confirmé '
                 '<span class="statut hypothese">HYPOTHÈSE</span> déduction sans source '
                 '<span class="cle">Remarque</span> le point d\'attention ou la piste suivante',
         js=dict(recent='Plus récent en haut', ancien='Plus ancien en haut', ouvrir='Tout déplier', replier='Tout replier',
                 rien='Aucune entrée ne correspond.', trouve1='1 entrée trouvée', trouveN='{n} entrées trouvées'))

# Cadre « Remarque » : les blocs > [!NOTE] du Markdown.
t = re.sub(r'<blockquote>\s*<p>\[!NOTE\]\s*(.*?)</blockquote>',
           r'<aside class="remarque"><div class="etiquette">' + L['remarque'] + r'</div><p>\1</aside>', t, flags=re.S)

# Statuts en pastilles : [FAIT], [À VÉRIFIER], [HYPOTHÈSE] et leurs variantes ([FAIT NÉGATIF], [STRONG HYPOTHESIS]…).
def statut(m):
    s = m.group(1)
    cl = ('verifier' if 'VÉRIFIER' in s or 'VERIFIED' in s else
          'hypothese' if 'HYPOTH' in s else
          'fait' if s.startswith(('FAIT', 'FACT')) or 'FACT' in s else None)
    return f'<span class="statut {cl}">{s}</span>' if cl else m.group(0)
t = re.sub(r'\[([A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ ]*[A-ZÀ-ÖØ-Þ])\]', statut, t)

# Découpage : jours (## AAAA-MM-JJ) et entrées (###). La ligne « Type · Fichiers : … » donne les types ;
# les noms de fichiers restent dans le Markdown, pas sur la page.
jours, sans_remarque = {}, []
for m in re.split(r'(?=<h2>)|(?=<h3>)', t):
    if m.startswith('<h2>'):
        h2 = re.match(r'<h2>(\d{4}-\d{2}-\d{2})</h2>', m)
        if not h2:
            sys.exit('Titre de jour qui n\'est pas une date AAAA-MM-JJ : ' + re.sub(r'<.*?>', '', m)[:80])
        if m[h2.end():].strip():
            sys.exit(f'Texte hors entrée sous le jour {h2.group(1)} : mettre un titre ### avant.')
        jour = jours.setdefault(h2.group(1), [])
    elif m.startswith('<h3>'):
        if not jours:
            sys.exit('Entrée avant le premier jour : ' + re.sub(r'<.*?>', '', m)[:80])
        h3 = re.match(r'<h3>(.*?)</h3>\s*', m, re.S)
        reste, types = m[h3.end():], []
        mm = re.match(r'<p>([^<·]+?)(?: · ' + re.escape(L['fichiers']) + r' (.*?))?</p>\s*', reste, re.S)
        if mm and all(x.strip() in TYPES for x in mm.group(1).split(',')):
            types, reste = [x.strip() for x in mm.group(1).split(',')], reste[mm.end():]
        if 'class="remarque"' not in reste:
            sans_remarque.append(re.sub(r'<.*?>', '', h3.group(1)))
        jour.append(dict(titre=h3.group(1).strip(), types=types, corps=reste.strip()))
if sans_remarque:
    sys.exit('Entrée sans cadre Remarque (> [!NOTE]) : ' + ' ; '.join(sans_remarque))
jours = sorted((iso, e) for iso, e in jours.items() if e)

blocs, sommaire = [], []
for i, (iso, entrees) in enumerate(jours):
    dernier = i == len(jours) - 1
    cartes = []
    for k, e in enumerate(entrees, 1):
        eid = f'e-{iso}-{k}'
        puces = ''.join(f'<span class="type t-{TYPES[x]}">{x}</span>' for x in e['types'])
        cartes.append(
            f'<article class="entree" id="{eid}" data-types="{" ".join(TYPES[x] for x in e["types"])}">'
            f'<h3><button class="tete" type="button" aria-expanded="true" aria-controls="{eid}-c">'
            f'<span class="titre">{e["titre"]}</span><span class="types">{puces}</span></button></h3>'
            f'<div class="corps" id="{eid}-c">{e["corps"]}</div></article>')
    nouveau = f'<span class="nouveau">{L["nouveau"]}</span>' if dernier else ''
    blocs.append(f'<section class="jour{" dernier" if dernier else ""}" id="j-{iso}">'
                 f'<h2>{date_fr(iso)[0].upper() + date_fr(iso)[1:]}{nouveau}</h2><div class="entrees">{"".join(cartes)}</div></section>')
    sommaire.append(f'<li><span class="date">{date_fr(iso, False)}</span><ul>'
                    + ''.join(f'<li>{e["titre"]}</li>' for e in entrees) + '</ul></li>')

total = sum(len(e) for _, e in jours)
derniere = date_fr(jours[-1][0], False) if jours else ''
compte = collections.Counter(TYPES[x] for _, es in jours for e in es for x in e['types'])
filtres = (f'<button type="button" class="filtre" data-type="" aria-pressed="true">{L["tout"]} <b>{total}</b></button>'
           + ''.join(f'<button type="button" class="filtre f-{cl}" data-type="{cl}" aria-pressed="false">{nom} <b>{compte[cl]}</b></button>'
                     for nom, cl in TYPES.items() if compte[cl]))
img = base64.b64encode(open(blason, 'rb').read()).decode()
entete_img = f'<img src="data:image/jpeg;base64,{img}" alt="{L["alt"]}">' if img else ''
sous = os.environ['SOUS_TITRE']
loupe = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%236f665a' stroke-width='2.2' stroke-linecap='round'%3E%3Ccircle cx='10.5' cy='10.5' r='6.5'/%3E%3Cpath d='m15.5 15.5 5 5'/%3E%3C/svg%3E"

page = f'''<!doctype html>
<html lang="{L['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{L['titre']}</title>
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=IM+Fell+English+SC&display=swap" rel="stylesheet">
<style>
  :root {{
    --encre: #1f1b16; --papier: #f7f2e8; --carte: #fffdf8; --filet: #e3d8c4; --bord: #cfc3ac; --gris: #6f665a;
    --azur: #16233f; --lien: #1a5fb4;
    --or-fond: #fbf0d6; --or-bord: #c08a2c; --or-texte: #7a5310;
    --titre: "IM Fell English", "Iowan Old Style", Palatino, Georgia, serif;
    --titre-sc: "IM Fell English SC", "Iowan Old Style", Palatino, Georgia, serif;
    --texte: "Iowan Old Style", Palatino, Georgia, serif;
    --ui: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
  }}
  * {{ box-sizing: border-box; }}
  [hidden] {{ display: none !important; }}
  body {{ margin: 0; background: var(--papier); color: var(--encre); font: 17px/1.6 var(--texte); }}
  .page {{ max-width: 760px; margin: 0 auto; padding: 32px 16px 80px; }}
  header {{ display: flex; gap: 20px; align-items: center; margin-bottom: 18px; }}
  header img {{ width: 80px; height: auto; border-radius: 3px; box-shadow: 0 2px 8px rgba(60,40,10,.2); }}
  h1 {{ font: 400 2em/1.1 var(--titre-sc); color: var(--azur); margin: 0 0 6px; letter-spacing: .5px; }}
  .sous-titre {{ color: var(--gris); font-size: .95em; margin: 0; }}
  a {{ color: var(--lien); }}

  .outils {{ position: sticky; top: 0; z-index: 5; display: flex; flex-wrap: wrap; gap: 8px; padding: 10px 0; background: var(--papier); border-bottom: 1px solid var(--filet); }}
  .outils input {{ flex: 1 1 240px; min-width: 0; min-height: 42px; font: 1em var(--texte); color: var(--encre); padding: 8px 12px 8px 38px; border: 1px solid var(--bord); border-radius: 8px; background: #fff url("{loupe}") no-repeat 12px center / 17px; }}
  .outils input:focus {{ outline: 2px solid var(--lien); outline-offset: 1px; }}
  .bouton {{ min-height: 42px; padding: 0 14px; font: 600 .8em/1 var(--ui); color: var(--azur); background: var(--carte); border: 1px solid var(--bord); border-radius: 8px; cursor: pointer; }}
  .bouton:hover {{ border-color: var(--azur); background: #fff; }}
  .bouton:focus-visible, .filtre:focus-visible {{ outline: 2px solid var(--lien); outline-offset: 2px; }}
  .filtres {{ display: flex; flex-wrap: wrap; gap: 6px; margin: 12px 0 4px; }}
  .filtre {{ min-height: 32px; padding: 0 11px; font: 600 .72em/1 var(--ui); letter-spacing: .3px; text-transform: uppercase; color: var(--gris); background: var(--carte); border: 1px solid var(--bord); border-radius: 999px; cursor: pointer; }}
  .filtre b {{ font-weight: 600; opacity: .65; margin-left: 2px; }}
  .filtre[aria-pressed="true"] {{ color: #fff; background: var(--azur); border-color: var(--azur); }}
  .f-decouverte[aria-pressed="true"] {{ background: #2f6f4e; border-color: #2f6f4e; }} .f-correction[aria-pressed="true"] {{ background: #a63a2b; border-color: #a63a2b; }}
  .f-maj[aria-pressed="true"] {{ background: #5a6b80; border-color: #5a6b80; }} .f-document[aria-pressed="true"] {{ background: #1a5fb4; border-color: #1a5fb4; }}
  .f-carte[aria-pressed="true"] {{ background: #0f766e; border-color: #0f766e; }} .f-dossier[aria-pressed="true"] {{ background: #6b4fa3; border-color: #6b4fa3; }}
  .f-piste[aria-pressed="true"] {{ background: #8a5a12; border-color: #8a5a12; }}
  .legende {{ font-size: .82em; line-height: 2.1; color: var(--gris); margin: 6px 0 24px; }}
  .legende .cle {{ font: 400 1em/1 var(--titre-sc); letter-spacing: 1px; color: var(--or-texte); background: var(--or-fond); border-left: 4px solid var(--or-bord); padding: 3px 8px; }}
  .resultat {{ flex: 1 1 100%; font: 600 .85em var(--ui); color: var(--azur); margin: 2px 0 0; }}
  .resultat:empty {{ display: none; }}

  .jour {{ position: relative; border-left: 2px solid var(--filet); margin-left: 7px; padding-left: 24px; padding-bottom: 10px; }}
  .jour h2 {{ position: relative; display: flex; align-items: center; gap: 10px; font: 400 1.35em/1.2 var(--titre-sc); color: var(--azur); margin: 0 0 12px; padding-top: 6px; }}
  .jour h2::before {{ content: ""; position: absolute; left: -32px; top: 11px; width: 14px; height: 14px; border-radius: 50%; background: var(--azur); border: 3px solid var(--papier); }}
  .jour.dernier h2::before {{ background: var(--or-bord); }}
  .nouveau {{ font: 700 .5em/1 var(--ui); letter-spacing: .6px; text-transform: uppercase; color: #fff; background: var(--or-bord); padding: 4px 8px; border-radius: 999px; }}
  .entree {{ background: var(--carte); border: 1px solid var(--filet); border-radius: 8px; margin: 0 0 10px; }}
  .entree h3 {{ margin: 0; font: inherit; }}
  .tete {{ position: relative; display: flex; flex-wrap: wrap; align-items: center; gap: 7px 12px; width: 100%; padding: 13px 46px 13px 18px; font: inherit; color: inherit; text-align: left; background: none; border: 0; border-radius: 8px; cursor: pointer; }}
  .tete:focus-visible {{ outline: 2px solid var(--lien); outline-offset: -2px; }}
  .tete::after {{ content: ""; position: absolute; right: 20px; top: 50%; width: 8px; height: 8px; border-right: 2px solid var(--gris); border-bottom: 2px solid var(--gris); transform: translateY(-75%) rotate(45deg); transition: transform .15s; }}
  .entree.ferme .tete::after {{ transform: translateY(-50%) rotate(-45deg); }}
  .titre {{ flex: 1 1 100%; font: 400 1.17em/1.3 var(--titre); color: var(--azur); }}
  .tete:hover .titre {{ text-decoration: underline; text-decoration-color: var(--bord); text-underline-offset: 4px; }}
  .types {{ display: flex; flex-wrap: wrap; gap: 5px; }}
  .type {{ font: 600 .64em/1 var(--ui); letter-spacing: .4px; text-transform: uppercase; padding: 4px 7px; border-radius: 3px; color: #fff; white-space: nowrap; }}
  .t-decouverte {{ background: #2f6f4e; }} .t-correction {{ background: #a63a2b; }} .t-maj {{ background: #5a6b80; }}
  .t-document {{ background: #1a5fb4; }} .t-carte {{ background: #0f766e; }} .t-dossier {{ background: #6b4fa3; }} .t-piste {{ background: #8a5a12; }}
  .corps {{ padding: 14px 20px 18px; border-top: 1px solid var(--filet); }}
  .js .entree.ferme .corps {{ display: none; }}
  .corps p, .corps ul, .corps ol {{ margin: 0 0 10px; }}
  .corps ul, .corps ol {{ padding-left: 20px; }}
  .corps li {{ margin-bottom: 6px; }}
  .statut {{ font: 700 .66em/1 var(--ui); letter-spacing: .4px; padding: 3px 6px; border-radius: 3px; vertical-align: 2px; white-space: nowrap; }}
  .fait {{ background: #e3f1e8; color: #22603f; }} .verifier {{ background: #fbe7e3; color: #9a3324; }} .hypothese {{ background: #ece6f6; color: #5b3f8c; }}
  .remarque {{ background: var(--or-fond); border: 1px solid #ecd9ae; border-left: 5px solid var(--or-bord); border-radius: 4px; padding: 10px 14px 4px; margin: 14px 0 0; color: #3b2e17; font-size: .95em; }}
  .remarque .etiquette {{ font: 400 .85em/1 var(--titre-sc); letter-spacing: 1.5px; color: var(--or-texte); margin-bottom: 6px; text-transform: uppercase; }}
  .remarque p {{ margin: 0 0 8px; }}
  mark {{ background: #ffe28a; color: inherit; border-radius: 2px; padding: 0 1px; }}
  .sommaire-impression {{ display: none; }}
  .pied {{ color: var(--gris); font-size: .85em; margin-top: 30px; text-align: center; }}
  @media (max-width: 560px) {{
    body {{ font-size: 16px; }}
    header img {{ width: 60px; }}
    h1 {{ font-size: 1.55em; }}
    .jour {{ padding-left: 16px; }}
    .jour h2::before {{ left: -24px; }}
    .tete {{ padding: 12px 40px 12px 14px; }}
    .tete::after {{ right: 16px; }}
    .corps {{ padding: 12px 14px 16px; }}
  }}
  @page {{ size: A4; margin: 14mm 14mm; }}
  @media print {{
    body {{ background: #fff; font-size: 10pt; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    .page {{ max-width: none; padding: 0; }}
    .outils, .filtres, .ecran, .nouveau, .pied, .tete::after {{ display: none !important; }}
    .js .entree.ferme .corps {{ display: block; }}
    .legende {{ margin-bottom: 10px; }}
    .sommaire-impression {{ display: block; break-after: page; }}
    .sommaire-impression h2 {{ font: 400 1.4em var(--titre-sc); color: var(--azur); margin: 10px 0 8px; }}
    .sommaire-impression > ol {{ list-style: none; padding: 0; margin: 0; }}
    .sommaire-impression > ol > li {{ display: grid; grid-template-columns: 9.5em 1fr; gap: 10px; padding: 5px 0; border-top: 1px solid var(--filet); break-inside: avoid; }}
    .sommaire-impression .date {{ font-weight: 600; color: var(--azur); }}
    .sommaire-impression ul {{ margin: 0; padding-left: 14px; }}
    .jour h2::before {{ border-color: #fff; }}
    .tete {{ padding: 10px 14px 4px; }}
    .corps {{ border-top: 0; padding-top: 6px; }}
    .entree {{ break-inside: avoid-page; }}
    .remarque {{ break-inside: avoid; }}
    h2, h3 {{ break-after: avoid; }}
  }}
</style></head><body><div class="page">
<header>{entete_img}
<div><h1>{L['titre']}</h1>
<p class="sous-titre">{sous + ' · ' if sous else ''}{total} {L['entrees'] if total > 1 else L['entree']} · {L['maj']} {derniere}</p></div></header>
<div class="outils" role="search">
<input type="search" id="chercher" placeholder="{L['chercher']}" aria-label="{L['chercher_aria']}" autocomplete="off">
<button type="button" class="bouton" id="ordre" hidden></button>
<button type="button" class="bouton" id="tout" hidden></button>
<p class="resultat" id="resultat" aria-live="polite"></p>
</div>
<div class="filtres" role="group" aria-label="{L['filtres_aria']}">{filtres}</div>
<p class="legende">{L['legende']}</p>
<nav class="sommaire-impression"><h2>{L['sommaire']}</h2><ol>{''.join(sommaire)}</ol></nav>
<div id="journal">{''.join(blocs)}</div>
<p class="pied">{L['pied']}</p>
</div>
<script>
(function () {{
  if (/[?&]impression\\b/.test(location.search)) return;
  var T = {json.dumps(L['js'], ensure_ascii=False)};
  document.documentElement.classList.add('js');
  var journal = document.getElementById('journal');
  var jours = Array.from(journal.querySelectorAll('.jour'));
  var entrees = Array.from(journal.querySelectorAll('.entree'));
  var champ = document.getElementById('chercher'), resultat = document.getElementById('resultat');
  var bOrdre = document.getElementById('ordre'), bTout = document.getElementById('tout');
  var filtre = '', avantRecherche = false;
  var norm = function (s) {{ return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase(); }};
  jours.forEach(function (j) {{ j._e = Array.from(j.querySelectorAll('.entree')); }});
  entrees.forEach(function (e) {{
    e._t = e.querySelector('.titre'); e._c = e.querySelector('.corps');
    e._ht = e._t.innerHTML; e._hc = e._c.innerHTML; e._n = norm(e.textContent);
    e.querySelector('.tete').addEventListener('click', function () {{ ouvrir(e, e.classList.contains('ferme')); majTout(); }});
  }});

  function ouvrir(e, oui) {{
    e.classList.toggle('ferme', !oui);
    e.querySelector('.tete').setAttribute('aria-expanded', oui ? 'true' : 'false');
  }}
  function visibles() {{ return entrees.filter(function (e) {{ return !e.hidden; }}); }}
  function majTout() {{
    bTout.textContent = visibles().some(function (e) {{ return e.classList.contains('ferme'); }}) ? T.ouvrir : T.replier;
  }}
  function parDefaut() {{
    var cible = location.hash && document.getElementById(location.hash.slice(1));
    entrees.forEach(function (e) {{
      ouvrir(e, cible ? cible.contains(e) || e === cible : jours[jours.length - 1].contains(e));
    }});
    majTout();
  }}

  var recent = true;
  try {{ recent = localStorage.getItem('journal-recherche-ordre') !== 'ancien'; }} catch (err) {{}}
  function ordonner() {{
    (recent ? jours.slice().reverse() : jours).forEach(function (j) {{
      journal.appendChild(j);
      var boite = j.querySelector('.entrees');
      (recent ? j._e.slice().reverse() : j._e).forEach(function (e) {{ boite.appendChild(e); }});
    }});
    bOrdre.textContent = '\\u2191\\u2193 ' + (recent ? T.recent : T.ancien);
  }}
  bOrdre.addEventListener('click', function () {{
    recent = !recent;
    try {{ localStorage.setItem('journal-recherche-ordre', recent ? 'recent' : 'ancien'); }} catch (err) {{}}
    ordonner();
  }});
  bTout.addEventListener('click', function () {{
    var v = visibles(), fermee = v.some(function (e) {{ return e.classList.contains('ferme'); }});
    v.forEach(function (e) {{ ouvrir(e, fermee); }});
    majTout();
  }});

  function surligner(el, mots) {{
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), noeuds = [];
    while (w.nextNode()) noeuds.push(w.currentNode);
    noeuds.forEach(function (n) {{
      var s = n.nodeValue, ns = '', plages = [], fus = [];
      for (var i = 0; i < s.length; i++) {{ var c = norm(s[i]); ns += c.length === 1 ? c : s[i]; }}
      mots.forEach(function (m) {{
        for (var k = ns.indexOf(m); k !== -1; k = ns.indexOf(m, k + m.length)) plages.push([k, k + m.length]);
      }});
      if (!plages.length) return;
      plages.sort(function (a, b) {{ return a[0] - b[0]; }}).forEach(function (p) {{
        var d = fus[fus.length - 1];
        if (d && p[0] <= d[1]) d[1] = Math.max(d[1], p[1]); else fus.push(p.slice());
      }});
      var frag = document.createDocumentFragment(), pos = 0;
      fus.forEach(function (p) {{
        if (p[0] > pos) frag.appendChild(document.createTextNode(s.slice(pos, p[0])));
        var mk = document.createElement('mark'); mk.textContent = s.slice(p[0], p[1]); frag.appendChild(mk);
        pos = p[1];
      }});
      if (pos < s.length) frag.appendChild(document.createTextNode(s.slice(pos)));
      n.parentNode.replaceChild(frag, n);
    }});
  }}
  function appliquer() {{
    var mots = norm(champ.value).split(/\\s+/).filter(Boolean), n = 0;
    entrees.forEach(function (e) {{
      e._t.innerHTML = e._ht; e._c.innerHTML = e._hc;
      var ok = (!filtre || e.dataset.types.split(' ').indexOf(filtre) !== -1)
        && mots.every(function (m) {{ return e._n.indexOf(m) !== -1; }});
      e.hidden = !ok;
      if (ok) {{ n++; if (mots.length) {{ surligner(e._t, mots); surligner(e._c, mots); ouvrir(e, true); }} }}
    }});
    jours.forEach(function (j) {{ j.hidden = !j._e.some(function (e) {{ return !e.hidden; }}); }});
    if (!mots.length && avantRecherche) parDefaut();
    avantRecherche = mots.length > 0;
    var haut = document.querySelector('.filtres').offsetTop - 70;
    if (window.scrollY > haut) window.scrollTo(0, haut);
    resultat.textContent = !(mots.length || filtre) ? '' : n === 0 ? T.rien : n === 1 ? T.trouve1 : T.trouveN.replace('{{n}}', n);
    majTout();
  }}
  champ.addEventListener('input', appliquer);
  Array.from(document.querySelectorAll('.filtre')).forEach(function (b) {{
    b.addEventListener('click', function () {{
      filtre = b.dataset.type === filtre ? '' : b.dataset.type;
      Array.from(document.querySelectorAll('.filtre')).forEach(function (x) {{
        x.setAttribute('aria-pressed', String(x.dataset.type === filtre));
      }});
      appliquer();
    }});
  }});

  bOrdre.hidden = bTout.hidden = false;
  ordonner();
  parDefaut();
  if (location.hash && document.getElementById(location.hash.slice(1))) document.getElementById(location.hash.slice(1)).scrollIntoView();
}})();
</script>
</body></html>
'''
if '.remarque {' not in page:
    sys.exit('Style du cadre Remarque introuvable dans la page.')
open(sortie, 'w', encoding='utf-8').write(page)
PY

"$CHROME" --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --virtual-time-budget=8000 \
  --print-to-pdf="$DOSSIER/$NOM.pdf" "file://$DOSSIER/$NOM.html?impression" 2>/dev/null

if [ -n "$COPIE_DANS" ] && [ -d "$COPIE_DANS" ]; then
  cp "$DOSSIER/$NOM.html" "$DOSSIER/$NOM.pdf" "$COPIE_DANS/"
  echo "Copié dans : $COPIE_DANS"
fi
echo "Journal mis en page : $DOSSIER/$NOM.html et .pdf"
