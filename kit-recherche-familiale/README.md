# Kit de recherche familiale

Un dossier prêt à l'emploi pour retrouver l'histoire de sa famille dans les archives avec **Claude Code** : la méthode, les agents, les demandes types, les sources et API déjà testées, et les outils qui produisent les rapports en PDF et le journal de recherche.

Ce kit vient d'une vraie recherche (une famille irlandaise du XIIIe au XVIIIe siècle, puis son passage en France), menée d'octobre à novembre 2026. Le kit n'en garde que la méthode : aucun résultat. Tout est à remplir pour **ta** famille.

La recherche d'origine est publique : c'est le reste du dépôt où se trouve ce dossier, <https://github.com/Engue75/grove-tullaghanbrogue>. Elle montre sur un cas réel ce que le kit produit : rapports, journal, carte, sources, corrections.

## Par où commencer

1. **[GUIDE.md](GUIDE.md)** : pas à pas pour débutant (comptes, ton propre dépôt, installation du kit par Claude, premier message). Ce dossier ne sert qu'une fois copié à la racine de ton dépôt : ses règles, ses agents et ses outils ne marchent pas depuis l'intérieur du dépôt d'origine.
2. **[dossier/POINT-DE-DEPART.md](dossier/POINT-DE-DEPART.md)** : ce que ta famille sait déjà. C'est la première chose à remplir, avec Claude.
3. **[METHODE.md](METHODE.md)** : comment on cherche, comment on vérifie, et les erreurs qui coûtent cher.
4. **[SOURCES-ET-API.md](SOURCES-ET-API.md)** : où chercher (France, Irlande, Royaume-Uni, bibliothèques numériques), ce qui marche depuis le cloud et ce qui est bloqué.

## Ce qu'il y a dedans

| Dossier / fichier | À quoi ça sert |
|---|---|
| `CLAUDE.md` | Les règles que Claude lit à chaque session (statuts, vérification, journal, vie privée) |
| `famille.conf` | Le nom de la famille et les réglages des PDF |
| `dossier/` | La recherche elle-même : point de départ, histoire sourcée, sources de la famille |
| `journal/` | Le journal daté : chaque découverte, correction ou piste, en page web et en PDF |
| `notes/` | Les rapports à la famille (Markdown → PDF) et les brouillons de demandes |
| `prompts/` | Des demandes types à copier-coller à Claude |
| `.claude/agents/` | Quatre agents spécialisés que Claude lance en parallèle |
| `modeles/` | Modèles de rapport et de demande de copie aux archives |
| `outils/` | `archive.py` (chercher dans archive.org et Open Library), `pdf.sh`, `journal.sh` |

## Les quatre statuts

Chaque affirmation du dossier porte un statut. C'est la règle qui compte le plus.

- **[FAIT]** vu dans la source, avec le lien et la citation exacte.
- **[À VÉRIFIER]** plausible, pas encore confirmé.
- **[HYPOTHÈSE]** déduction sans source.
- **[FAIT NÉGATIF]** cherché, et absent : on note où et avec quels mots.

## Outils (Mac ou session cloud)

```bash
python3 outils/archive.py aide                     # chercher dans archive.org / Open Library
outils/pdf.sh notes/2027-01-10-rapport-1.md "Rapport n° 1" "Les registres paroissiaux" notes/Rapport-1.pdf
outils/journal.sh                                   # journal → journal/journal.html + journal.pdf
```

Il faut Python 3, Google Chrome (ou Chromium), Node.js (pour `npx marked`, la conversion Markdown → HTML de `pdf.sh`) et, pour assembler la couverture et le texte, `pdfunite` (paquet poppler : `brew install poppler` sur Mac), `qpdf` ou le module Python `pypdf`. Les sessions cloud de Claude Code ont déjà tout, sauf parfois les certificats de Chromium (voir CLAUDE.md).
