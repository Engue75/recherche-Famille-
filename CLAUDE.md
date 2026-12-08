# CLAUDE.md — grove-tullaghanbrogue

Dossier de recherche historique et généalogique sur **Grove / Tullaghanbrogue (Co. Kilkenny, Irlande)** : le manoir anglo-normand des St Leger (v. 1202-1653), leur dépossession (1653-1691) et les monuments protégés alentour.
Point de départ : 52.600940, -7.328378 = site à douves SMR KK023-031004 (townland de Grove, paroisse de Tullaghanbrogue, baronnie de Shillelogher), envoyé par le père d'Engue.

Projet autonome depuis le 2026-09-29. Né le 2026-09-28 dans `Engue75/treasure-detector-meylargues` (branche `claude/texture-research-new-location-7y49il`, historique repris ici). Sans lien avec l'app de détection (Armous, Meylargues) : ne rien y mélanger, ni dépôt ni projet Railway.

## Règles qui priment

- **Statuts** sur chaque affirmation : [FAIT] vu dans la source (URL + citation) · [À VÉRIFIER] plausible, non confirmé · [HYPOTHÈSE] déduction sans source. Ne jamais faire passer une hypothèse pour un fait. Jamais « fait / en ligne » sans preuve produite dans le même tour.
- **Loi irlandaise** ([CADRE_LEGAL.md](CADRE_LEGAL.md)) : chercher des objets archéologiques au détecteur est interdit sans consentement ministériel, et avoir un détecteur sur un monument inscrit est un délit. **Aucune cible, aucun scoring, aucun conseil de prospection**, ni dans le dépôt ni sur la carte. Travail historique et généalogique uniquement.
- **Famille** : la famille d'Engue (de Saint Leger) descend des St Leger de Tullaghanbrogue **selon sa tradition et ses papiers** (livre des oncles : branche de John, fils Antoine et Mathieu en France vers 1695). Le présenter ainsi, attribué à la famille. Aucune archive publique consultée ne le prouve encore (piste : SHD Vincennes) : ne pas l'écrire comme [FAIT].
- **Toute recherche passe par l'agent `fouilleur`** (`.claude/agents/fouilleur.md`, décision d'Engue du 2026-12-07) : balayage de toutes les API et de tous les textes intégraux, lecture autour des mentions, réseau, notes à remonter ; carnet dans `fouille/`.
- Droit cité mot pour mot (irishstatutebook.ie). Sources en URL cliquables.
- **Journal** : toute découverte, correction, nouveau document ou changement de la carte → une entrée datée en bas de `Journal Chronologique St Leger/journal.md` (gabarit en tête du fichier, cadre `> [!NOTE]` = remarque), puis `./journal.sh` (Mac seulement : Chrome, sips ; en session cloud, écrire l'entrée, la mise en page se refait au retour sur le Mac), dans le même commit. Le hook `.githooks/pre-commit` bloque sinon (`git config core.hooksPath .githooks` sur une nouvelle machine ; `SANS_JOURNAL=1 git commit` pour un commit sans contenu de recherche).

## Fichiers

| Fichier | Rôle |
|---|---|
| `README.md` | Index du dossier, ce qu'il y a au point exact |
| `SYNTHESE.md` + PDF | Version à partager. Après toute modification de `SYNTHESE.md` ou de `plan-grove.svg` : `./pdf.sh` (Markdown → HTML → Chrome), puis vérifier le nombre de pages et le rendu |
| `HISTOIRE.md` | Chronologie sourcée ; §4.6 = les deux châteaux St Leger et la dépossession 1607-1691 |
| `SOURCES.md` | Sources : URL, accès testé, licence. `[MACHINE LOCALE]` = bloqué depuis une session cloud |
| `TOPONYMIE.md` + `data/toponymes.geojson` | Noms de lieux (logainm.ie), 50 lieux |
| `SITES.md` + `data/monuments.geojson` | 134 monuments SMR à 5 km, NIAH, folklore |
| `data/domaine-1607.geojson` + `sources/bornage-1607-traduction.md` | Domaine St Leger de 1607 reconstitué sur les townlands actuels (HYPOTHÈSE, HISTOIRE.md §4.7). Copié en dur dans `carte.html` (`const DOMAINE`) |
| `domaine-1607/` | Document « carte et méthode » du domaine (`DOMAINE-1607.md` → `pdf.sh` → PDF copié sur le Bureau, `Cartes/`, n° 6). Figure : `python3 domaine-1607/figure.py` (relancer si la couche change) |
| `CADRE_LEGAL.md` | Droit irlandais appliqué au site |
| `EXIL.md` | Après 1691 : la branche passée en France (mission « Sellinger » de 1713, Laurent, Antoine et Mathieu, pedigree de Carrigan p. 203), archives de la famille, pistes |
| `mission-sellinger/` | Page HTML illustrée de la mission de 1713 (`index.html` + `img/`), copie de l'artifact claude.ai `LU1gnDg8MtCvECm5n5q6h1`. Modifier la page puis republier l'artifact au même lien |
| `arbre/` | Arbre de la famille en **gravure** (choix d'Engue, 2026-12-08) : `python3 arbre/gravure.py --pdf` → `arbre.html` + PDF A1 d'une page (Bureau, `Arbre de la famille/`, n° 17). Données : `PLANCHES` de `construire.py` (personnes, liens), positions de l'arbre dans `LA` de `gravure.py`. Copie de l'artifact claude.ai `TUXh8k6YPvz7NZu2vEbifE` : republier au même lien après modification. Anglais : `LANGUE=en python3 arbre/gravure.py --pdf` → `en/arbre-en.html` + PDF (textes des données dans `textes-en.json`, textes de l'affiche dans `X` de `gravure.py`), artifact `5Lp8NJRMshNiVVmnt7ooQx`. Détail en trois planches avec les notes : `python3 arbre/construire.py --pdf` → `planches.html` (anglais `en/planches-en.html`). Une personne ajoutée aux `PLANCHES` doit aussi l'être dans `LA` (assert) |
| `carte.html` | Carte Leaflet autonome. **Données copiées en dur** (`const DATA`, ligne ~107) : modifier les geojson ne met pas la carte à jour |
| `hors-ligne/` | Carte sans internet (`carte-hors-ligne.html`, un seul fichier). Après toute modif de `carte.html` : `python3 hors-ligne/construire.py`, puis recopier dans `~/Desktop/RECHERCHE ST LEGER /Recherches St leger/Cartes/` (espace final après LEGER). Fond OSM vectoriel `data/osm-fond.json` (`hors-ligne/osm-fond.py`) ; pas de satellite (CGU Esri) |
| `en/` | **Version anglaise** (demandée le 2026-10-06) : `*.en.md` (rapport 1597-1746, dont l'original français est `notes/2026-09-30-rapport-1.md` depuis le 2026-12-04 ; synthèse, domaine 1607), `journal.en.md`, carte (`carte-ui-en.json` = paires exactes FR→EN de l'interface, `carte-data-en.json` = textes des données). Toute modif d'un document, du journal ou de la carte FR se reporte en anglais. Fabriquer : `en/pdf-en.sh` (PDF + journal), `python3 en/carte-en.py` (s'arrête si un texte FR de l'interface a changé), `LANGUE=en python3 hors-ligne/construire.py`. Bureau : `Recherches St leger/English version/`. En ligne : `/en/` |
| `deploy.sh` | Mise en ligne de la carte |
| `blason.jpg` / `blason.svg` | Armes de la famille d'Engue (gravure rehaussée), couverture du PDF et en-tête du README. Lien avec Tullaghanbrogue = tradition familiale, voir « Famille » |
| `pdf.sh` | Régénère le PDF de la synthèse (gabarit CSS inclus dans le script) |
| `kit-recherche-familiale/` | Kit de méthode pour d'autres familles (2026-11-18) : guide, règles, méthode, sources et API testées, 4 agents, 10 demandes types, modèles, outils, sans aucun résultat St Leger. Ne sert qu'une fois copié à la racine d'un autre dépôt (GUIDE.md §4) : ses `CLAUDE.md`, `.claude/` et `.githooks/` ne s'appliquent pas ici. Un progrès de méthode fait ici (source testée, piège, outil) s'y reporte |
| `notes/` + `notes/pdf.sh` | Rapports au père (`AAAA-MM-JJ-sujet.md`, images dans `notes/img/`) et demandes de copies. PDF : `notes/pdf.sh <md> "Titre" "Sous-titre" <pdf> ["n - Nom sur le Bureau.pdf"]` (couverture au blason à part, assemblée par pdfunite, qpdf ou pypdf). Rangement sur le Bureau : `Rapports au père/`, ou `Synthèses/` si le nom contient « Synthèse » ou « Sommaire » ; numéro suivant = le plus grand de ces dossiers + 1. Word : `notes/docx.sh`, copié sous le même nom dans `Versions Word/`. Marche aussi en session cloud ; la copie sur le Bureau se fait sur le Mac |
| `Journal Chronologique St Leger/` + `journal.sh` | Journal daté de la recherche : `journal.md` (source) → page web + PDF dans le dossier, copiés dans `~/Desktop/RECHERCHE ST LEGER /Recherches St leger/Journal Chronologique St Leger/` |
| Bureau : `Recherches St leger/Pièces jointes/` | Pièces des mails avec le père (`Mails avec Papa/`, un sous-dossier par mail), `Documents de la famille/` et `Sources consultées pour la recherche/` : chaque extrait, scan, photo ou livre qui sert à un résultat y est copié le jour même (`cp -c`, disque plein), nommé en clair (source, page, objet), avec la page complète. Pas les fichiers de travail ni les captures d'écran. Pas dans le dépôt |

## Carte en ligne

<https://carte-grove-production.up.railway.app> : projet Railway `grove-tullaghanbrogue`, service `carte-grove` (compte engue75).
Publier : commiter, puis `./deploy.sh` (envoie `carte.html` et `en/carte-en.html` du dernier commit, rien d'autre). Preuve ensuite : `railway deployment list` → `SUCCESS` et page chargée sans erreur console.

## Git

- Remote `Engue75/recherche-Famille-` (renommé par Engue le 2026-12-04 ; l'ancienne adresse `Engue75/grove-tullaghanbrogue` redirige, mais sur le Mac : `git remote set-url origin https://github.com/Engue75/recherche-Famille-`) : **public** depuis le 2026-12-04, par décision d'Engue, pour qu'un ami s'en serve pour sa propre famille. Le nom du père d'Engue, le résumé de ses mails et les papiers de famille cités y sont donc lisibles par tous, en connaissance de cause. N'y ajouter ni adresse mail, ni téléphone, ni adresse postale d'une personne vivante. Commits en français, une intention par commit, auto-push sur `main`.
- Sous-agents : aucune commande git dans leurs prompts ; `model` toujours explicite (`sonnet` recherche, `haiku` lookup).

## Gotchas réseau

- Mac : `curl -4` (l'IPv6 échoue) et User-Agent de navigateur, sinon 403 sur certains sites.
- Plusieurs sources sont des applis JavaScript : chercher les appels de données dans le code des pages.
- Ne jamais contourner un CAPTCHA : le noter et passer par le navigateur avec Engue.
- Recensement 1901/1911 : le site de la NAI appelle une API JSON publique (`api-census.nationalarchives.ie/census/query`, `facets`, `query_c19`), plus fiable que le HTML.
- Tithe Applotment Books : la paroisse est indexée « Grove ». Site NAI hors ligne ; les copies de la Wayback Machine se lisent une requête à la fois, lentement. Au premier HTTP 429, arrêt : archive.org a bloqué cette machine le 2026-09-29. Irish Roots : pages isolées seulement (conditions d'usage).
- Carte OS de 1839 : tuiles NLS utilisables techniquement, mais la NLS exige un accord écrit avant tout usage public (SOURCES.md §2.3). Ne pas les activer sur la carte en ligne sans cet accord.
- NLI : la base « Sources » (`sources.nli.ie`) a des pages de résultats publiques, où se lit le texte des notices ; ses pages `Record/…`, son API et tout `catalogue.nli.ie` sont derrière un défi Cloudflare depuis une session cloud. Même blocage pour Gallica, HathiTrust, irishancestors.ie (403) ; logainm.ie a un CAPTCHA Altcha. Ne pas contourner (règle ci-dessus).
- Chromium des sessions cloud (`/opt/pw-browsers`) : erreur -202 tant que son magasin NSS ne contient pas l'autorité du proxy. L'y ajouter : `certutil -A -d sql:$HOME/.pki/nssdb -t "C,,"` avec chaque certificat « O = Anthropic » de `/root/.ccr/ca-bundle.crt` (paquet `libnss3-tools`). Sinon, charger les polices par curl en local (`notes/pdf.sh`). Jamais désactiver TLS.
- Down Survey : `downsurvey.tcd.ie` est mort (TLS). Passer par l'API `https://www.downsurvey.ie/wp-json/petty/v1/` et les images BSD ; ne pas appeler `townland-ids-for-tile` (plus de 60 s). Le champ « 1670 » de la base est faux pour Grove : toujours ouvrir l'image BSD (HISTOIRE.md §5.1). Liens directs : `/down-survey-maps/?c=Kilkenny&bm=Sheelogher` (ajouter `&p=<paroisse>` pour une carte de paroisse et son terrier). Images : `maps/03-Parish/…` et `maps/04-Terrier/{comté}/{baronnie}/{nom} t/` (SOURCES.md §2.1) ; aucun terrier pour Shillelogher (British Library, Add MS 72872).
