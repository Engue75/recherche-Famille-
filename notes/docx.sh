#!/usr/bin/env bash
# Version Word d'un rapport au père (pour qu'il annote avec le suivi des modifications).
# Usage : notes/docx.sh notes/AAAA-MM-JJ-sujet.md "Titre" notes/Nom.docx   (Mac : marked + textutil)
set -euo pipefail
SRC="$1"; TITRE="$2"; OUT="$3"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
npx --yes marked@12 --gfm -i "$SRC" -o "$TMP/corps.html"
{ printf '<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>%s</title><style>body{font-family:Georgia,serif;font-size:11pt;line-height:1.4}h1{font-size:18pt;color:#16233f}h2{font-size:14pt;color:#16233f}h3{font-size:12pt}table{border-collapse:collapse}td,th{border:1px solid #999;padding:3pt}</style></head><body><h1>%s</h1>' "$TITRE" "$TITRE"
  sed 's#<img [^>]*>##g' "$TMP/corps.html"; echo '</body></html>'; } > "$TMP/doc.html"
textutil -convert docx -format html -inputencoding UTF-8 "$TMP/doc.html" -output "$OUT"
echo "Word : $OUT"
