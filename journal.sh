#!/usr/bin/env bash
# Met en page le journal chronologique : journal.md → page web + PDF, puis copie dans le dossier du Bureau.
# À relancer après chaque nouvelle entrée de "Journal Chronologique St Leger/journal.md".
# Version anglaise : LANGUE=en ./journal.sh (source en/journal.en.md, copie dans « English version » sur le Bureau).
set -euo pipefail

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
REPO="$(git rev-parse --show-toplevel)"
LANGUE="${LANGUE:-fr}"
if [ "$LANGUE" = en ]; then
  SOURCE="$REPO/en/journal.en.md"; DOSSIER="$REPO/en"; NOM="St Leger Research Journal"
  BUREAU="$HOME/Desktop/RECHERCHE ST LEGER /Recherches St leger/English version/$NOM"
else
  DOSSIER="$REPO/Journal Chronologique St Leger"; SOURCE="$DOSSIER/journal.md"; NOM="Journal Chronologique St Leger"
  BUREAU="$HOME/Desktop/RECHERCHE ST LEGER /Recherches St leger/$NOM"
fi
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

npx --yes marked@12 --gfm -i "$SOURCE" -o "$TMP/corps.html"
sips -Z 220 "$REPO/blason.jpg" --out "$TMP/blason.jpg" >/dev/null

python3 - "$TMP/corps.html" "$TMP/blason.jpg" "$DOSSIER/$NOM.html" "$LANGUE" <<'PY'
import base64, datetime, re, sys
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
L = dict(remarque='Note', fichiers='Files:', statuts=(('FACT', 'fait'), ('TO BE VERIFIED', 'verifier'), ('HYPOTHESIS', 'hypothese'), ('STRONG HYPOTHESIS', 'hypothese'), ('NEGATIVE FACT', 'fait')),
         entree='entry', entrees='entries', titre='St Leger Research Journal', maj='last updated', lang='en',
         alt="Arms of the de Saint Léger family: azure fretty argent, a chief or", pied='St Leger research · Grove / Tullaghanbrogue, Co. Kilkenny') if EN else \
    dict(remarque='Remarque', fichiers='Fichiers :', statuts=(('FAIT', 'fait'), ('À VÉRIFIER', 'verifier'), ('HYPOTHÈSE', 'hypothese')),
         entree='entrée', entrees='entrées', titre='Journal chronologique St Leger', maj='dernière mise à jour le', lang='fr',
         alt="Armes de la famille de Saint Léger : d'azur fretté d'argent, au chef d'or", pied='Recherche St Leger · Grove / Tullaghanbrogue, Co. Kilkenny')

# Cadre « Remarque » : les blocs > [!NOTE] du Markdown.
t = re.sub(r'<blockquote>\s*<p>\[!NOTE\]\s*(.*?)</blockquote>',
           r'<aside class="remarque"><div class="etiquette">' + L['remarque'] + r'</div><p>\1</aside>', t, flags=re.S)

# Statuts en pastilles.
for st, cl in sorted(L['statuts'], key=lambda x: -len(x[0])):
    t = t.replace(f'[{st}]', f'<span class="statut {cl}">{st}</span>')

# Ligne « Type · Fichiers : … » sous chaque titre d'entrée.
def meta(m):
    types = [x.strip() for x in m.group(1).split(',')]
    if not all(x in TYPES for x in types):
        return m.group(0)
    puces = ''.join(f'<span class="type t-{TYPES[x]}">{x}</span>' for x in types)
    fichiers = f'<span class="fichiers">{m.group(2)}</span>' if m.group(2) else ''
    return f'<p class="meta">{puces}{fichiers}</p>'
t = re.sub(r'<p>([^<·]+?)(?: · ' + re.escape(L['fichiers']) + r' (.*?))?</p>', meta, t)

# Jours (h2 = date ISO) et entrées (h3) en sections et cartes, avec sommaire.
morceaux = re.split(r'(?=<h2>)|(?=<h3>)', t)
html, sommaire, jour_ouvert, entree_ouverte, compte = [], [], False, False, {}
for m in morceaux:
    h2 = re.match(r'<h2>(\d{4}-\d{2}-\d{2})</h2>', m)
    if h2:
        if entree_ouverte: html.append('</article>'); entree_ouverte = False
        if jour_ouvert: html.append('</section>')
        iso = h2.group(1)
        sommaire.append(iso); compte[iso] = 0
        html.append(f'<section class="jour" id="j-{iso}"><h2>{date_fr(iso)}</h2>' + m[h2.end():])
        jour_ouvert = True
    elif m.startswith('<h3>'):
        if entree_ouverte: html.append('</article>')
        compte[sommaire[-1]] += 1
        html.append(f'<article class="entree">{m}')
        entree_ouverte = True
    else:
        html.append(m)
if entree_ouverte: html.append('</article>')
if jour_ouvert: html.append('</section>')
# Avant le premier jour : le h1 du Markdown (remplacé par l'en-tête) et l'introduction.
html[0] = '<div class="intro">' + re.sub(r'<h1>.*?</h1>\s*', '', html[0], count=1, flags=re.S) + '</div>'
corps_html = ''.join(html)

liens = ''.join(
    f'<li><a href="#j-{iso}">{date_fr(iso, False)}</a><span>{compte[iso]} {L["entrees"] if compte[iso] > 1 else L["entree"]}</span></li>'
    for iso in sommaire)
total = sum(compte.values())
derniere = date_fr(sommaire[-1], False) if sommaire else ''
img = base64.b64encode(open(blason, 'rb').read()).decode()

page = f'''<!doctype html>
<html lang="{L['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{L['titre']}</title>
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=IM+Fell+English+SC&display=swap" rel="stylesheet">
<style>
  :root {{
    --encre: #1f1b16; --papier: #f7f2e8; --carte: #fffdf8; --filet: #e3d8c4; --gris: #6f665a;
    --azur: #16233f; --lien: #1a5fb4;
    --or-fond: #fbf0d6; --or-bord: #c08a2c; --or-texte: #7a5310;
    --titre: "IM Fell English", "Iowan Old Style", Palatino, Georgia, serif;
    --titre-sc: "IM Fell English SC", "Iowan Old Style", Palatino, Georgia, serif;
    --texte: "Iowan Old Style", Palatino, Georgia, serif;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--papier); color: var(--encre); font: 17px/1.55 var(--texte); }}
  .page {{ max-width: 780px; margin: 0 auto; padding: 40px 16px 80px; }}
  header {{ display: flex; gap: 22px; align-items: center; margin-bottom: 8px; }}
  header img {{ width: 88px; height: auto; border-radius: 3px; box-shadow: 0 2px 8px rgba(60,40,10,.2); }}
  h1 {{ font: 400 2.1em/1.1 var(--titre-sc); color: var(--azur); margin: 0 0 6px; letter-spacing: .5px; }}
  .sous-titre {{ color: var(--gris); font-size: .95em; margin: 0; }}
  .intro p {{ margin: 0 0 10px; }}
  .sommaire {{ list-style: none; padding: 0; margin: 22px 0 34px; display: flex; flex-wrap: wrap; gap: 8px; }}
  .sommaire li {{ background: var(--carte); border: 1px solid var(--filet); border-radius: 999px; padding: 4px 14px; font-size: .9em; }}
  .sommaire a {{ color: var(--azur); text-decoration: none; font-weight: 600; }}
  .sommaire span {{ color: var(--gris); margin-left: 8px; }}
  .jour {{ position: relative; border-left: 2px solid var(--filet); margin-left: 7px; padding-left: 24px; padding-bottom: 8px; }}
  .jour h2 {{ position: relative; font: 400 1.45em/1.2 var(--titre-sc); color: var(--azur); margin: 0 0 14px; padding-top: 6px; }}
  .jour h2::first-letter {{ text-transform: uppercase; }}
  .jour h2::before {{ content: ""; position: absolute; left: -32px; top: 12px; width: 14px; height: 14px; border-radius: 50%; background: var(--azur); border: 3px solid var(--papier); }}
  .entree {{ background: var(--carte); border: 1px solid var(--filet); border-radius: 6px; padding: 16px 20px 18px; margin: 0 0 18px; }}
  .entree h3 {{ font: 400 1.3em/1.25 var(--titre); color: var(--azur); margin: 0 0 8px; }}
  .entree p, .entree ul, .entree ol {{ margin: 0 0 10px; }}
  .entree ul, .entree ol {{ padding-left: 20px; }}
  .entree li {{ margin-bottom: 4px; }}
  a {{ color: var(--lien); }}
  .meta {{ display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 8px; font-size: .78em; }}
  .type {{ font: 600 .92em/1 -apple-system, "Helvetica Neue", Arial, sans-serif; letter-spacing: .4px; text-transform: uppercase; padding: 4px 8px; border-radius: 3px; color: #fff; }}
  .t-decouverte {{ background: #2f6f4e; }} .t-correction {{ background: #a63a2b; }} .t-maj {{ background: #5a6b80; }}
  .t-document {{ background: #1a5fb4; }} .t-carte {{ background: #0f766e; }} .t-dossier {{ background: #6b4fa3; }} .t-piste {{ background: #8a5a12; }}
  .fichiers {{ color: var(--gris); font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; }}
  .statut {{ font: 700 .66em/1 -apple-system, "Helvetica Neue", Arial, sans-serif; letter-spacing: .4px; padding: 3px 6px; border-radius: 3px; vertical-align: 2px; white-space: nowrap; }}
  .fait {{ background: #e3f1e8; color: #22603f; }} .verifier {{ background: #fbe7e3; color: #9a3324; }} .hypothese {{ background: #ece6f6; color: #5b3f8c; }}
  .remarque {{ background: var(--or-fond); border: 1px solid #ecd9ae; border-left: 5px solid var(--or-bord); border-radius: 4px; padding: 10px 14px 4px; margin: 14px 0 0; color: #3b2e17; font-size: .95em; }}
  .remarque .etiquette {{ font: 400 .85em/1 var(--titre-sc); letter-spacing: 1.5px; color: var(--or-texte); margin-bottom: 6px; text-transform: uppercase; }}
  .remarque p {{ margin: 0 0 8px; }}
  .pied {{ color: var(--gris); font-size: .85em; margin-top: 30px; text-align: center; }}
  @media (max-width: 560px) {{
    body {{ font-size: 16px; }}
    header img {{ width: 64px; }}
    h1 {{ font-size: 1.6em; }}
    .jour {{ padding-left: 16px; }}
    .jour h2::before {{ left: -24px; }}
    .entree {{ padding: 14px 14px 16px; }}
  }}
  @page {{ size: A4; margin: 14mm 14mm; }}
  @media print {{
    body {{ background: #fff; font-size: 10pt; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    .page {{ max-width: none; padding: 0; }}
    .sommaire, .pied {{ display: none; }}
    .jour h2::before {{ border-color: #fff; }}
    .entree {{ break-inside: avoid-page; }}
    .remarque {{ break-inside: avoid; }}
    h2, h3 {{ break-after: avoid; }}
  }}
</style></head><body><div class="page">
<header><img src="data:image/jpeg;base64,{img}" alt="{L['alt']}">
<div><h1>{L['titre']}</h1>
<p class="sous-titre">Grove / Tullaghanbrogue · {total} {L['entrees']} · {L['maj']} {derniere}</p></div></header>
<ul class="sommaire">{liens}</ul>
{corps_html}
<p class="pied">{L['pied']}</p>
</div></body></html>
'''
# Chaque entrée a sa remarque, et le cadre a bien son style.
sans_remarque = [re.sub(r'<.*?>', '', e.split('</h3>')[0]) for e in corps_html.split('<article class="entree">')[1:]
                 if 'class="remarque"' not in e.split('</article>')[0]]
if sans_remarque:
    sys.exit('Entrée sans cadre Remarque (> [!NOTE]) : ' + ' ; '.join(sans_remarque))
if '.remarque {' not in page:
    sys.exit('Style du cadre Remarque introuvable dans la page.')
open(sortie, 'w', encoding='utf-8').write(page)
PY

"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --virtual-time-budget=8000 \
  --print-to-pdf="$DOSSIER/$NOM.pdf" "file://$DOSSIER/$NOM.html" 2>/dev/null

if [ -d "$(dirname "$BUREAU")" ]; then
  mkdir -p "$BUREAU"
  cp "$DOSSIER/$NOM.html" "$DOSSIER/$NOM.pdf" "$BUREAU/"
  echo "Copié sur le Bureau : $BUREAU"
fi
echo "Journal mis en page : $DOSSIER/$NOM.html et .pdf"
