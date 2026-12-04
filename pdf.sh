#!/usr/bin/env bash
# Régénère Grove-Tullaghanbrogue-St-Leger.pdf à partir de SYNTHESE.md (Markdown → HTML → Chrome sans interface).
# À relancer après toute modification de SYNTHESE.md ou de plan-grove.svg.
# Réutilisable pour d'autres documents (versions anglaises : en/pdf-en.sh) : SRC, OUT, LANGUE, TITRE, SOUS_TITRE, BANDEAU, ALT.
set -euo pipefail

CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
# Session cloud : Chromium de /opt/pw-browsers (polices du Mac remplacées : Helvetica Neue → Liberation Sans).
[ -x "$CHROME" ] || CHROME="$(ls -d /opt/pw-browsers/chromium-*/chrome-linux*/chrome 2>/dev/null | head -1)"
REPO="$(git rev-parse --show-toplevel)"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

SRC="${SRC:-$REPO/SYNTHESE.md}"
OUT="${OUT:-$REPO/Grove-Tullaghanbrogue-St-Leger.pdf}"
LANGUE="${LANGUE:-fr}"
TITRE="${TITRE:-Grove / Tullaghanbrogue}"
SOUS_TITRE="${SOUS_TITRE:-Le manoir des St Leger et le domaine de 1607}"
BANDEAU="${BANDEAU:-RECHERCHE ST LEGER · OCTOBRE 2026}"
ALT_FR="Armes de la famille de Saint Leger : d'azur fretté d'argent, au chef d'or"
ALT="${ALT:-$ALT_FR}"
BASE="${BASE:-$REPO}"

npx --yes marked@12 --gfm -i "$SRC" -o "$TMP/corps.html"

# Le texte alternatif du plan devient sa légende.
python3 - "$TMP/corps.html" <<'PY'
import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
t = re.sub(r'<p><img src="([^"]+)" alt="([^"]*)"></p>',
           r'<figure><img src="\1" alt="\2"><figcaption>\2</figcaption></figure>', t)
open(p, 'w', encoding='utf-8').write(t)
PY

cat > "$TMP/synthese.html" <<EOF
<!doctype html>
<html lang="$LANGUE"><head><meta charset="utf-8">
<base href="file://$BASE/">
<title>$TITRE — $SOUS_TITRE</title>
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=IM+Fell+English+SC&display=block" rel="stylesheet">
<style>
  @page { size: A4; margin: 14mm 14mm; }
  body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 9.5pt; line-height: 1.45; color: #1d1d1f; margin: 0; }
  h1 { font-size: 20pt; line-height: 1.15; color: #16233f; margin: 0 0 4pt; }
  .byline { color: #6b7280; font-size: 9pt; margin: 0 0 12pt; }
  h2 { font-size: 13pt; color: #16233f; border-bottom: 1px solid #d9dee7; padding-bottom: 3pt; margin: 18pt 0 8pt; break-after: avoid; }
  p { margin: 0 0 7pt; }
  ul { margin: 0 0 8pt; padding-left: 14pt; }
  li { margin-bottom: 3pt; }
  a { color: #1a5fb4; text-decoration: none; }
  a[href*="SMRS%2CKK"] { white-space: nowrap; }
  table { border-collapse: collapse; width: 100%; font-size: 8.3pt; line-height: 1.35; margin: 6pt 0 10pt; }
  th { background: #eef2f7; text-align: left; font-weight: 600; }
  th, td { border: 1px solid #d9dee7; padding: 4pt 5pt; vertical-align: top; }
  tr { break-inside: avoid; }
  figure { margin: 8pt 0 10pt; }
  figure img { width: 100%; }
  figcaption { font-size: 8pt; color: #6b7280; margin-top: 3pt; }
  @page cover { margin: 0; }
  .cover { page: cover; height: 297mm; background: #f0e2c2; display: flex; flex-direction: column; align-items: center; justify-content: center; break-after: page; font-family: "IM Fell English", serif; color: #2b1d12; }
  .cover img { width: 118mm; box-shadow: 0 1mm 4mm rgba(60,40,10,.25); }
  .cover .t { font-family: "IM Fell English SC", serif; font-size: 25pt; letter-spacing: 2pt; margin: 14mm 0 2mm; }
  .cover .s { font-style: italic; font-size: 14pt; }
  .cover .d { font-family: "IM Fell English SC", serif; font-size: 10pt; letter-spacing: 3pt; margin-top: 10mm; }
  .alert { border-left: 3px solid #c0392b; background: #fdf0ee; padding: 6pt 9pt; margin: 8pt 0 10pt; }
</style></head><body>
<section class="cover"><img src="file://$REPO/blason.jpg" alt="$ALT">
<div class="t">$TITRE</div><div class="s">$SOUS_TITRE</div><div class="d">$BANDEAU</div></section>
EOF
cat "$TMP/corps.html" >> "$TMP/synthese.html"
echo '</body></html>' >> "$TMP/synthese.html"

"$CHROME" --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --virtual-time-budget=8000 \
  --print-to-pdf="$OUT" "file://$TMP/synthese.html" 2>/dev/null
echo "PDF régénéré : $OUT"
