#!/usr/bin/env bash
# Met la carte en ligne : projet Railway grove-tullaghanbrogue, service carte-grove.
# Publie carte.html (racine) et en/carte-en.html (version anglaise, sous /en/) tels qu'ils sont dans le dernier commit, et rien d'autre du dépôt.
# Jamais depuis le répertoire de travail : un fichier en cours d'écriture partirait dans le build.
# Ne pas ajouter -y à `railway up` : sans projet lié, -y crée un NOUVEAU projet.
set -euo pipefail

PROJECT=5e7445dd-3e1d-4e32-86c9-1ecf41465cdd
ENVIRONMENT=production
SERVICE=carte-grove

cd "$(git rev-parse --show-toplevel)"
git diff --quiet HEAD -- carte.html en/carte-en.html || echo "Attention : carte.html a des modifications non commitées. C'est la version du dernier commit qui part."

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir "$TMP/public"
git show HEAD:carte.html > "$TMP/public/index.html"
mkdir "$TMP/public/en"
git show HEAD:en/carte-en.html > "$TMP/public/en/index.html"
cat > "$TMP/package.json" <<'EOF'
{
  "name": "carte-grove",
  "private": true,
  "scripts": { "start": "serve public -l tcp://0.0.0.0:${PORT:-3000}" },
  "dependencies": { "serve": "^14.2.4" }
}
EOF

# Lancé depuis le dossier exporté : `railway up <chemin>` hors du dossier courant échoue (« prefix not found »).
cd "$TMP"
railway up -p "$PROJECT" -e "$ENVIRONMENT" -s "$SERVICE" --ci < /dev/null
