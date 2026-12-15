# Sources de données — Grove / Tullaghanbrogue (Co. Kilkenny, Irlande)

Inventaire opérationnel des sources exploitables pour l'étude patrimoniale du site.

**Ce dossier ne contient aucune recommandation de prospection.** Utiliser un détecteur de métaux pour rechercher des objets archéologiques sans consentement ministériel est une infraction pénale en Irlande (National Monuments (Amendment) Act 1987, s.2), et ce lieu est un complexe de monuments enregistrés.
Cadre légal détaillé → `CADRE_LEGAL.md` (écrit par un autre agent, non repris ici).

**Date d'inventaire** : 2026-09-28
**Zone** : townland de **Grove** (« An Garrán »), paroisse civile de **Tullaghanbrogue**, barony de **Shillelogher**, comté de **Kilkenny**.
**Coordonnées** : 52.600940°N / -7.328378°W (ITM 645497 E / 650176 N).
**Monument de référence** : SMR **KK023-031004-** (« Moated site »), Municipal District Callan–Thomastown.

**Clé de lecture** :
- **[FAIT]** = sourcé et testé cette session, utilisable tel quel.
- **[À VÉRIFIER]** = plausible, non confirmé cette session.
- **[HYPOTHÈSE]** = déduction sans source, à ne pas traiter comme un fait.

**Méthode** : chaque source a été testée par requête réelle depuis ce conteneur (code HTTP `curl`), sauf mention contraire explicite. La mention « code HTTP non revérifié cette session » signale un fait ou une URL identifiés par recherche documentaire, non repassés au test direct. Aucune URL n'est inventée.

---

## Tableau récapitulatif

| Source | Contenu utile | Format/Protocole | Statut | Accessibilité (test conteneur, 2026-09-28) | Licence/Attribution |
|---|---|---|---|---|---|
| **Archéologie** |
| SMR Open Data (National Monuments Service) | Fiche complète KK023-031004- et 133 autres sites ≤ 5 km | ArcGIS FeatureServer, REST/JSON | [FAIT] | `services-eu1.arcgis.com` → HTTP 200, requête réelle `where=SMRS='KK023-031004-'` testée | CC BY 4.0 / National Monuments Service, Government of Ireland |
| SMR Zones (zones de notification) | Polygones R139005 (~4,6 ha), R139014 (~1,4 ha), etc. | ArcGIS FeatureServer `SMRZoneOpenData` | [FAIT] | HTTP 200 | CC BY 4.0 / NMS |
| Historic Environment Viewer | Visualisation web SMR + RMP + zones | Webapp ArcGIS Online | [FAIT] | `maps.archaeology.ie` → 301 → `heritagedata.maps.arcgis.com` HTTP 200 | NMS |
| RMP_extents | Repérage feuille RMP papier + lien image | ArcGIS FeatureServer | [FAIT] | HTTP 200 ; la requête **spatiale** au point renvoie la planche `023-` (champ `county` = « Co. Kilkenny », pas « KILKENNY ») avec le lien vers la carte scannée, page 24 | NMS |
| **RMP de Kilkenny (1996) — manuel + cartes scannés** | **Liste légale** des monuments protégés (s.12 loi 1994) : Grove = KK023-030, KK023-031, KK023-032 (page « 023- 3 » du manuel) | PDF (manuel OCRisé 169 p. ; cartes 48 p.) | [FAIT] | Manuel <https://www.archaeology.ie/app/uploads/2025/03/Archaeology-RMP-Kilkenny-Manual-1996-0022.pdf> et carte <https://www.archaeology.ie/app/uploads/2025/03/Archaeology-RMP-Kilkenny-Map-1996-0023.pdf> : HTTP 200, téléchargés et lus par l'orchestrateur le 2026-09-28 ; exemplaires papier aussi au Planning Department du comté (CDP) | NMS / Government of Ireland |
| NIAH — buildingsofireland.ie + service | Bâti protégé post-1700 à proximité | Site + ArcGIS FeatureServer `NIAHBuildingsOpenData` | [FAIT] | `buildingsofireland.ie` HTTP 200 ; service HTTP 200, requête fenêtre ~7×6 km → 12 entités | NIAH / Dept. Housing, LG & Heritage |
| excavations.ie | Base de rapports de fouilles (1970-présent) | Site web, recherche mot-clé | [FAIT] | HTTP 200 ; recherche « Tullaghanbrogue » → 0 résultat (testé) | Wordwell Ltd. |
| National Museum of Ireland — fichiers topographiques | Objets/trouvailles enregistrés par townland | Consultation sur demande (Irish Antiquities Division) | [À VÉRIFIER procédure] | `museum.ie` HTTP 302→200 | Public |
| heritagemaps.ie | Portail cartographique Heritage Council (projets par comté) | Webapp | [FAIT] | HTTP 200 | Heritage Council |
| Kilkenny County Development Plan (volet archéologie) | Politique RMP, renvoi à archaeology.ie | HTML/PDF | [FAIT ancienne version / À VÉRIFIER version en vigueur] | `kilkennycoco.ie/cdp/.../vol1sec9.htm` HTTP 200 ; plan 2021-2027 sur `consult.kilkenny.ie` → connexion refusée [MACHINE LOCALE] | Kilkenny County Council |
| **Cartes anciennes** |
| Down Survey (carte 1657) + Books of Survey and Distribution | Carte de baronnie de Shillelogher (« Tullohane »), propriétaires 1641 et bénéficiaires du règlement | Site interactif + API JSON + images | [FAIT] (lu le 2026-09-29, §2.1) | `www.downsurvey.ie` HTTP 200 depuis un Mac ; `downsurvey.tcd.ie` toujours en erreur TLS | Carte : BnF ; BSD : National Archives of Ireland ; site : TCD |
| OS 6-inch (1839) / 25-inch (~1900) — GeoHive/Tailte (MapGenie) | Cadastre + bâti pré-remembrement | Services ArcGIS en ITM (EPSG:2157) | [FAIT] inutilisable hors des visionneuses officielles (§2.2) | `webapps.geohive.ie` n'existe plus (NXDOMAIN) ; services MapGenie : 403 / 499 « Token Required » | Tailte Éireann : réservé à ses applications ; reproduction = permis payant |
| National Library of Scotland — tuiles OS 6-inch, Kilkenny | OS 6-inch 1re éd. géoréférencée (levé 1839), superposable | XYZ Web Mercator, z1-17, sans clé, CORS ouvert | [FAIT] technique et calage (§2.3) · [À VÉRIFIER] autorisation d'usage public | `mapseries-tilesets.s3.amazonaws.com/os/kilkenny/{z}/{x}/{y}.png` HTTP 200 ; `maps.nls.uk` derrière un CAPTCHA | NLS : autorisation écrite demandée avant tout usage sur un site public |
| Grand Jury maps du comté de Kilkenny | Cartographie de comté XVIIIe s. | Archives papier | [HYPOTHÈSE] | Non localisé en ligne cette session | — |
| Taylor & Skinner, *Maps of the Roads of Ireland* (1778) | Routes et gentry seats en 1777-78 | Atlas numérisé | [FAIT existence] | `archive.org/details/TaylorSkinnerMapsOfTheRoadsOfIrelandSurveyed1777` | Domaine public |
| **Imagerie** |
| Orthophotos Tailte Éireann | Ortho couleur courante | WMS/WMTS (à confirmer) | [À VÉRIFIER] | Portail `tailte.ie/services/geohive/` HTTP 200 ; endpoint tuile non testé directement | Tailte Éireann |
| Esri World Imagery / Bing / Google | Fond satellite générique | Tuiles commerciales | [HYPOTHÈSE licence] | Usage courant ; conditions par fournisseur non relues cette session | Propriétaire — pas de réutilisation libre |
| Photos aériennes historiques OSi (1995/2000/2005) | Cliché avant infrastructures récentes | Archives OSi/Tailte | [HYPOTHÈSE] | Aucun service en ligne localisé cette session | Tailte Éireann |
| CUCAP (Cambridge University Collection of Aerial Photography) | Obliques, survols Irlande 1951-1973 | Catalogue en ligne | [FAIT existence / À VÉRIFIER couverture Grove] | `cambridgeairphotos.com` HTTP 200 (catalogue non interrogé pour Grove précisément) | Cambridge University, droits d'usage à vérifier par cliché |
| **Relief et LiDAR** |
| Index de couverture LiDAR GSI/OPW/TII | Qui a volé quoi, où, quand, sous quelle licence | ArcGIS MapServer REST (5 couches testées) | [FAIT — 0 couverture au point exact] | `gsi.geodata.gov.ie/server/rest/services/Lidar/...` HTTP 200 (le endpoint REST répond alors que le portail racine renvoie 403) | CC BY 4.0 / GSI & OPW |
| data.gov.ie — Open Topographic Lidar Data | Fiche nationale, organismes contributeurs, 2015-2021 | CKAN API JSON | [FAIT] | `data.gov.ie/api/3/action/package_show` HTTP 200 | CC BY 4.0 |
| Copernicus GLO-30 / EU-DEM | MNT de repli si LiDAR absent | GeoTIFF téléchargeable | [HYPOTHÈSE] | Non testé cette session | Copernicus / EEA, libre |
| **Toponymie** |
| logainm.ie | Formes gaéliques (« An Garrán » = Grove), dossiers archivistiques | Site + recherche protégée (ALTCHA) | [FAIT] fiches (26411 = Grove relue) / [À VÉRIFIER] recherche automatisée | Accueil HTTP 200 ; avec `curl`, recherche et fiches → défi anti-bot ALTCHA ; avec WebFetch ou un navigateur, les fiches se lisent (voir §5.1) | Placenames Branch (DCHG) / Fiontar, DCU |
| townlands.ie | Limites de townland (OSM), « Grove » = 328 ac. 2 roods 26 perches | Site + données OSM | [FAIT] | Accueil + page licence HTTP 200 ; pages de townland individuelles → 403 dans ce conteneur | **ODbL** (Open Data Commons Open Database License) — lu sur `/page/copyright/` |
| OS Name Books de Kilkenny | Formes de noms de lieux relevées ~1830 | Numérisation partielle | [HYPOTHÈSE] | Non localisé précisément cette session | — |
| **Archives et imprimés** |
| O'Flanagan 1930 — OS Letters, Kilkenny 1839 | Description de « Tullaghanbrogue » par les topographes de l'OS | Typescript numérisé | [FAIT existence / MACHINE LOCALE lecture] | `askaboutireland.ie` HTTP 403 dans ce conteneur ; original salle de lecture RIA | Public |
| Griffith's Valuation (1847-1864) | Occupants de Grove et porteurs du nom St Leger/Ledger dans le comté (vers 1849-50) | Index par paroisse (Failte Romhat) ; askaboutireland (copies archivées) | [FAIT] index par nom lu (138 paroisses) · [À VÉRIFIER] bailleur immédiat, surface, valeur | `failteromhat.com/kilkenny.php` HTTP 200 ; `askaboutireland.ie` HTTP 403, défi anti-robot (Cloudflare), non contourné | Public / Valuation Office ; Failte Romhat = extraits d'index |
| Valuation Office — Cancelled Books | Suivi des occupants 1850s-1980s | PDF couleur par comté, non indexés | [FAIT existence] | `historyireland.com/valuation-office-cancelled-books/` HTTP 200 ; conservation Tailte Éireann | Public |
| Census 1901 / 1911 | Recensement nominatif (Grove, porteurs du nom) | Site NAI, nouvelle adresse + API JSON publique | [FAIT] (lu le 2026-09-29) | `nationalarchives.ie/collections/search-the-census/` HTTP 200 ; API `api-census.nationalarchives.ie/census/query` sans authentification ; ancienne adresse `census.nationalarchives.ie` hors service | Public / National Archives of Ireland |
| Tithe Applotment Books (1823-1837) | Exploitants de la paroisse (indexée « Grove ») et porteurs du nom | Site NAI hors ligne ; copies archivées (Wayback Machine) | [FAIT] paroisse « Grove » (copies de 2014) · [À VÉRIFIER] reste du comté | `titheapplotmentbooks.nationalarchives.ie` hors service ; Wayback : HTTP 429 après lecture en masse, à ne pas refaire | Public / NAI |
| Irish Roots (`app.irishroots.ie`) | Comptes par nom et par townland (TAB, Griffith's, recensements) | HTML | [À VÉRIFIER] source secondaire, à recouper | HTTP 200 ; conditions d'usage : pas de collecte automatisée, pages isolées seulement | Données NAI + OpenStreetMap |
| Registry of Deeds | Transactions foncières enregistrées depuis 1708 | Index + mémoriaux, salle de lecture Dublin | [HYPOTHÈSE procédure] | Non testé cette session | Public / Tailte Éireann |
| Calendar of Ormond Deeds | Actes de la seigneurie d'Ormond (dont Kilkenny), 1172-1603 | 6 vol., éd. Curtis/IMC, PDF image avec couche texte | [FAIT] | Site de l'IMC, `irishmanuscripts.ie/digital/Calendar of Ormond Deeds Vol. I. 1172-1350/…` (même schéma pour II à VI) ; relevé St Leger : `sources/actes-ormond-curtis.md` | Domaine public (Curtis † 1943), téléchargement libre |
| Irish Fiants (Tudor) | Concessions royales XVIe s. | Reports of the Deputy Keeper (repro.) | [À VÉRIFIER] | Non localisé sur archive.org avec les requêtes testées cette session | — |
| *Inquisitionum...repertorium* (Hardiman, 1826) | Inquisitions post-mortem (manoir de Tullaghanbrogue, 1607/1626-7) | 2 volumes numérisés | [FAIT existence / À VÉRIFIER vol. I = Lagenia] | `archive.org/details/india.history.resource.77918` (Vol. I) et `.77919` (Vol. II) | Domaine public |
| Civil Survey 1654-6 | Description des terres, paroisse par paroisse | Volumes IMC (Simington) | [À VÉRIFIER — comté de Kilkenny probablement absent] | Seul un volume Waterford avec appendice partiel « Kilkenny city and liberties » identifié | Public |
| Virtual Record Treasury of Ireland | Reconstitution des archives détruites en 1922 | Portail de recherche numérique | [FAIT accessible / À VÉRIFIER contenu] | `virtualtreasury.ie` HTTP 200 | Public |
| Estate papers Desart/Cuffe | Titres du « manor of Tullaghanbroge » après 1666 | Fonds NLI + landedestates.ie | [FAIT sites accessibles / À VÉRIFIER fonds précis] | `landedestates.ie` HTTP 200 ; `nli.ie` HTTP 200 ; recherche ciblée non aboutie cette session | Public |
| Carrigan 1905, *Diocese of Ossory*, vol. 3 | Référence SMR principale (p. 385-9) | Livre numérisé | [FAIT] | `archive.org/details/historyantiquiti0003revw` (vol. 3 confirmé) | Domaine public |
| Orpen 1909, JRSAI 39, « Motes and Norman castles in Ossory » | Motte attribuée au manoir de Tullaghanbrogue, St Leger | Article de revue | [FAIT existence JSTOR / À VÉRIFIER lien exact] | `jstor.org/journal/transkilkarchsoc` HTTP 200 (revue mère existante ; lien stable de l'article JRSAI non récupéré) | JSTOR / RSAI |
| O'Kelly 1969, *Place-names of Co. Kilkenny* | Étymologie des toponymes du comté | Ouvrage imprimé | [HYPOTHÈSE] | Non testé, cité par le SMR | — |
| Old Kilkenny Review | Articles annuels (Kilkenny Archaeological Society, depuis 1948) | Revue + index en ligne | [FAIT] | `kilkennyarchaeologicalsociety.ie/okr-index/` HTTP 200 | Kilkenny Archaeological Society |
| **Folklore** |
| Schools' Collection (dúchas.ie) | Récits collectés 1937-39 dans les écoles de la paroisse | Manuscrits numérisés | [FAIT accessible / À VÉRIFIER école précise] | HTTP 200 (→ `/en`) ; navigation par comté/LogainmID confirmée, école de Tullaghanbrogue non localisée | National Folklore Collection UCD, licence non relue [À VÉRIFIER] |
| Main Manuscript Collection | Collecte adulte pré-1937, peu numérisée | Manuscrits (UCD) | [HYPOTHÈSE] | Non testé | UCD |
| **Contexte naturel** |
| GSI — géologie (substrat, dépôts quaternaires) | Carte 1:100 000 | WMS (`gis.epa.ie/geoserver`) | [FAIT service / À VÉRIFIER unité exacte sous Grove] | `GetCapabilities` HTTP 200 | CC BY 4.0 (GSI) |
| Teagasc/EPA — Irish Soil Information System | Séries de sol (213 séries), drainage | WMS `EPA:SOIL_SISNationalSoils` | [FAIT] | HTTP 200 | CC BY 4.0 |
| EPA — hydrographie (WFD) | Cours d'eau le plus proche : **Ennisnag Stream** | WFS `EPA:WFD_RiverWaterBodiesActive` | [FAIT] | HTTP 200 ; requête bbox réelle → entité « ENNISNAG STREAM_010 » (EU_CD IE_SE_15E020700) | Public / EPA |
| **Sources humaines** (contacts institutionnels publics) |
| National Monuments Service | Autorité de tutelle SMR/RMP, consentement ministériel | `archaeology.ie` | [FAIT] | Accessible (confirmé ce jour) | Institution publique |
| Heritage Officer, Kilkenny County Council | Interlocuteur patrimoine du comté | `kilkennycoco.ie` | [FAIT] | → `/eng/` HTTP 200 | Institution publique |
| Kilkenny Archaeological Society (Rothe House) | Mémoire locale, bibliothèque, Old Kilkenny Review | `rothehouse.com` / `kilkennyarchaeologicalsociety.ie` | [FAIT] | HTTP 200 (les deux) | Institution associative |
| Sociétés d'histoire locale (Callan, Kilmanagh, Danesfort...) | Mémoire de proximité | À identifier | [HYPOTHÈSE] | Non identifiées nommément cette session | — |
| Paroisse de Tullaghanbrogue/Callan | Registres, mémoire orale | Contact paroissial | [HYPOTHÈSE] | Non identifié cette session | — |
| National Museum of Ireland | Objets et fichiers topographiques | `museum.ie` | [FAIT] | HTTP 302→200 | Institution publique |

---

## Détail des sources

### 1. Archéologie

#### 1.1 SMR Open Data — la source la plus riche pour ce lieu précis

**Service** : `https://services-eu1.arcgis.com/HyjXgkV6KGMSF3jt/ArcGIS/rest/services/SMROpenData/FeatureServer/0`

**Test réel effectué cette session** :
```
GET .../query?where=SMRS='KK023-031004-'&outFields=SMRS,MONUMENT_CLASS,TOWNLAND,COUNTY&f=json
→ HTTP 200, réponse JSON complète (coordonnées ITM 645497/650176, WEB_NOTES, REFERENCES_)
```

**Description lue directement dans le service** (`serviceDescription`) :
> « *This Archaeological Survey of Ireland dataset is published from the database of the National Monuments Service Sites and Monuments Record (SMR). Open Data Bulk Data Downloads (version date: 01/12/2025)* »

La date de version 01/12/2025 correspond à celle citée dans le brief.

**Licence** : Creative Commons Attribution 4.0 International, attribution « National Monuments Service, Government of Ireland » — lue sur `archaeology.ie/open-data` (HTTP 301, accessible).

**Statut** : [FAIT]

#### 1.2 SMR Zones — ce qu'une zone représente juridiquement

Service jumeau : `SMRZoneOpenData` FeatureServer. Son `serviceDescription`, lu cette session, clarifie un point souvent mal interprété :
> « *SMRZones represent an area around each monument... This area does not define the extent of the monument, nor does it define a buffer area beyond which ground disturbance should not take place... It is not a constraint area for screening.* »

Traduction : la zone SMR n'est ni le périmètre du monument ni une zone de contrainte d'examen — seulement l'aire dans laquelle le monument est réputé se trouver.

Les fichiers déjà présents dans le scratchpad (`smr_5km.geojson`, `smr_3km.geojson`, `smrzones_5km.geojson`) sont des extraits ponctuels de ces mêmes services. Pratiques pour cette session, mais la source pérenne à citer reste le service ArcGIS en direct, pas l'extrait local.

**Statut** : [FAIT]

#### 1.3 RMP_extents et le RMP de Kilkenny 1996 (manuel + cartes légaux)

Champs lus dans le schéma du service `RMP_extents` : `image_url`, `county`, `SHEET_NO`, `pdf_page_no`.

- Une requête attributaire `county='KILKENNY'` renvoie 0 résultat : le champ stocke en réalité la valeur « Co. Kilkenny ».
- Une requête **spatiale** au point exact (lon/lat WGS84) fonctionne : elle renvoie la planche `023-`, `pdf_page_no` 24, et un `image_url` vers la carte RMP scannée de 1996.

Le **manuel RMP de Kilkenny (1996)** — la liste légale des monuments protégés au sens de l'art. 12 de la loi de 1994 — est publié en PDF OCRisé sur archaeology.ie, avec la carte correspondante :
- Manuel : <https://www.archaeology.ie/app/uploads/2025/03/Archaeology-RMP-Kilkenny-Manual-1996-0022.pdf>
- Carte : <https://www.archaeology.ie/app/uploads/2025/03/Archaeology-RMP-Kilkenny-Map-1996-0023.pdf>
- Les deux répondent HTTP 200 ; téléchargés et lus par l'orchestrateur le 2026-09-28.

La page « 023- 3 » du manuel liste, pour **GROVE** :
- `KK023-030---` — « Ecclesiastical remains » (avec les sous-entrées -03001 à -03005)
- `KK023-03101-` — « Earthwork(s) »
- `KK023-032---` — « Moated site »

C'est la preuve documentaire que le complexe est bien inscrit au RMP légal — pas seulement au SMR, qui est la base de connaissance. Le RMP est la liste qui déclenche l'obligation légale de notification (voir `CADRE_LEGAL.md`, §1). Exemplaires papier consultables aussi au Planning Department du comté (feuilles « Sheet 1-16, 17-33, 34-47 », cf. §1.6 ci-dessous).

**Statut** : [FAIT]

#### 1.4 NIAH

Requête testée sur une fenêtre d'environ 7×6 km centrée sur Grove (`returnCountOnly=true`) → **12 entités**.
Le service fonctionne, mais aucune requête n'a isolé le townland de Grove lui-même — à affiner avec une géométrie plus précise si besoin.

**Statut** : [FAIT]

#### 1.5 excavations.ie — correction par rapport au brief

**excavations.ie est accessible** (HTTP 200, contenu réel récupéré). Le brief le listait comme bloqué ; un test direct cette session montre le contraire, y compris sur le moteur de recherche interne :
```
GET https://excavations.ie/?s=Tullaghanbrogue → HTTP 200
"Sorry, but nothing matched your search terms" → 0 rapport de fouille sous ce nom
```

Pied de page lu : « *Copyright © 2026, Wordwell Ltd., Excavations.ie* ».

**Statut** : [FAIT] (accès), [FAIT] (0 résultat pour ce townland)

#### 1.6 Kilkenny County Development Plan

La version consultée (`kilkennycoco.ie/cdp/cdpvol1/vol1/vol1sec9.htm`, HTTP 200) est probablement antérieure au plan 2021-2027 actuellement en révision sur `consult.kilkenny.ie` (chapitre 9.3.1, « Archaeological Heritage »).

Cette dernière URL a échoué (connexion réinitialisée) depuis ce conteneur → [MACHINE LOCALE].

Le texte lu recommande de vérifier systématiquement les mises à jour sur `archaeology.ie`.

**Statut** : [FAIT version ancienne / À VÉRIFIER version en vigueur]

---

### 2. Cartes anciennes

#### 2.1 Down Survey : accès rétabli (2026-09-29, depuis un Mac, `curl -4`)

- `https://downsurvey.tcd.ie/` échoue aussi depuis un Mac (`curl: (60) SSL: no alternative certificate subject name matches target host name`). `http://downsurvey.tcd.ie/` et `https://downsurvey.tchpc.tcd.ie/` redirigent vers **`https://www.downsurvey.ie/`** (HTTP 200) : c'est le site actuel, un WordPress dont le contenu est injecté par JavaScript (le HTML brut paraît vide, d'où le constat « contenu réduit » de la session cloud). **[FAIT]**
- Menus : About · Down Survey Maps (`/down-survey-maps/`) · Historical GIS (`/historical-gis/`) · Books of Survey and Distribution (`/books-of-survey-and-distribution-bsd/`). **[FAIT]**
- **API JSON publique**, appelée par le site lui-même, préfixe `https://www.downsurvey.ie/wp-json/petty/v1/` : `landowners` (7 293 noms), `landowner-details-for-search/{id}` (townlands d'un propriétaire en 1641 et 1670), `townland-details/{id}` (nom du Down Survey, propriétaires, surfaces), `bsd-data` (index des images BSD par comté, baronnie et paroisse), `map-data` (cartes disponibles), `religion-data/{comté}`. Exemple : <https://www.downsurvey.ie/wp-json/petty/v1/townland-details/90879> (Grove). **[FAIT]**
- **Images BSD** : `https://www.downsurvey.ie/down-survey-of-ireland-data-prep/data/output/bsd/images/full/QRO_1_1_3_12_Page407.jpg` (Tullaghanbrogue et Killalow) ; le numéro de page vient de `bsd-data`. **[FAIT]**
- **Carte de baronnie** (tuiles Zoomify, 9484 × 7274 px) : `https://www.downsurvey.ie/down-survey-of-ireland-data-prep/data/output/maps/02-Barony/Kilkenny/Sheelogher/ImageProperties.xml`, puis `TileGroup{n}/{z}-{x}-{y}.jpg`. **[FAIT]**
- **Liens directs vers une carte** (vérifié le 2026-10-30 dans un navigateur) : la page `/down-survey-maps/` lit `?c=<comté>&bm=<baronnie>&p=<paroisse>`, noms exacts de `map-data`. Shillelogher : <https://www.downsurvey.ie/down-survey-maps/?c=Kilkenny&bm=Sheelogher> ; Ballicallan : `?c=Kilkenny&bm=Cranagh&p=Ballicallan+and+Tullohan`. Utilisés par la carte (« Cartes anciennes »). **[FAIT]**
- **Cartes de paroisse et terriers** (vérifié le 2026-10-12, corrigé le 2026-10-30) : le site les donne quand on choisit une paroisse dans la liste « Parish » (le terrier en vignette « Terrier ») ; seulement pour les paroisses copiées en 1786 (NLI). `map-data` liste les cartes de paroisse (`"type": "parish"`, avec comté et baronnie) ; images en `…/data/output/maps/03-Parish/{comté}/{baronnie}/{nom}/ImageProperties.xml`, terrier en `…/maps/04-Terrier/{comté}/{baronnie}/{nom} t/ImageProperties.xml` (HTTP 200 pour « Ballicallan and Tullohan », Crannagh). Ce sont des copies de 1786 conservées à la NLI. Lecture : HISTOIRE.md §5.1. **[FAIT]**
- **Limites** : pas de carte de paroisse, de terrier ni de texte de baronnie pour Shillelogher (404 ; le terrier de Draper, 1657, est à la British Library, Add MS 72872, f. 17-22, non numérisé) ; l'appel `townland-ids-for-tile` met plus de 60 s (ne pas l'utiliser) ; le champ « 1670 » de la base est faux pour Grove et Dairyhill (HISTOIRE.md §5.1) ; les surfaces de la base sont en hectares, pas en acres. **[FAIT]**

**Statut** : [FAIT] (accès et lecture). Résultats : HISTOIRE.md §4.6 et §5.1.

#### 2.2 OS 6-inch / 25-inch — Tailte Éireann (GeoHive, MapGenie) : verrouillé (testé le 2026-09-29 depuis un Mac)

- `webapps.geohive.ie` n'existe plus (NXDOMAIN sur trois résolveurs). **[FAIT]**
- Le « Historic 6 inch » officiel est le service **MapGenie 6 Inch First Edition** (couleur et noir et blanc), en **ITM (EPSG:2157)** : il faudrait un système de coordonnées personnalisé dans Leaflet. Sans jeton, le service répond `{"error":{"code":499,"message":"Token Required."}}` et ses relais `utility.arcgis.com` renvoient 403, y compris depuis la carte en ligne. **[FAIT]**
- Licence (fiche ArcGIS Online du service, champ `licenseInfo`, et conditions de GeoHive) : réservé au compte ArcGIS Online de Tailte et à ses applications, interdit dans une autre application sans permission écrite (contact digidata@osi.ie) ; toute reproduction exige un permis payant (Copyright Permit CP1, <https://tailte.ie/map-shop/map-licences-and-copyright/>). Le Historic Environment Viewer précise que son autorisation de reproduire les données NMS ne couvre pas la cartographie Tailte. **[FAIT]** (relevé du sous-agent)
- Seule voie : les visionneuses officielles, en lien. La carte du dossier pointe vers le [Historic Environment Viewer centré sur Grove](https://heritagedata.maps.arcgis.com/apps/webappviewer/index.html?id=0c9eb9575b544081b0d296436d8f60f8&center=-7.328378,52.60094&level=16) ; ses couches 6-inch y sont désactivées par défaut, et le visiteur doit accepter les conditions.

**Statut** : [FAIT] inutilisable en superposition.

#### 2.3 National Library of Scotland : tuiles OS 6-inch de Kilkenny (testées le 2026-09-29)

- **Tuiles** : `https://mapseries-tilesets.s3.amazonaws.com/os/kilkenny/{z}/{x}/{y}.png`, XYZ Web Mercator, zooms 1 à 17 (18 → 404), emprise du comté (`metadata.json`), sans clé ni contrôle de Referer, `Access-Control-Allow-Origin: *`. Tuile au point (z17, 62867/42937) : HTTP 200, PNG 256 × 256. **[FAIT]** (revérifié par l'orchestrateur)
- **Édition** : `os/kilkenny` = 1re édition sans courbes de niveau (Kilkenny levé en 1839, publié en 1842 selon les Archives nationales britanniques, MPHH 1/667) ; `os/kilkenny1` (avril 2026) porte des courbes ajoutées, donc un état plus tardif ; `os/kilkenny_2nd` = 2e édition. Les anciennes URL `geo.nls.uk/mapdata2/…` renvoient 404. **[FAIT]** (relevé du sous-agent)
- **Calage** : bon, écart de 2 à 5 m au plus, invisible jusqu'au zoom 16 ; l'église SMR KK023-030001 tombe sur le symbole « Church (in ruins) » de 1839. Mesures contre Esri, les routes OpenStreetMap et les points SMR. **[FAIT]** (relevé du sous-agent ; rendu revu par l'orchestrateur)
- **Droits** : l'en-tête du script de la visionneuse NLS (copie archivée du 3 décembre 2025) demande, pour tout usage dans une application web publique, d'écrire d'abord à geo@nls.uk ou maps@nls.uk (« PLEASE REQUEST PERMISSION FIRST ») ; la NLS dit accepter souvent pour de petits sites, sous conditions CC-BY-NC avec mention de la bibliothèque. La page `maps.nls.uk/copyright.html` est derrière un CAPTCHA, non lue. **[FAIT]** pour le texte lu par le sous-agent (copie archivée ; archive.org bloque désormais la relecture) · **[À VÉRIFIER]** la réponse de la NLS.
- **Décision** : pas de superposition sur la carte publique tant que la NLS n'a pas donné son accord par écrit. En attendant, la carte pointe vers la [visionneuse NLS centrée sur Grove](https://maps.nls.uk/geo/explore/#zoom=16.0&lat=52.60094&lon=-7.32838&layers=257) (numéro de couche repris des liens de la NLS ; page derrière un CAPTCHA, affichage à confirmer par un humain).
- **Code prêt à activer** après accord (Leaflet 1.9.4, testé sur le domaine de la carte le 2026-09-29) : `L.tileLayer('https://mapseries-tilesets.s3.amazonaws.com/os/kilkenny/{z}/{x}/{y}.png', {minZoom: 8, maxNativeZoom: 17, maxZoom: 20, bounds: [[52.2135, -7.7855], [52.9123, -6.9049]], opacity: 0.6, zIndex: 5, attribution: 'Carte OS 6 pouces, 1<sup>re</sup> éd. (levé 1839), courtesy of the National Library of Scotland'})`, avec une case à cocher et un curseur d'opacité dans le panneau. Ne pas y ajouter `crossOrigin` (piège de cache du navigateur).

**Statut** : [FAIT] technique · [À VÉRIFIER] autorisation.

#### 2.4 Taylor & Skinner 1778

Confirmé numérisé sur archive.org : identifiant `TaylorSkinnerMapsOfTheRoadsOfIrelandSurveyed1777`.

Utile pour repérer la route Kilkenny–Callan et les gentry seats mentionnés à l'époque ; d'éventuelles mentions autour de Tullaghanbrogue/Grove restent à vérifier page par page.

**Statut** : [FAIT existence]

#### 2.5 Grand Jury maps de Kilkenny

Non localisées en ligne cette session — probablement des documents d'archives papier uniquement (NLI, Kilkenny Local Studies).

**Statut** : [HYPOTHÈSE]

---

### 3. Imagerie

Le portail `tailte.ie/services/geohive/` et la page produit `tailte.ie/map-shop/professional-map-products/historic-maps-and-data/` répondent tous deux HTTP 200, mais aucun endpoint de tuiles orthophoto n'a été testé directement (pas d'identifiant de couche confirmé, à la différence des flux IGN français déjà documentés pour Armous).

Les fonds Esri World Imagery / Bing / Google restent des fonds satellite génériques à conditions d'usage propriétaires (aucune page de licence relue cette session) — utilisables comme fond de carte, jamais comme donnée réutilisable librement.

Les photographies aériennes historiques OSi (1995/2000/2005) évoquées dans le brief n'ont pas de service en ligne identifié cette session.

**CUCAP** confirme avoir « *several thousand images taken over Ireland (1951-73)* ». Son catalogue de recherche, `cambridgeairphotos.com`, répond HTTP 200. Aucune requête n'a été passée dans le catalogue lui-même pour vérifier la présence d'un cliché oblique sur Grove/Tullaghanbrogue précisément → **[À VÉRIFIER]**, mais la piste est réelle et gratuite à interroger (recherche par townland/comté).

---

### 4. Relief et LiDAR

C'est le point le plus travaillé de cette session, avec des requêtes spatiales réelles.

**Constat de méthode important, non documenté dans le brief** : le portail `gsi.geodata.gov.ie` (racine ArcGIS Enterprise) renvoie HTTP 403, **mais ses services REST individuels répondent normalement**. Le chemin `https://gsi.geodata.gov.ie/server/rest/services/Lidar/<NOM>/MapServer` fonctionne pour au moins 5 couches d'index de couverture :

- `IE_GSI_LiDAR_Coverage_GSI_Phase2_IE26_ITM` (GSI, 2018)
- `IE_GSI_LiDAR_Coverage_OPW_IE26_ITM` (OPW national)
- `IE_GSI_LiDAR_Coverage_TII_IE26_ITM` (Transport Infrastructure Ireland, corridors routiers)
- `IE_GSI_LiDAR_Coverage_OPW_NASC_IE26_ITM` (OPW National Aerial Survey Contract, 2011, 2 m)
- `IE_GSI_LiDAR_Coverage_GSI_DCHG_DP_IE26_ITM` (GSI / Dept. Culture-Heritage / Discovery Programme)

Chaque polygone porte les champs `DATA_URL`, `DATA_NAME`, `LICENCE`, `RESOLUTION`, `DATECAPTUR`, `OWNER`, `SURVEYOR`, `RMS_ERROR`. Attribution lue textuellement dans le champ `LICENCE` :
> « *Contains Irish Public Sector Data (Geological Survey Ireland & the Office of Public Works) licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) licence.* »

**Test au point exact du monument** (ITM 645497, 650176) dans les 5 couches → `"features":[]` à chaque fois. **Aucune couverture confirmée.**

**Test en boîte de 10 km** sur la couche OPW-NASC (2011, 2 m) : des tuiles de 2×2 km bien réelles existent tout autour —
- `OPW_2149`/`OPW_2150` à l'E 646-648 / N 652-656
- `OPW_3414`/`OPW_3417`/`OPW_3418` à l'E 640-644 / N 644-648

mais **aucune tuile ne couvre la case E 644-648 × N 648-652, qui contient précisément le site**. Un manque de couverture localisé apparaît donc dans cette génération de données (2011-2018).

Le jeu national fédérateur `open-topographic-lidar-data` sur `data.gov.ie` (CKAN `package_show`, HTTP 200) confirme que ces mêmes contributeurs — GSI, DCHG, Discovery Programme, Heritage Council, TII, NYU, OPW, Westmeath CoCo — couvrent la période 2015-2021 sous licence CC BY 4.0.

**[FAIT] Contre-vérification de l'orchestrateur (2026-09-28)** : le dossier REST `Lidar` de GSI publie 9 services d'index. Chacun a été interrogé au point exact (ITM 645497/650176, `inSR=2157`, sur le bon numéro de couche) : OPW_NASC/3, OPW/3, GSI_Phase2/12, TII/0, GSI_DCHG_DP/0, OPW_Cork/2, NYU_Dublin/4, WH_CoCo/0 et Photogrammetry_GSI/3. **Les 9 renvoient 0 entité.** Aucune couverture LiDAR ou photogrammétrique ouverte n'est donc indexée sur Grove. **[À VÉRIFIER]** Reste possible un programme postérieur à ces index (après 2021) ou un levé non versé à GSI.

À défaut, Copernicus GLO-30 / EU-DEM (résolution ~25-30 m) donnerait un contexte de pente très général, mais ne permettrait aucune détection de micro-relief (fossé, motte, levée) — non testé cette session.

**Statut global** : [FAIT] pour la méthode et l'absence de couverture dans les 5 couches testées ; [À VÉRIFIER] pour l'exhaustivité (couches non testées).

---

### 5. Toponymie

#### 5.1 logainm.ie

`logainm.ie` répond HTTP 200 sur sa page d'accueil. La fiche du jeu de données correspondant sur `data.gov.ie` confirme que le site donne accès à « *archival records and placenames research conducted by the State* ».

En revanche, sa recherche interne (formulaire `action="/ga/s"`, paramètre `txt`) redirige systématiquement vers `/ga/altcha/verify?returnUrl=...` — un défi anti-robot ALTCHA (preuve de travail résolue en JavaScript) — qui empêche toute extraction automatisée du numéro d'entrée pour « Tullaghanbrogue » ou « Grove » depuis ce conteneur.

**Procédure recommandée** :
1. Recherche manuelle en navigateur sur logainm.ie (le défi se résout normalement pour un navigateur réel).
2. Une fois l'identifiant numérique obtenu, la fiche se lit à `logainm.ie/en/<ID>`.
3. Croisement possible avec le Schools' Collection via `duchas.ie/en/cbes/stories?LogainmID=<ID>`.

**Mise à jour de l'orchestrateur (2026-09-28)** : les fiches passent le défi quand on les lit avec l'outil WebFetch (un navigateur réel aussi), mais pas avec `curl`. Fiche relue : **[26411](https://www.logainm.ie/en/26411) = « An Garrán / Grove »**, townland, barony *Síol Fhaolchair / Shillelogher*, paroisse civile ***Tulchán Bróg / Tullaghanbrogue***, sens « the grove ». Les autres identifiants relevés par le lot Toponymie sont dans `TOPONYMIE.md` et `data/toponymes.geojson`.

**Statut** : [FAIT] pour la lecture des fiches (26411 relue) ; [À VÉRIFIER] pour la recherche automatisée par nom (bloquée par ALTCHA avec `curl`)

#### 5.2 townlands.ie

Confirmé par recherche documentaire : Grove (barony Shillelogher, paroisse Tullaghanbrogue) fait 328 acres, 2 roods et 26 perches, nom irlandais « An Garrán ».

Page de licence lue directement (HTTP 200) :
> « *Since this is derived from OpenStreetMap data, it's under the same licence as that. Namely the Open Data Commons Open Database License (ODbL). Consult the OpenStreetMap Copyright guide for more information.* »

Dernière mise à jour affichée sur le site : 24 avril 2022.

Les pages de townland individuelles renvoient HTTP 403 dans ce conteneur (chemin exact non confirmé pour Grove).

**Statut** : [FAIT]

#### 5.3 OS Name Books de Kilkenny

Non localisés précisément cette session.

**Statut** : [HYPOTHÈSE]

---

### 6. Archives et imprimés

#### 6.1 Le bloc askaboutireland / irishgenealogy — bloqué mais central

Les blocages `askaboutireland.ie` (HTTP 403, confirmé à nouveau cette session) et `irishgenealogy.ie` (HTTP 403, nouveau constat) touchent un nombre important de sources de premier plan :
- **Griffith's Valuation** (occupants du townland de Grove, milieu XIXe s.)
- Les **OS Letters** d'O'Flanagan 1930 (section Kilkenny 1839, qui décrit Tullaghanbrogue)
- Une partie du **Carrigan** numérisé

Toutes restent **[MACHINE LOCALE]** pour un accès direct. L'original des OS Letters se consulte aussi en salle de lecture de la Royal Irish Academy.

*Mise à jour du 2026-09-29 (Mac)* : le blocage d'`askaboutireland.ie` est un défi anti-robot Cloudflare (en-tête `cf-mitigated: challenge`) : il faut un navigateur ordinaire, et personne ne doit tenter de le contourner. L'index par nom de Griffith's se lit sans lui (Failte Romhat, HISTOIRE.md §6.3) ; bailleurs, surfaces et valeurs restent à lire. **[FAIT]**

#### 6.2 Valuation Office — Cancelled Books

Conservés désormais par Tailte Éireann (transfert 2023 depuis Abbey Street vers le Distillery Building), numérisés par comté en PDF non indexés — consultables sur demande.

Procédure décrite sur `historyireland.com/valuation-office-cancelled-books/` (HTTP 200, lu cette session).

**Statut** : [FAIT existence]

#### 6.3 Recensements et Registry of Deeds

- **Census 1901/1911** : **[FAIT]** nouvelle adresse `nationalarchives.ie/collections/search-the-census/` (l'ancienne, `census.nationalarchives.ie`, ne répond plus). Les pages appellent une API JSON publique, sans authentification : `https://api-census.nationalarchives.ie/census/query?surname=…&county=Kilkenny&census_year=1901`, `facets` pour les listes de townlands et de circonscriptions, `query_c19` pour les fragments de 1821-1851. Fiche : `…/census-record/#id=<id>&c20_year=<année>` ; navigation par townland : `…/browse/#census_year=1901&county=Kilkenny&ded=Tullaghanbrogue&townland=Grove`. Noms = index de la NAI, non relus sur les formulaires. Résultats : HISTOIRE.md §6.3 ter.
- **Registry of Deeds** : non testé cette session → [HYPOTHÈSE] pour la procédure exacte.
- **Census of Ireland circa 1659** (Pender, Irish Manuscripts Commission, 1939) : [PDF libre à l'IMC](https://www.irishmanuscripts.ie/digital/censusofireland1659/Census%20Of%20Ireland%201659.pdf) (environ 128 Mo, couche texte OCR). Comté de Kilkenny = pages imprimées 411 à 432 ; baronnie de « Skillellogher » = p. 427-428 ; Gowran = p. 414-417. **[FAIT]** (lu le 2026-09-29). La transcription de rootsweb (`irlkik`) répond 403 : non utilisée.

#### 6.4 Trois textes de référence confirmés sur archive.org

Trois textes directement cités par le SMR ont été localisés avec leur identifiant exact :

**Carrigan 1905**, *The History and Antiquities of the Diocese of Ossory*, vol. 3
→ `archive.org/details/historyantiquiti0003revw` (champ `volume: "3"` confirmé dans les métadonnées)
→ contient les pages 385-9 citées par le SMR pour l'église et le manoir de Tullaghanbrogue.
**Statut** : [FAIT]

***Inquisitionum in Officio Rotulorum Cancellariae Hiberniae asservatarum Repertorium*** (Hardiman, 1826)
→ Vol. I : `archive.org/details/india.history.resource.77918` · Vol. II : `.77919`
→ les inquisitions de 1607 et 1626-7 citées dans le brief (Edmund Sentleger, « of Tullaghanbroge ») proviennent de ce répertoire.
→ la correspondance usuelle Vol. I = Lagenia (Leinster) n'a **pas** été confirmée dans les métadonnées lues cette session.
→ Vol. I, Kilkenny : comté, inquisitions jusqu'à la vue 178 puis index ; ville, vues 200-203 puis index (lu le 2026-12-15). Texte brut utilisable pour repérer, à relire sur l'image : `77918_djvu.txt`.
→ Le recueil n'est pas complet : trois enquêtes de 1692-1693 qui y manquent sont décrites dans le *Journal* de Kilkenny, n. s. vol. 2 (1859), p. 442-443 (`jstor-25502575`).

**Campagnes de 1694-1697** (régiment de Lee, EXIL.md §3.19)
→ Pinard, *Chronologie historique-militaire*, t. IV : Gallica `bpt6k123003m` (dans Chrome), p. 598-600. D'Auvergne, campagnes de 1694, 1695 et 1697 en texte : `distantreader.org/stacks/earlyprint/txt/A37153.txt`, `A37139.txt`, `A37146.txt` (celle de 1696 manque). Dangeau, t. V : `journaldang05dang`, vue = page + 9. Inventaire A1 : `inventairesomma00guergoog`, vue = page + 29.
**Statut** : [FAIT, accès testé]

**Prim, « Memorials of the Family of Langton, of Kilkenny »**, *Journal of the Kilkenny and South-East of Ireland Archaeological Society*, n. s. vol. 5 (1864-1866), p. 85-88
→ `archive.org/details/thejournalofthekilkennyns5`, vues 118 à 121. Lucy Langton et Anthony St Leger (EXIL.md §3.16).
**Statut** : [FAIT, relu sur l'image]
**Statut** : [FAIT existence des deux volumes / À VÉRIFIER Vol. I = Lagenia]

**Calendar of Ormond Deeds** (éd. Curtis, Irish Manuscripts Commission)
→ les six volumes (1932-1943) sont en PDF libre sur le site de l'Irish Manuscripts Commission (« digital editions ») : téléchargés le 2026-12-07 (HTTP 200, 24 à 42 Mo chacun, couche texte exploitable). Sur archive.org, seul le vol. 3 existe (`calendaroformond03ormo`, prêt seulement). Le même site donne aussi *Irish Monastic and Episcopal Deeds from the Ormond Collection* (1936). Relevé : `sources/actes-ormond-curtis.md`.
**Statut** : [FAIT]

**Catalogue de la NLI** (`catalogue.nli.ie`) : les originaux des actes Ormond y sont décrits un par un (cotes « D. »), avec date, parties et lieux. Accessible dans le Chrome d'Engue (pas depuis une session cloud). 24 notices St Leger relevées le 2026-12-07 (HISTOIRE.md §4.1). Pages de résultats lisibles par `fetch` depuis la page ; non numérisés. Leur texte est dans Curtis, sauf la charte de Duiske (D. 128, publiée par Bernard en 1918) et les actes de 1604-1613 (D. 3411, D. 3488, D. 3547), postérieurs à son dernier volume.
**Statut** : [FAIT]

#### 6.5 Sources non confirmées cette session

- **Irish Fiants** : non retrouvés sur archive.org avec les formulations testées (« irish fiants », « fiants ») → [À VÉRIFIER]. Probablement disponibles sous le titre des *Reports of the Deputy Keeper of the Public Records in Ireland* (7e-22e rapports, XIXe s.), non recherchés sous ce titre cette session.
- **Civil Survey** : ne semble **pas** avoir de volume dédié au comté de Kilkenny. Seul un volume Waterford (vol. VI) avec un appendice partiel « Kilkenny city and liberties » a été identifié → à traiter comme absent pour le comté entier sauf contre-preuve.

#### 6.6 Estate papers, JSTOR, Old Kilkenny Review

- `virtualtreasury.ie` (HTTP 200) et les fonds NLI/landedestates.ie (HTTP 200 chacun) sont accessibles pour rechercher les papiers de l'estate Desart/Cuffe (le « manor of Tullaghanbroge » devenu « Cuffe's grove » en 1666). Aucune recherche ciblée n'a abouti avec les chemins testés cette session ; la navigation par formulaire de recherche reste à faire en interface. **Mise à jour du 2026-10-09** : la recherche par formulaire marche (« Tullaghanbroge » : 42 résultats). Les manuscrits de John Lodge (NAI) y donnent la patente d'Edmund du 17 décembre 1607 (Lodge/2/205), l'inféodation de 1621 (Lodge/18/2769) et la concession à George du 29 mars 1639 (Lodge/6/268) ; images en pleine résolution par le serveur IIIF `by2022-prod.adaptcentre.ie` (manifeste `iiif/v1/<n°>/manifest`). Transcriptions : `sources/lodge-patentes-1607-1639.md`. Le catalogue de la NLI (`catalogue.nli.ie`) donne les deux fines Ormond-St Leger du 14 avril 1611 (D. 3487, D. 3488), non numérisées.
- **Orpen 1909** (JRSAI 39) : la revue existe sur JSTOR (`jstor.org/journal/transkilkarchsoc`, HTTP 200) ; le lien stable exact de l'article de 1909 n'a pas été récupéré.
- **Old Kilkenny Review** : index en ligne confirmé accessible (`kilkennyarchaeologicalsociety.ie/okr-index/`, HTTP 200).
- **O'Kelly 1969** : non testé, cité par le SMR uniquement → [HYPOTHÈSE].

#### 6.7 L'exil jacobite en France (ajout du 2026-10-04)

Sources de [`EXIL.md`](EXIL.md) et de [`mission-sellinger/`](mission-sellinger/index.html). Accès testés le 2026-10-02 depuis une session cloud : archive.org y répondait normalement, alors qu'il bloquait le Mac le 2026-09-29.

| Source | Contenu utile | Accès | Statut | Licence |
|---|---|---|---|---|
| *Calendar of the Stuart Papers … preserved at Windsor Castle*, HMC, vol. I à VII | Lettres de Berwick à Jacques III (1713-1714) ; clé du chiffre royal (vol. VI, p. xxxvii) | archive.org : `calendarofstuart01grea` à `07grea`, `calendarofstuart0006unse`. Texte OCR `…_djvu.txt` ; images `…/page/nNNN.jpg` ; recherche plein texte `fulltext/inside.php`, qui donne la page et les coordonnées de chaque ligne | [FAIT] | publications de la HMC de 1902-1916, Crown copyright expiré |
| Stuart Papers originaux (Royal Archives, Windsor) | Originaux des mêmes lettres | Gale, *State Papers Online: The Stuart and Cumberland Papers* : abonnement ; consultation gratuite aux National Archives de Kew. Le site du Royal Collection Trust répond 403 aux requêtes automatiques | [À VÉRIFIER] contenu non vu | Royal Archives |
| O'Callaghan, *History of the Irish Brigades in the Service of France* (1870) | Régiments du Roi, de Sheldon, de Nugent ; listes de Fontenoy (p. 365) et d'Inverness (p. 454) | archive.org `historyofirishbr00ocaluoft` | [FAIT] | domaine public |
| Carrigan 1905, vol. 3, p. 202-203 | Pedigree présenté par « Monsieur Jean Maurice de St. Leger, Paris », et objection de Carrigan | archive.org `historyantiquiti0003revw` (§6.4). Cet OCR lit à tort « Salinger » p. 389 : l'image porte *Sallinger* | [FAIT] | domaine public |
| Pattou, « Famille(s) de Saint-Léger » | Généalogie compilée sans sources primaires : Laurent (p. 17), Antoine, Mathieu et Jean-Bertin (p. 24) | [PDF 2023](http://racineshistoire.free.fr/LGN/PDF/Saint-Leger.pdf) (HTTP 200) ; version 2013 sur stleger.info | [À VÉRIFIER] | droits de l'auteur, citation courte |
| Bernard de Saint-Leger, « Robert de Saint-Léger et le pays d'Yvelines » (1972) | Thèse d'une origine du compagnon de 1066 à Saint-Léger-en-Yvelines ; cite « Molloy : archives familiales ». Rapport `fouille/rapports/2026-12-07-F-bernard-1972-origines.md` | [stleger.info](https://www.stleger.info/les72StLeger/region4/78.familledesaintleger.htm) (HTTP 200) | [HYPOTHÈSE] de l'auteur ; chartes citées relues (« Rotberti de Villa Pari vel de Sancto Leodegario », Mabille 1874, ch. XXI, p. 22) | citation courte |
| Archives diplomatiques (La Courneuve), Mémoires et documents Angleterre | 7MD/75 : mémoire de Le Dran (1716) sur la correspondance entre Jacques III et Torcy | [répertoire 7MD (PDF)](https://archivesdiplomatiques.diplomatie.gouv.fr/media/b8079867-f312-41e5-bc2b-f555b0257810.pdf). Les anciens PDF « Hanovre » du site redirigent vers l'accueil | [FAIT] répertoire, pièces non vues | — |
| SHD Vincennes, sous-série GR Yb | Brevets et commissions par régiment, 1708-1720 (GR Yb 806-810) | [répertoire](https://ia800104.us.archive.org/21/items/GRYbRpertoireMthodiqueISADG/) | [FAIT] répertoire, pièces non vues | — |
| Portraits (Berwick, Jacques III, Torcy, George I<sup>er</sup>) | Illustrations de la page | Wikimedia Commons. L'API de recherche renvoie souvent HTTP 429 ; les vignettes s'obtiennent directement par `upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[0:2]}/{nom}/500px-{nom}`, h = MD5 du nom de fichier (espaces remplacés par `_`) | [FAIT] | domaine public |
| S. Geoffray, *Répertoire des procès-verbaux des preuves de noblesse … écoles royales militaires, 1751-1792* (1894) | Preuves d'entrée de Louis-Justin à l'École royale militaire (nommé le 31 décembre 1780) | [Gallica, bpt6k104830s](https://gallica.bnf.fr/ark:/12148/bpt6k104830s) ; Google Books `4f1AAAAAYAAJ` ; HathiTrust `001964019`. Tous trois derrière un défi anti-robot depuis une session cloud (2026-10-12) : à ouvrir dans un navigateur | [FAIT] existence, non lu | domaine public |
| BnF, Français 31431 (Nouveau d'Hozier 206), dossier 4640 « St-Léger » | Dossier irlandais de d'Hozier de Sérigny : arrêt du 21 juin 1783, deux lettres de Jean-Bertin, preuves de Louis-Justin, généalogie de Hawkins traduite | [Gallica, vues 350-371](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f350.item), lu dans le navigateur le 2026-12-15 (EXIL.md §3.18). Copies d'écran hors dépôt |
| BnF, Français 29933 (Dossiers bleus 388), dossier 10460 « Léger (Saint) » ; Français 32094 (preuves de l'École militaire, 1783) | Contrôle : rien d'irlandais | [Dossiers bleus](https://gallica.bnf.fr/ark:/12148/btv1b100819590/f256.item) et [registre de 1783](https://gallica.bnf.fr/ark:/12148/btv1b9063880p), lus le 2026-12-15 |
| BnF, Français 29244 (Pièces originales 2760) | Saint-Léger, Saint-Liger, Saint-Ligier | Non numérisé au 2026-12-15 ([catalogue](https://archivesetmanuscrits.bnf.fr/ark:/12148/cc545108/cd0e38879)) : salle des manuscrits ou commande de copie |
| La Roque et Barthélemy, *Catalogue des preuves de noblesse* (1867) | « Saint-Léger (Saint-Omer), 1787 » : sans doute Maurice, frère de Louis-Justin [HYPOTHÈSE] | archive.org `cataloguedespreu00laro` | [FAIT] | domaine public |
| Archives nationales, série E (inventaire `FRAN_IR_055895`) | Arrêts en commandement par département ; pour la Guerre en 1783, seulement E 2597 (juillet-décembre). Rien pour janvier-juin 1783, rien de numérisé | [SIV](https://www.siv.archives-nationales.culture.gouv.fr/siv/UD/FRAN_IR_055895/d_1_2_915) : répond en session cloud avec un User-Agent de navigateur (2026-10-12) ; export EAD `rechercheconsultation/consultation/ir/exportXML.action?irId=…` | [FAIT] inventaire | — |
| Archives nationales, Minutier central, MC/ET/LII/913 | Inventaire après décès de Louis-Justin-Joseph de Saint-Leger, 28 avril 1851 (étude Mestayer, rue Martel 15) : peut énumérer les papiers de famille [HYPOTHÈSE] | [notice](https://www.siv.archives-nationales.culture.gouv.fr/siv/UD/FRAN_IR_042255/c1p70c3r6l2j--19ynibvnvprpb) ; reproduction à commander par la SIV | [FAIT] notice, acte non vu | — |
| **NLI, GO MS 353**, *Diary of business done in the Ulster's Office*, 1777-1799, 115 f. | Journal du bureau de Hawkins en février 1783 | [notice](https://catalogue.nli.ie/Record/vtls000580209) ; non numérisé | [FAIT] notice, volume non vu | — |
| *Second Report of the Commissioners on the Public Records of Ireland*, appendice 8 (1811), p. 65-66 | État des archives de l'Office d'Ulster selon Betham : registres et rouleaux | [archive.org](https://archive.org/details/op1243096-1001/page/n72/mode/1up) | [FAIT] lu sur l'image | domaine public |
| NLI, GO MS 470, *Index of unregistered pedigrees*, 398 f. | Peut citer les papiers St Leger gardés par Hawkins en 1783 [HYPOTHÈSE] | [notice](https://catalogue.nli.ie/Record/vtls000581587) ; microfilm POS 9217, non numérisé. Le catalogue NLI s'ouvre dans le Chrome d'Engue | [FAIT] notice, volume non vu | — |
| NLI, GO MS 3, 14, 16, 87, 93-96, 150 | Contrôle des notices : aucun papier St Leger de 1782-1784 | liens dans `fouille/rapports/2026-12-15-X0-catalogue-nli-et-go-165.md` | [FAIT] notices lues le 2026-12-15 | — |
| Base Léonore, LH//2437/61, Jean-Edmond Saint-Leger | Baptême (Paris, 14 août 1780), services, décès (1834) du fils d'Edmond | [notice 335425](https://www.leonore.archives-nationales.culture.gouv.fr/ui/notice/335425), 8 vues, dans un navigateur | [FAIT] lu le 2026-12-15 | pas de copie dans le dépôt |
| Archives nationales, W 308, dossier 401 | Procès d'Edmond Saint-Léger, médecin, janvier 1794 : âge, naissance, domicile | cote donnée par Campardon (1863), p. 192 ; à commander | [FAIT] cote, dossier non vu | — |
| *Réimpression de l'ancien Moniteur*, t. VII, p. 413-414 | Edmond à Tabago : discours de Dillon et décret du 17 février 1791 | [archive.org, vue 439](https://archive.org/details/rimpressiondela18univgoog/page/n439/mode/1up) (p. 412 lue en texte reconnu seulement) | [FAIT] lu sur l'image le 2026-12-15 | domaine public |
| É. Campardon, *Marie-Antoinette à la Conciergerie* (1863), p. 192 | Récit de Rosalie Lamorlière (le verre d'eau), note 1 sur Edmond | [archive.org](https://archive.org/details/marieantoinette02campgoog/page/n213/mode/1up) | [FAIT] lu sur l'image le 2026-12-15 | domaine public |
| L. Swords, *The Green Cockade* (1989), p. 90 | Edmond : irlandais, 41 ans, ancien élève du collège irlandais | [archive.org](https://archive.org/details/greencockadeiris0000swor), prêt ; la recherche dans le livre montre la page | [FAIT] lu | sous droits |
| *Almanach royal* 1784, p. 484 | Docteurs-régents de Paris : « Geilles de Saint-Leger » | [archive.org](https://archive.org/details/almanachroyal1784adam) | [FAIT] lu | domaine public |
| Fabry, *Historiettes* (1919), p. XIII | L'abbé de Fabry, qui reçoit l'original de Hawkins en 1784 ; papiers chez la famille d'Ayrenx | archive.org `leshistoriettesd00fabr` | [FAIT] lu | — |
| Archives nationales, MM 810-817 | L'inventaire `FRAN_IR_056418` les décrit comme « Honneurs de la Cour » (1577-1789) ; un guide de la NLI (lu par aperçu, page protégée) y voit des preuves de familles irlandaises (1768-1788), sans Saint-Léger | SIV | [À VÉRIFIER] | — |

#### 6.8 Les sources irlandaises du rapport n° 10 (ajout du 2026-10-12)

Accès testés le 2026-10-12 depuis une session cloud. Résultats : HISTOIRE.md §4.3, §4.7, §5.1 ; rapport `notes/2026-10-12-rapport-10.md` ; demandes de copies `notes/2026-10-12-demandes-copies.md`.

| Source | Contenu utile | Accès | Statut |
|---|---|---|---|
| NLI, base « Sources » (`sources.nli.ie`, VuFind) | Actes St Leger d'Odogh (1317-1550), Patrick St Leger officier d'Ormond (1608, 1615), articles de l'*Old Kilkenny Review* | Pages de résultats publiques (`/Search/Results?lookfor=…`) ; pages `Record/…` et API `/api/v1` derrière un défi Cloudflare : le texte des notices se lit dans la liste de résultats | [FAIT] |
| NLI, catalogue (`catalogue.nli.ie`) | Fines de 1611 (D. 3487, D. 3488) | Défi Cloudflare sur tout le site depuis une session cloud | [FAIT] notices lues le 2026-10-09 |
| British Library, Add MS 72872 (Petty Papers, vol. XXIII), f. 17-22 | Terrier de Shillelogher (Draper, 1657), « Tullahane », « Killalow », carte f. 19 | [notice](https://searcharchives.bl.uk/catalog/040-001949842), non numérisé | [FAIT] notice |
| *The Irish Genealogist*, vol. 4 (IGRS) | « Ossory and Leighlin Administration Bonds » (n° 5, 1972, p. 477-489) ; index des testaments des manuscrits de Carrigan (n° 3, 1970) ; dispenses de mariage d'Ossory (n° 4, 1971) | [table du volume](https://www.irishancestors.ie/irish-genealogist-vol-4) ; articles en vente, HTTP 403 aux requêtes automatiques | [FAIT] table, articles non lus |
| Index des *administration bonds* d'Ossory, 1660-1857 | Originaux brûlés en 1922 ; index sur microfilm (NLI, NAI) | Wood, *Guide to the Records* (1919), p. 244 (archive.org) | [FAIT] existence ; cotes de microfilm [À VÉRIFIER] |
| Carnets de Carrigan, St Kieran's College (Kilkenny) | 10 grands et 150 petits carnets, index publié ; abstracts des bonds d'Ossory vus avant 1922 | [page des archives](https://www.stkieranscollege.ie/college_pages/archives/) : demandes par le secrétariat | [FAIT] existence |
| *Repertorium* I (1826), Kilkenny, Jacques I<sup>er</sup>, n° 41 (18 août 1623) | Patrick St Leger, co-saisi avec le baron de Burnchurch ; « Bwolye al' Liffirgill » ; fine à Michael Cowley et Peter Roth | archive.org `india.history.resource.77918`, vue `n162` (pas d'OCR interrogeable : `inside.php` répond « No hOCR ») | [FAIT] relu sur l'image |
| M. M. Phelan, *Old Kilkenny Review* n° 21 (1969), p. 86-88 | « St. Leger-Comerford Tomb at Grove » : tombe d'Oliver et d'Ellen Comerford, fretté, restauration par « the Baron St Leger of Tallaghan » (notice NLI PS_UR_022825) | [PDF](https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2021/05/OKR1969-87-Margaret-M-Phelan-St-Leger-Comerford-Tomb-at-Grove-near-Grange-Co-Kilkenny.pdf) ; le site de la Kilkenny Archaeological Society répondait 500/508 le matin, 200 l'après-midi. Liste des PDF d'une année : `kilkennyarchaeologicalsociety.ie/old-kilkenny-review-AAAA/` | [FAIT] lu |
| logainm.ie | Noms de lieux (Mooretown, Kilseline) | Défi Altcha (CAPTCHA) depuis une session cloud : non contourné | — |

#### 6.9 Les sources de 1689-1697 du rapport n° 11 (ajout du 2026-11-13)

Résultats : EXIL.md §3.7 ; rapport `notes/2026-11-13-rapport-11.md`.

| Source | Contenu utile | Accès | Statut |
|---|---|---|---|
| *Calendar of State Papers Domestic*, William and Mary (1689-1697), 8 volumes | Lettre de Sydney du 23 janvier 1693 (« Ensign St. Leger », Kilkenny) ; rapparees pendus ou exécutés ; homonyme londonien | archive.org : `calendarofstatep01grea_2`, `02grea_1`, `03grea`, `04grea_0`, `05grea_0`, `01grea_3`, `02grea_2`, `03grea_0` ; recherche plein texte `inside.php` (donne la vue) | [FAIT] |
| HMC, *Ormonde Manuscripts*, nouvelle série, vol. 6-8 | Rien sur les St Leger de Kilkenny ni sur des rapparees du comté dans les années 1690 | archive.org `calendarofmanusc06greauoft` à `08` | [FAIT NÉGATIF] |
| G. Story, *Impartial History of the Wars of Ireland* (1691-1693) | Définition des rapparees ; pendaisons (Clonmel) | archive.org `impartialhistory00stor` | [FAIT] |
| *Statutes at Large … Ireland*, vol. 3 (1786) | Loi de 1695 contre les tories et rapparees (7 Guillaume III, chap. 21) | archive.org `bim_eighteenth-century_public-general-acts-131_ireland_1786_3` (OCR médiocre) | [FAIT] |
| R. Steele, *Tudor and Stuart Proclamations* (1910), vol. 1 (Angleterre) et 2 (Irlande) | Tories proclamés (aucun St Leger) ; n° 4054, bandits de grand chemin à Londres (1690) | archive.org `b24872763_0001`, `b24872763_0002` | [FAIT] |
| J. G. Simms, « Kilkenny in the Jacobite War, 1689-91 », *Old Kilkenny Review* n° 13 (1961) | Proscriptions de 1691, « Michael St. Leger » admis au traité de Limerick | [PDF de la Kilkenny Archaeological Society](http://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2021/02/OKR-1961-10-J-G-Simms-Kilkenny-in-the-Jacobite-War.pdf) ; les 800 PDF de l'*Old Kilkenny Review* (1947-2016) se téléchargent page par année | [FAIT] |
| J. G. Simms, *War and Politics in Ireland 1649-1730* (1986 ; rééd. 2003, ISBN 9780826436092) | Ch. 12 = l'article de 1961 ; ch. 15-16 sur la paix et le traité de Limerick | archive.org `warpoliticsinire0000simm` réservé aux lecteurs handicapés ; Google Books en aperçu (`J_mhTDua9-kC`) ; 95 à 240 £ d'occasion | [FAIT] accès |
| J. G. Simms, « Irish Jacobites », *Analecta Hibernica* n° 22 (1960) | Listes de proscrits avec dates et tribunaux | [JSTOR 25511880](https://www.jstor.org/stable/25511880), compte gratuit d'Engue (10 articles par mois, dans son Chrome) ; non vendu en ligne par l'IMC | [FAIT] lu, p. 22, 42-44 et 102 (EXIL §3.8, §3.15) |
| R. C. Simington et J. MacLellan, « Oireachtas Library, List of Outlaws, 1641-1647 », *Analecta Hibernica* n° 23 (1966), p. 317-367 | Proscrits de 1641-1647 : aucun St Leger | [JSTOR 25511902](https://www.jstor.org/stable/25511902), même compte | [FAIT NÉGATIF] recherche dans le texte |
| NLI, MS 2181, volume de transcriptions du Rev. James Graves (années 1850) | Inquisitions et actes du comté de Kilkenny, XVIe-XVIIe s. ; cité par le livre de famille pour Anthony (1691) et James (1695) | [notice MS_UR_035778](https://catalogue.nli.ie/Record/MS_UR_035778) ; non numérisé, copie sur demande | notice lue, contenu non lu |
| J. Cosgrave, *A Genuine History … of the Most Notorious Irish Highwaymen, Tories and Rapparees* (1747) | Aucun St Leger | archive.org `bim_eighteenth-century_a-genuine-history-of-the_cosgrave-j_1747` | [FAIT NÉGATIF] |
| C. Vallancey, *Collectanea de rebus hibernicis*, vol. 2 (1786), p. 435-437 | Charte de Kilkenny de 1687 : James et Geoffry St Leger bourgeois, Knaresborough, Ley, Archer | archive.org `b28770481_0002` | [FAIT] |
| *Calendar of Treasury Papers* 1557-1696 et 1697-1702 ; *Calendar of Treasury Books* vol. 9-12 | Nombre de proscrits (4 000 en 1692, 5 373 en 1699) ; les Brennan de Kilkenny ; aucun St Leger de Kilkenny | archive.org `calendaroftreasu0000vari_v0n8` ; [British History Online](https://www.british-history.ac.uk/cal-treasury-books/vol9), libre | [FAIT] |
| Registry of Deeds Index Project (memorials depuis 1708) | Mémoire n° 44049 (1729), Robert St Leger de Fennerstown | [irishdeedsindex.net](https://irishdeedsindex.net/search/index.php), formulaire public | [FAIT] |
| Virtual Record Treasury (API de recherche du site) | SP 63/355/7/A (liste de 1692, sans noms dans la notice) ; SP 63/345/159 (1663, Geoffrey de Newtown) | `by2022-prod.adaptcentre.ie/IR_REST_V2/webapi/doc_search` | [FAIT] |
| Lart, *Parochial Registers of Saint Germain-en-Laye* (1910-1912) ; *Calendar of the Stuart Papers*, vol. 1 | Aucun St Leger avant 1713 ; « Miss Archer » (1702-1703) | archive.org `parochialregiste01sainuoft`, `02sainuoft`, `calendarofstuart01greauoft` | [FAIT] |
| *A List of the Claims as they are entred with the Trustees at Chichester-House* (Dublin, 1701) | Réclamations sur les biens confisqués : Newtown confisquée sur Geoffrey St Leger (p. 354, n° 3094 et 3097) ; témoins St Leger de 1660 à 1689 | Google Books `4GhZAAAAYAAJ`, consultable en entier, recherche dans le livre ; bloqué par CAPTCHA depuis une session cloud, lu par Engue dans son navigateur le 2026-11-13 (captures relues) | [FAIT] |
| « Abstracts of the Conveyances from the Trustees of the Estates and Interests forfeited in 1688 », *Reports … respecting the Public Records of Ireland*, 11e-15e rapports (1821-1825, éd. 1829), p. 348-396, index p. 397 | Toutes les ventes enregistrées de 1702-1703 : acheteur, prix, terres, ancien propriétaire ; aucune vente de Newtown ni d'un bien St Leger de Kilkenny ; ventes Archer | archive.org `india.history.resource.109923` (OCR complet). Le *Book of Postings and Sale* (1703) lui-même n'est pas numérisé (Google Books `Otg-0gEACAAJ`, `EgjzMgEACAAJ` : notices sans image) | [FAIT] |
| J. O'Hart, *The Irish and Anglo-Irish Landed Gentry* (1887), app. 26-28 | Listes de noms des proscrits, bénéficiaires et acheteurs williamites, sans les terres | archive.org `irishlandedgentr00ohar` | [FAIT] |
| *Journals of the House of Commons of Ireland*, vol. 2 (1692-1713) | Pétitions sur les proscriptions et les rapparees | Google Books `LMpOAQAAMAAJ`, à ouvrir dans un navigateur | non lu |
| H. Murtagh, *Regimental lineages and officer lists of the Irish Jacobite army* (Four Courts Press, ISBN 978-1-80151-173-5) | Environ 4 500 officiers, indexés | Annoncé pour mai 2027 (page de l'éditeur relue le 2026-11-13), 45 € | à paraître |

---

#### 6.10 Les origines de la famille (ajout du 2026-12-04)

Résultats : HISTOIRE.md §4.0 et §4.1 ; arbre généalogique (page claude.ai privée). Tous sur archive.org, lus depuis une session cloud le 2026-12-04.

| Source | Contenu utile | Identifiant archive.org | Statut |
|---|---|---|---|
| Gilbert, *Register of the Abbey of St Thomas, Dublin* (1889) | Chartes de William de St Leger (CXLIV-CXLVII, CLX, CLXI) | `registerofabbeyo0000john` | [FAIT] CXLV relue |
| Sweetman, *Calendar of Documents relating to Ireland*, t. II et V | Partage Marshal de v. 1247 (n° 1618) ; William chevalier en Idrone (1306-7) | `calendarofdocume02grea_0`, `calendarofdocume05grea_0` | [FAIT] n° 1618 relu |
| *Calendar of the Justiciary Rolls*, t. III | William de St Leger, sénéchal, v. 1307 | `calendarofjustic03irel` | OCR |
| Orpen, *Ireland under the Normans*, t. II-III (1911-1920) | William de St Leger, « probable feoffee » de Marshal (t. II, p. 226) | `orpen-ireland-under-the-normans-v-2` | [FAIT] p. 226 relue |
| *Reports of the Deputy Keeper*, 11<sup>e</sup> et 15<sup>e</sup> (fiants d'Élisabeth) | Fiants n° 769 (1565) et 4387 (1584) | `op1250640-1001`, `op1251438-1001` | n° 4387 relu |
| Hasted, *History of Kent*, t. V (1797) | Les St Leger d'Ulcombe, la légende de 1066, le Domesday traduit | `b28772155_0005` | [FAIT] p. 388 relue |
| Cleveland, *The Battle Abbey Roll* (1889), t. I-III | Les listes de la Conquête ; Saint-Léger (Manche) | `battleabbeyrollw03battuoft` | [FAIT] t. III p. 100 relue |
| Dupont, *Recherches historiques et topographiques sur les compagnons de Guillaume le Conquérant* (1900) | Les Saint-Léger de Normandie | `rechercheshistor01dupo` | [FAIT] p. 83 relue |
| Loyd, *The Origins of Some Anglo-Norman Families* (1951) | Entrée Saint-Léger éventuelle | introuvable | non lu |
| *St. Leger: the family and the race* (1986) | Généalogie de la famille anglaise | `stlegerfamilyrac0000stle`, prêt seulement | non lu |

### 7. Folklore

`duchas.ie` répond HTTP 200 (redirection vers `/en`).

Structure de navigation du **Schools' Collection**, confirmée par recherche documentaire :
- par comté (`/en/cbes/volumes?CountyID=...`)
- par école (`/en/cbes/schools`)
- par croisement direct avec un identifiant logainm (`/en/cbes/stories?LogainmID=...`)

Aucun identifiant précis d'école pour la paroisse de Tullaghanbrogue n'a été trouvé cette session — le site est une application JavaScript, peu exploitable par simple `curl` → **[À VÉRIFIER en navigateur]**.

Les conditions de réutilisation exactes (habituellement une licence Creative Commons non-commerciale pour ce type de collection) n'ont pas été relues sur le site lui-même cette session → **[À VÉRIFIER]**, à confirmer avant toute citation longue.

La Main Manuscript Collection (collecte adulte pré-1937) est peu numérisée et n'a pas été testée → [HYPOTHÈSE].

---

### 8. Contexte naturel

Le géoserveur `gis.epa.ie/geoserver/EPA/` héberge à la fois la géologie GSI, les sols Teagasc/EPA et l'hydrographie — tous testés et fonctionnels (WMS/WFS, HTTP 200), sous licence Creative Commons Attribution 4.0.

- **Sols** : couche `EPA:SOIL_SISNationalSoils` (213 séries de sol identifiées au niveau national, selon la documentation Teagasc). **[FAIT]**
- **Géologie** : substrat 1:100 000 accessible, mais l'unité exacte sous Grove n'a pas été extraite (`GetCapabilities` confirmé seulement) → **[À VÉRIFIER]**.

**Découverte la plus utile de cette section** : une requête WFS réelle sur `EPA:WFD_RiverWaterBodiesActive` (bbox centrée sur le site) identifie un cours d'eau nommé :

> **Ennisnag Stream** — `NAME: "ENNISNAG STREAM_010"`, `EU_CD: "IE_SE_15E020700"`, longueur 32 km, bassin « 184 Nore », unité de gestion « IE_SE_Kings », `LocalAuthority: "KILKENNY COUNTY COUNCIL"`.

C'est le cours d'eau nommé le plus proche identifié par l'EPA dans le voisinage immédiat des coordonnées du site.

**[À VÉRIFIER]** : la correspondance exacte entre ce tronçon nommé et le « meandering stream » mentionné par le SMR comme longeant le monument au N avant d'être redressé (visible sur la 1ère édition OS 6-inch de 1839) n'a **pas** été vérifiée géométriquement. C'est une piste solide, pas une identification confirmée.

**Statut** : [FAIT] pour le test WFS et le nom du cours d'eau ; [À VÉRIFIER] pour son identification au ruisseau du SMR.

---

### 9. Sources humaines

Uniquement des institutions publiques ou associatives, coordonnées publiques :

- **National Monuments Service** — via `archaeology.ie`, autorité compétente pour tout consentement au titre du National Monuments Act.
- **Heritage Officer**, Kilkenny County Council — `kilkennycoco.ie/eng/`, HTTP 200.
- **Kilkenny Archaeological Society / Rothe House** — `rothehouse.com` et `kilkennyarchaeologicalsociety.ie`, HTTP 200 chacun.
- **National Museum of Ireland** — `museum.ie`, HTTP 302→200, division Irish Antiquities pour les fichiers topographiques.

Non identifiés nommément cette session, à demander à l'utilisateur ou à rechercher via le Heritage Officer :
- Sociétés d'histoire locale de Callan, Kilmanagh ou Danesfort → [HYPOTHÈSE]
- Contact paroissial pour Tullaghanbrogue/Callan → [HYPOTHÈSE]

---

### 10. Compatibilité avec l'app treasure-detector

L'app `treasure-detector` actuelle est construite entièrement sur des flux WMTS IGN (France uniquement, `data.geopf.fr`) — aucune de ces couches ne fonctionne en Irlande.

**À titre de connaissance uniquement** — rappel : détecter en Irlande est une infraction pénale, voir `CADRE_LEGAL.md` — les équivalents irlandais identifiés cette session par couche :

| Couche France (IGN) | Équivalent Irlande | Disponibilité en flux | Licence |
|---|---|---|---|
| Cassini (1756-1815) | Down Survey (carte de Shillelogher, 1657) | [FAIT] — images Zoomify lisibles, pas de flux géoréférencé réutilisable identifié (§2.1) | Carte BnF / site TCD |
| État-major (1820-66) | OS 6-inch, 1re éd. (levé 1839) | [FAIT] tuiles NLS en Web Mercator (§2.3) ; Tailte verrouillé (§2.2) | NLS : autorisation écrite avant usage public ; Tailte : permis payant |
| Ortho courante/IRC | Orthophotos Tailte Éireann | [À VÉRIFIER] — portail confirmé, endpoint de tuile non testé (§3) | Tailte Éireann |
| LiDAR HD (0,5 m) | GSI/OPW Open Topographic LiDAR | [FAIT service, couverture lacunaire à Grove] (§4) | CC BY 4.0 |
| Cadastre Express | Land Registry / Tailte Éireann (`landdirect.ie`) | [FAIT accessible, HTTP 200] — structure des données non explorée | Tailte Éireann |
| Atlas des patrimoines (Patriarche) | SMR / National Monuments Service | [FAIT — service ArcGIS testé et fonctionnel, RMP légal inclus] (§1.1-1.3) | CC BY 4.0 |

**Constat** : le seul bloc réellement « prêt à brancher » côté Irlande, avec la même robustesse que les flux IGN documentés pour Armous, est l'écosystème ArcGIS du National Monuments Service (SMR, zones, RMP_extents, NIAH) — REST/JSON, sans authentification, licence claire.

Tout le reste (cartes historiques, LiDAR, orthophotos) demande soit un accès navigateur (protections anti-bot ou blocages proxy constatés sur GeoHive, NLS, Down Survey, askaboutireland), soit une confirmation de couverture avant tout usage.

En l'état, et indépendamment de l'interdiction légale de détecter, l'app telle que conçue pour Armous-et-Cau **ne pourrait pas être redéployée sur l'Irlande sans réécrire entièrement sa couche de cartes anciennes et LiDAR**.
