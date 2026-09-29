#!/usr/bin/env bash
# Régénère Grove-Tullaghanbrogue-St-Leger.pdf à partir de SYNTHESE.md (Markdown → HTML → Chrome sans interface).
# À relancer après toute modification de SYNTHESE.md ou de plan-grove.svg.
set -euo pipefail

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
REPO="$(git rev-parse --show-toplevel)"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

npx --yes marked@12 --gfm -i "$REPO/SYNTHESE.md" -o "$TMP/corps.html"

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
<html lang="fr"><head><meta charset="utf-8">
<base href="file://$REPO/">
<title>Grove / Tullaghanbrogue — le manoir des St Leger</title>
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
  .alert { border-left: 3px solid #c0392b; background: #fdf0ee; padding: 6pt 9pt; margin: 8pt 0 10pt; }
</style></head><body>
EOF
cat "$TMP/corps.html" >> "$TMP/synthese.html"
echo '</body></html>' >> "$TMP/synthese.html"

"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files \
  --print-to-pdf="$REPO/Grove-Tullaghanbrogue-St-Leger.pdf" "file://$TMP/synthese.html" 2>/dev/null
echo "PDF régénéré : $REPO/Grove-Tullaghanbrogue-St-Leger.pdf"
