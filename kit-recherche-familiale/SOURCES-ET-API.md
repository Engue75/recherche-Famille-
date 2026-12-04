# Sources et API

Où chercher, comment interroger chaque source, et ce qui marche depuis une session cloud de Claude Code. **Ce sont les sources de la méthode, pas celles de ta famille** : celles-ci vont dans `dossier/SOURCES.md`.

Les accès ont été testés depuis une session cloud entre octobre et novembre 2026 ; la date est indiquée quand elle compte. Les sites changent : un accès « OK » peut être bloqué demain, et l'inverse. En cas de doute, retester et corriger ce fichier.

**Légende de la colonne Cloud** :
- **OK** : Claude lit la source directement.
- **Navigateur** : bloquée pour les serveurs (403, défi anti-robot, connexion). La personne l'ouvre dans son navigateur et envoie des captures.
- **Non testé** : à essayer.

## 1. Bibliothèques numériques et catalogues (tous pays)

| Source | Ce qu'on y trouve | Comment l'interroger | Cloud |
|---|---|---|---|
| **Internet Archive** (archive.org) | Des centaines de milliers de livres anciens libres : histoires locales, nobiliaires, calendriers d'archives, revues savantes, répertoires d'archives | `outils/archive.py` (voir §5) : recherche `advancedsearch.php`, notice `/metadata/ID`, texte OCR `_djvu.txt`, recherche dans le livre `fulltext/inside.php`, image de page `/download/ID/page/nN.jpg` | OK (2026-11-18). Les livres « en prêt seulement » refusent texte et recherche (401/403). Certains n'ont pas d'index plein texte (« No hOCR ») : télécharger l'OCR ou lire les pages. Au premier 429, arrêter : archive.org a déjà bloqué une machine pour une journée |
| **Open Library**, « search inside » | Recherche d'un mot dans le texte de tous les livres numérisés d'archive.org | `https://openlibrary.org/search/inside.json?q=TERME` ou `python3 outils/archive.py partout "TERME"` | OK (2026-11-18). Le meilleur premier coup de filet pour un nom rare |
| **Google Books** | Énormément de livres anciens en texte intégral, recherche dans le livre | Métadonnées : ancien flux `https://www.google.com/books/feeds/volumes?q=TERME` (Atom, OK). Recherche dans un livre : `https://books.google.com/books?id=ID&q=TERME` | Navigateur pour la recherche dans un livre (CAPTCHA). L'API `googleapis.com/books/v1` répond 429 (quota). Un identifiant qui finit par `ACAAJ` = notice sans scan |
| **HathiTrust** | Livres numérisés des bibliothèques américaines | Catalogue : `https://catalog.hathitrust.org/api/volumes/brief/oclc/NUMERO.json` (OK) | Navigateur pour la recherche plein texte (défi anti-robot) |
| **Gallica** (BnF) | Livres, presse, manuscrits, cartes français | API SRU `https://gallica.bnf.fr/SRU?operation=searchRetrieve&version=1.2&query=…` | Navigateur (403 depuis le cloud, 2026-11-18) ; l'API SRU est peut-être joignable depuis un Mac [À VÉRIFIER] |
| **Catalogue général de la BnF** | Notices de tous les livres publiés en France | `https://catalogue.bnf.fr/rechercher.do?motRecherche=TERMES` | OK (2026-11-18) |
| **SUDOC** | Catalogue des bibliothèques universitaires françaises : qui a le livre | `https://www.sudoc.abes.fr` | Navigateur (connexion coupée depuis le cloud) |
| **WorldCat** | Bibliothèques du monde entier : qui a le livre | `https://search.worldcat.org/search?q=…` | Non testé |
| **Persée** | Revues savantes françaises en texte intégral (sociétés historiques régionales, Annales du Midi…) | `https://www.persee.fr/search?q=TERME` | OK (2026-11-18) |
| **JSTOR** | Revues savantes anglophones | — | Navigateur (défi anti-robot) |
| **Wikimedia Commons** | Portraits, gravures, cartes, blasons libres de droits | API `https://commons.wikimedia.org/w/api.php?action=query&list=search&srsearch=…&format=json`. Vignette directe : `upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[0:2]}/{nom}/500px-{nom}`, h = MD5 du nom de fichier (espaces → `_`) | OK, parfois 429 : ralentir |
| **Wayback Machine** | Anciennes versions de sites fermés (bases d'archives disparues) | `https://web.archive.org/web/2014*/ADRESSE*` ; API CDX `https://web.archive.org/cdx/search/cdx?url=…&output=json` | Lent, une requête à la fois. Au premier 429, arrêter. CDX ne répondait pas le 2026-11-18 |

## 2. France

| Source | Ce qu'on y trouve | Comment l'interroger | Cloud |
|---|---|---|---|
| **Archives départementales** (une par département) | État civil et registres paroissiaux numérisés (en général XVIe-début XXe s.), tables décennales, notaires, cadastre napoléonien, recensements, registres matricules militaires (1867-1921) | Le site de chaque département (« archives » + nom du département). Visionneuses différentes d'un site à l'autre, souvent en JavaScript | Variable : le site répond souvent, mais les visionneuses d'images se lisent mieux dans un navigateur. Les registres manuscrits sont à faire lire par Claude à partir de captures |
| **FranceArchives** | Portail national : inventaires de presque toutes les archives françaises, avec cotes | `https://francearchives.gouv.fr/fr/search?q=TERME` | Navigateur (JavaScript et cookies exigés, 2026-11-18) |
| **Archives nationales, salle des inventaires virtuelle (SIV)** | Inventaires des Archives nationales : Minutier central des notaires de Paris, séries anciennes, Maison du roi, titres de noblesse | `https://www.siv.archives-nationales.culture.gouv.fr/siv/` ; export XML (EAD) d'un inventaire : `…/siv/rechercheconsultation/consultation/ir/exportXML.action?irId=FRAN_IR_…` ; demande de reproduction depuis la notice | OK avec un User-Agent de navigateur |
| **Léonore** | Dossiers de la Légion d'honneur (1802-1977), numérisés | `https://www.leonore.archives-nationales.culture.gouv.fr/ui/` | La page répond ; c'est une application JavaScript dont l'API n'a pas été testée |
| **Service historique de la Défense (SHD), Vincennes** | Armée d'Ancien Régime (contrôles de troupes, brevets, sous-série Yb), dossiers d'officiers | `https://www.servicehistorique.sga.defense.gouv.fr` ; certains répertoires sont sur archive.org (ex. répertoire de GR Yb) | OK pour le site ; pièces non numérisées : demande de copie |
| **Mémoire des hommes** | Morts pour la France, registres militaires numérisés | `https://www.memoiredeshommes.sga.defense.gouv.fr` | Navigateur (erreur de certificat depuis le cloud, 2026-11-18) |
| **Geneanet** | Arbres de particuliers, relevés d'associations, scans | — | Navigateur (403). Compte gratuit utile. Les arbres sont des pistes [À VÉRIFIER] |
| **FamilySearch** | Registres numérisés du monde entier, index | — | Navigateur, compte gratuit obligatoire (l'API répond 401) |
| **RetroNews** | Presse ancienne (BnF), en partie payante | `https://www.retronews.fr` | Accueil OK, recherche non testée |
| **Sociétés savantes et cercles généalogiques** | Bulletins, relevés d'actes, entraide | Sites des sociétés du département | Variable |

## 3. Irlande

Testées sur une recherche dans le comté de Kilkenny (XIIIe-XVIIIe s.). La plupart des archives publiques irlandaises ont brûlé en 1922 : ce qui reste est surtout dans des calendriers imprimés au XIXe s. et dans le Virtual Record Treasury.

| Source | Ce qu'on y trouve | Comment l'interroger | Cloud |
|---|---|---|---|
| **Virtual Record Treasury of Ireland** | Reconstitution des archives détruites en 1922 : notices, transcriptions, images | API : `POST https://by2022-prod.adaptcentre.ie/IR_REST_V2/webapi/doc_search`, corps JSON `{"indexDBName":"beyond_2022","totalElementsInt":50,"kwOperList":["ALL"],"kwList":["TERME"],"kwSearchFieldList":["all"],"resultSorting":"relevance","pageNumberInt":0}`. Images : IIIF `…/iiif/v1/<n°>/manifest` | OK (2026-11-18) |
| **Registry of Deeds Index Project** | Index des actes enregistrés depuis 1708 (ventes, baux, mariages) | `POST https://irishdeedsindex.net/search/index.php` (champs `my_family`, `my_forename`, `my_st_yr`, `my_end_yr`, `my_action=search`, `my_date=20070331`) ; détail d'un mémoire : `POST …/mem.php` avec `memorial=N` | OK (2026-11-18) |
| **Recensements 1901 et 1911** | Recensements nominatifs | API JSON publique : `https://api-census.nationalarchives.ie/census/query?surname=…&county=…&year=1911` | OK (2026-11-18) |
| **Tithe Applotment Books** (1823-1837) | Exploitants par paroisse | Site des National Archives hors service ; anciennes pages par la Wayback Machine | Lent ; au premier 429, arrêter |
| **Griffith's Valuation** (1847-1864) | Occupants et propriétaires | askaboutireland.ie (navigateur, Cloudflare) ; index par nom sur failteromhat.com | Navigateur / OK |
| **NLI, base « Sources »** | Notices de manuscrits et d'articles sur l'Irlande | `https://sources.nli.ie/Search/Results?lookfor=TERME` : le texte des notices se lit dans la liste de résultats | Résultats OK ; pages `Record/…` derrière Cloudflare |
| **NLI, catalogue** | Manuscrits, actes, cartes de la Bibliothèque nationale d'Irlande | `catalogue.nli.ie` | Navigateur (Cloudflare) |
| **irishgenealogy.ie** | Registres paroissiaux et état civil irlandais numérisés | — | Navigateur (403) |
| **Down Survey** (1655-1658) | Propriétaires de 1641 et bénéficiaires des confiscations, cartes de paroisse | API `https://www.downsurvey.ie/wp-json/petty/v1/` ; lien direct `https://www.downsurvey.ie/down-survey-maps/?c=COMTÉ&bm=BARONNIE&p=PAROISSE`. Toujours vérifier sur l'image de la carte : la base contient des erreurs | OK |
| **logainm.ie** | Noms de lieux irlandais, formes anciennes | — | Navigateur (CAPTCHA Altcha) |
| **dúchas.ie** | Folklore collecté dans les écoles (1937-1939) | `https://www.duchas.ie/en` | OK |
| **Revues des sociétés savantes locales** | Articles d'histoire locale, souvent en PDF gratuits (ex. *Old Kilkenny Review* : une page par année, `kilkennyarchaeologicalsociety.ie/old-kilkenny-review-AAAA/`) | Sites des sociétés | OK, parfois en panne quelques heures |

## 4. Royaume-Uni

| Source | Ce qu'on y trouve | Comment l'interroger | Cloud |
|---|---|---|---|
| **The National Archives (Kew), Discovery** | Catalogue des archives anglaises (State Papers, armée, chancellerie), y compris l'Irlande avant 1922 | API `https://discovery.nationalarchives.gov.uk/API/search/records?sps.searchQuery=TERME` | OK. Le filtre de dates de l'API ne marchait pas : filtrer soi-même |
| **British History Online** | Calendriers imprimés en texte libre (Treasury Books, State Papers, histoires de comtés) | `https://www.british-history.ac.uk/search?query=TERME` | OK |
| **Calendriers d'archives imprimés** (State Papers Domestic et Ireland, Treasury Papers, rapports de la Historical Manuscripts Commission, Patent Rolls…) | Résumés de millions de documents, avec index des noms | archive.org (rechercher par titre, puis `dedans` dans chaque volume) | OK |
| **British Library, manuscrits** | Notices des manuscrits (ex. Petty Papers) | `https://searcharchives.bl.uk` | Notices OK ; rien de numérisé pour la plupart |

## 5. Techniques

### archive.org, pas à pas

```bash
python3 outils/archive.py cherche 'title:(histoire de la gascogne)'   # trouver les livres et leurs identifiants
python3 outils/archive.py infos IDENTIFIANT                            # accès libre ou prêt, fichiers
python3 outils/archive.py dedans IDENTIFIANT "Martin"                  # chaque passage + lien vers la page
python3 outils/archive.py page IDENTIFIANT 28                          # image de la vue 28, pour relire
python3 outils/archive.py texte IDENTIFIANT                            # tout le texte OCR, pour grep
python3 outils/archive.py partout "Martin de Montesquiou"              # dans tous les livres (Open Library)
```

- `cherche` accepte la syntaxe de l'archive : `title:(…)`, `creator:(…)`, `date:[1800 TO 1900]`, `language:(fre)`.
- `dedans` donne la vue (`nN`) de chaque passage : c'est l'image à relire avant de citer.
- Pour un nom à plusieurs formes, lancer `dedans` pour chaque forme.

### Trouver l'API d'un site en JavaScript

Beaucoup de sites d'archives récents chargent leurs résultats par une API JSON. Dans le navigateur : outils de développement → onglet Réseau → faire une recherche → repérer la requête qui renvoie du JSON. Claude peut aussi lire le code JavaScript de la page pour trouver l'adresse. Une API publique sans connexion se consulte comme une page ; une API qui exige une connexion ou un jeton ne se force pas.

### Faire lire par la personne

Quand un site bloque, Claude prépare des liens prêts à ouvrir, un par recherche, et demande des captures. Exemples :
- Google Books, recherche d'un mot dans un livre : `https://books.google.com/books?id=ID&q=TERME`
- Gallica : `https://gallica.bnf.fr/services/engine/search/sru?operation=searchRetrieve&query=(gallica all "TERME")`
- Geneanet : recherche par nom et lieu sur le site, captures de la liste puis de chaque fiche utile.

### Quand rien n'est en ligne

1. Trouver la cote dans un inventaire (FranceArchives, SIV, Discovery, NLI…).
2. Vérifier si un microfilm ou une copie existe ailleurs (FamilySearch, autre dépôt).
3. Rédiger la demande de reproduction (`modeles/demande-de-copie.md`) ; la personne l'envoie.
4. Noter la demande dans le journal (type Piste), et la réponse quand elle arrive.
