#!/usr/bin/env bash
# Met en page un rapport (notes/*.md → HTML → Chrome → PDF), avec une page de couverture.
# Usage : outils/pdf.sh notes/AAAA-MM-JJ-sujet.md "Titre" "Sous-titre" notes/Nom-du-rapport.pdf ["Nom de la copie.pdf"]
# Réglages dans famille.conf : FAMILLE (bandeau de la couverture), IMAGE (image de couverture, facultative),
# COPIE_DANS (dossier où copier le PDF, facultatif ; le 5e argument donne le nom de la copie).
# Marche sur le Mac (Google Chrome), sous Linux (google-chrome, chromium) et en session cloud (Chromium de /opt/pw-browsers), ou CHROME=….
# Les polices IM Fell sont téléchargées par curl et chargées en local : le Chromium des sessions cloud
# ne fait pas confiance au proxy pour fonts.googleapis.com, curl si.
set -euo pipefail

REPO="$(git rev-parse --show-toplevel)"
# famille.conf d'abord : il définit aussi TITRE_JOURNAL et SOUS_TITRE (ceux du journal), que les arguments remplacent ici.
[ -f "$REPO/famille.conf" ] && . "$REPO/famille.conf"
FAMILLE="${FAMILLE:-}"; IMAGE="${IMAGE:-}"; COPIE_DANS="${COPIE_DANS:-}"
SRC="$1"; TITRE="$2"; SOUS_TITRE="$3"; PDF="$4"; COPIE_NOM="${5:-}"
case "$SRC" in /*) ;; *) SRC="$REPO/$SRC" ;; esac
case "$PDF" in /*) ;; *) PDF="$REPO/$PDF" ;; esac
BASE="$(dirname "$SRC")"

if [ -n "${CHROME:-}" ]; then :
elif [ -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ]; then CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
elif command -v google-chrome >/dev/null; then CHROME="$(command -v google-chrome)"
elif command -v chromium >/dev/null; then CHROME="$(command -v chromium)"
else CHROME="$(ls -d /opt/pw-browsers/chromium-*/chrome-linux*/chrome 2>/dev/null | head -1)"; fi
[ -x "$CHROME" ] || { echo "Chrome introuvable (définir CHROME=…)" >&2; exit 1; }

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# Polices : CSS de Google Fonts réécrite vers des fichiers locaux.
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
POLICES=""
if curl -fsS -m 30 -A "$UA" -o "$TMP/fonts.css" "https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=IM+Fell+English+SC&display=block"; then
  python3 - "$TMP" "$UA" <<'PY'
import re, subprocess, sys
tmp, ua = sys.argv[1], sys.argv[2]
css = open(f'{tmp}/fonts.css', encoding='utf-8').read()
for i, url in enumerate(sorted(set(re.findall(r'url\((https://[^)]+)\)', css)))):
    f = f'font{i}.woff2'
    subprocess.run(['curl', '-fsS', '-m', '30', '-A', ua, '-o', f'{tmp}/{f}', url], check=True)
    css = css.replace(url, f'file://{tmp}/{f}')
open(f'{tmp}/fonts.css', 'w', encoding='utf-8').write(css)
PY
  POLICES="<link rel=\"stylesheet\" href=\"file://$TMP/fonts.css\">"
fi

npx --yes marked@12 --gfm -i "$SRC" -o "$TMP/corps.html"
python3 - "$TMP/corps.html" <<'PY'
import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
t = re.sub(r'<p><img src="([^"]+)" alt="([^"]*)"></p>',
           r'<figure><img src="\1" alt="\2"><figcaption>\2</figcaption></figure>', t)
open(p, 'w', encoding='utf-8').write(t)
PY

MOIS=$(LC_ALL=C date +%m)
case "$MOIS" in 01) M=JANVIER;; 02) M=FÉVRIER;; 03) M=MARS;; 04) M=AVRIL;; 05) M=MAI;; 06) M=JUIN;; 07) M=JUILLET;; 08) M=AOÛT;; 09) M=SEPTEMBRE;; 10) M=OCTOBRE;; 11) M=NOVEMBRE;; 12) M=DÉCEMBRE;; esac

cat > "$TMP/doc.html" <<HTML
<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<base href="file://$BASE/">
<title>$TITRE — $SOUS_TITRE</title>
$POLICES
<style>
  @page { size: A4; margin: 14mm 14mm; }
  body { font-family: "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif; font-size: 9.6pt; line-height: 1.45; color: #1d1d1f; margin: 0; }
  h2 { font-size: 13pt; color: #16233f; border-bottom: 1px solid #d9dee7; padding-bottom: 3pt; margin: 16pt 0 7pt; break-after: avoid; }
  h3 { font-size: 10.8pt; color: #16233f; margin: 11pt 0 5pt; break-after: avoid; }
  p { margin: 0 0 7pt; }
  ol, ul { margin: 0 0 8pt; padding-left: 15pt; }
  li { margin-bottom: 4pt; }
  a { color: #1a5fb4; text-decoration: none; }
  code { font-size: 8.6pt; background: #f3f4f6; padding: 0 2pt; }
  figure { margin: 6pt 0 8pt; break-inside: avoid; }
  figure img { max-width: 100%; max-height: 150mm; border: 1px solid #d9dee7; }
  figcaption { font-size: 8pt; color: #6b7280; margin-top: 3pt; }
</style></head><body>
HTML
cat "$TMP/corps.html" >> "$TMP/doc.html"
echo '</body></html>' >> "$TMP/doc.html"

# Couverture : une page à part (marge nulle), assemblée ensuite avec le corps.
COUV_IMG=""; [ -n "$IMAGE" ] && [ -f "$REPO/$IMAGE" ] && COUV_IMG="<img src=\"file://$REPO/$IMAGE\" alt=\"\">"
BANDEAU="RECHERCHE${FAMILLE:+ $(printf '%s' "$FAMILLE" | tr '[:lower:]' '[:upper:]')}"
cat > "$TMP/couv.html" <<HTML
<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>$TITRE</title>
$POLICES
<style>
  @page { size: A4; margin: 0; }
  html, body { margin: 0; }
  .cover { width: 210mm; height: 296mm; background: #f0e2c2; display: flex; flex-direction: column; align-items: center; justify-content: center; font-family: "IM Fell English", Georgia, serif; color: #2b1d12; text-align: center; overflow: hidden; }
  .cover img { width: 110mm; box-shadow: 0 1mm 4mm rgba(60,40,10,.25); }
  .cover .t { font-family: "IM Fell English SC", Georgia, serif; font-size: 24pt; letter-spacing: 1.5pt; margin: 14mm 12mm 2mm; }
  .cover .s { font-style: italic; font-size: 14pt; }
  .cover .d { font-family: "IM Fell English SC", Georgia, serif; font-size: 10pt; letter-spacing: 3pt; margin-top: 10mm; }
</style></head><body>
<section class="cover">$COUV_IMG
<div class="t">$TITRE</div><div class="s">$SOUS_TITRE</div><div class="d">$BANDEAU · $M $(date +%Y)</div></section>
</body></html>
HTML

for f in couv doc; do
  "$CHROME" --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --virtual-time-budget=8000 \
    --print-to-pdf="$TMP/$f.pdf" "file://$TMP/$f.html" 2>/dev/null
done
# Assemblage : pdfunite (poppler), qpdf, ou pypdf (pip install pypdf) ; sur le Mac : brew install poppler.
if command -v pdfunite >/dev/null; then pdfunite "$TMP/couv.pdf" "$TMP/doc.pdf" "$PDF"
elif command -v qpdf >/dev/null; then qpdf --empty --pages "$TMP/couv.pdf" "$TMP/doc.pdf" -- "$PDF"
else python3 -c 'import sys; from pypdf import PdfWriter; w=PdfWriter(); [w.append(f) for f in sys.argv[1:3]]; w.write(sys.argv[3])' "$TMP/couv.pdf" "$TMP/doc.pdf" "$PDF" \
  || { echo "Assemblage impossible : installer poppler (pdfunite) ou pypdf." >&2; exit 1; }; fi
echo "PDF : $PDF"

if [ -n "$COPIE_DANS" ] && [ -d "$COPIE_DANS" ]; then cp "$PDF" "$COPIE_DANS/${COPIE_NOM:-$(basename "$PDF")}"; echo "Copié dans : $COPIE_DANS"; fi
