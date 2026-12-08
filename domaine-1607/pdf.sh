#!/usr/bin/env bash
# Met en page domaine-1607/DOMAINE-1607.md (Markdown → HTML → Chrome) et copie le PDF dans le dossier du Bureau.
# À relancer après modification du texte ou de la figure (python3 domaine-1607/figure.py).
set -euo pipefail

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
REPO="$(git rev-parse --show-toplevel)"
# Version anglaise : LANGUE=en domaine-1607/pdf.sh (source en/DOMAINE-1607.en.md).
LANGUE="${LANGUE:-fr}"
if [ "$LANGUE" = en ]; then
  SRC="$REPO/en/DOMAINE-1607.en.md"; BASE="$REPO/en"; PDF="$REPO/en/St-Leger-Estate-1607.en.pdf"; TITRE="The estate of Edmund St Leger in 1607"
  BUREAU="$HOME/Desktop/RECHERCHE ST LEGER /Recherches St leger/English version/6 - The St Leger estate in 1607, map and method.pdf"
else
  SRC="$REPO/domaine-1607/DOMAINE-1607.md"; BASE="$REPO"; PDF="$REPO/domaine-1607/Domaine-St-Leger-1607.pdf"; TITRE="Le domaine d'Edmund St Leger en 1607"
  BUREAU="$HOME/Desktop/RECHERCHE ST LEGER /Recherches St leger/Cartes/6 - Domaine St Leger de 1607, carte et méthode.pdf"
fi
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

npx --yes marked@12 --gfm -i "$SRC" -o "$TMP/corps.html"
python3 - "$TMP/corps.html" <<'PY'
import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
t = re.sub(r'<p><img src="([^"]+)" alt="([^"]*)"></p>',
           r'<figure><img src="\1" alt="\2"><figcaption>\2</figcaption></figure>', t)
open(p, 'w', encoding='utf-8').write(t)
PY

cat > "$TMP/doc.html" <<HTML
<!doctype html>
<html lang="$LANGUE"><head><meta charset="utf-8">
<base href="file://$BASE/">
<title>$TITRE</title>
<style>
  @page { size: A4; margin: 14mm; }
  body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 9.6pt; line-height: 1.45; color: #1d1d1f; margin: 0; }
  h1 { font-size: 19pt; color: #16233f; margin: 0 0 3pt; }
  .byline { color: #6b7280; font-size: 9pt; margin: 0 0 10pt; }
  h2 { font-size: 12.5pt; color: #16233f; border-bottom: 1px solid #d9dee7; padding-bottom: 3pt; margin: 16pt 0 7pt; break-after: avoid; }
  p { margin: 0 0 7pt; }
  ol, ul { margin: 0 0 8pt; padding-left: 15pt; }
  li { margin-bottom: 4pt; }
  a { color: #1a5fb4; text-decoration: none; }
  table { border-collapse: collapse; width: 100%; font-size: 8.4pt; line-height: 1.35; margin: 5pt 0 10pt; }
  th { background: #eef2f7; text-align: left; font-weight: 600; }
  th, td { border: 1px solid #d9dee7; padding: 4pt 5pt; vertical-align: top; }
  tr { break-inside: avoid; }
  figure { margin: 6pt 0 4pt; break-inside: avoid; }
  figure img { width: 100%; border: 1px solid #d9dee7; }
  figcaption { font-size: 8pt; color: #6b7280; margin-top: 3pt; }
  .legende { display: flex; flex-wrap: wrap; gap: 3pt 14pt; font-size: 8.3pt; margin: 4pt 0 6pt; }
  .legende i { display: inline-block; width: 10pt; height: 10pt; border: 1px solid #8a6d2f; vertical-align: -1.5pt; margin-right: 4pt; }
</style></head><body>
HTML
cat "$TMP/corps.html" >> "$TMP/doc.html"
echo '</body></html>' >> "$TMP/doc.html"

"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --virtual-time-budget=5000 \
  --print-to-pdf="$PDF" "file://$TMP/doc.html" 2>/dev/null
cp "$PDF" "$BUREAU"
echo "PDF : $PDF (copié sur le Bureau)"
