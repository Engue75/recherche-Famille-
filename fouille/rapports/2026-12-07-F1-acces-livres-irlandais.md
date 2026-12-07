# F1 - Voies d'accès aux livres irlandais « bloqués » (2026-12-07)

Chantier F1. Le but n'est pas de chercher encore par nom, mais de trouver une voie légitime vers : Burtchaell 1888, Simms 1956 et sa thèse de 1952, les *Convert Rolls*, les index de testaments. Aucun CAPTCHA, défi Cloudflare ni connexion contourné ; aucun prêt contrôlé emprunté. Téléchargements dans `$TMPDIR/f1/`.

## 1. En bref

- **Burtchaell 1888 : la voie existe, mais elle passe par le navigateur d'Engue.** Google Books `gH_UAAAAMAAJ` est en **vue totale, domaine public, téléchargement PDF/EPUB ouvert** (flux Atom Google, HTTP 200 : `view_all_pages`, `openAccess enabled`, 296 pages). Depuis cette machine, le téléchargement renvoie HTTP 302 vers `google.com/sorry` (anti-robot) : arrêt, non contourné. Aucune autre copie n'existe (archive.org, Open Library, HathiTrust API, Wikisource, Commons : 0).
- **Simms 1956 : impasse en ligne.** Pas sur archive.org, Open Library `no_ebook`, Google Books sans aperçu, HathiTrust « search-only » (la recherche dans le volume est derrière Cloudflare). **Thèse de 1952 : le PDF est en accès libre sur TARA, mais derrière un défi Cloudflare** : à télécharger dans Chrome.
- ***Convert Rolls* : pas de calendrier libre.** Le livre de 2005 est en prêt archive.org (noté seulement). Mais l'**index nominatif est gratuit** : NAI `genealogy.nationalarchives.ie` (Cloudflare : à ouvrir à la main), FamilySearch (compte gratuit, 52 060 notices), Findmypast.ie (inscription gratuite).
- **Testaments : les deux index sont lus en entier (texte OCR du livre complet)** et, en plus, deux volumes libres de l'IMC jamais lus avant : *Registry of Deeds, abstracts of wills*, vol. II (1746-85) et vol. III (1785-1832). Résultat : 0 Sal(l)inger/Salinger/Sellinger ; les St Leger de Kilkenny ne sont pas dans ces deux volumes.

## 2. Cible 1 : Burtchaell, *Genealogical Memoirs* (1888), p. 17, 34-36

| Voie testée | URL | Code HTTP | Ce qu'on y lit | Statut |
|---|---|---|---|---|
| API Google Books v1 | `https://www.googleapis.com/books/v1/volumes/gH_UAAAAMAAJ` | **429** (quota quotidien du projet) | rien ; arrêt | impasse |
| Flux Atom Google Books (autre hôte, pas l'API) | `https://www.google.com/books/feeds/volumes/gH_UAAAAMAAJ` | 200 | titre, « Sealy, Bryers & Walker », 1888, 296 p., `viewability = view_all_pages`, `openAccess = enabled`, `embeddability = embeddable`, liens `pdfdownload` et `epubdownload` | **[FAIT]** voie légitime |
| Téléchargement PDF (lien du flux) | `https://books.google.com/books/download/Genealogical_Memoirs_of_the_Members_of_P.pdf?id=gH_UAAAAMAAJ&output=pdf&source=gbs_gdata` | **302 -> `google.com/sorry/index`** | écran anti-robot, rien téléchargé | bloqué ici ; non contourné |
| Autres ids Google Books de la même œuvre | `f-b5swEACAAJ`, `M85SrgEACAAJ`, `M26FoAEACAAJ`, `4z8aMgEACAAJ`, `iG74ngEACAAJ` | 200 (flux) | tous `view_no_pages` (réimpressions Nabu, Scholar's Choice, Primary Source) | inutiles |
| archive.org (titres, auteur, éditeur « Sealy Bryers », sujets, noms de baronnies, texte intégral) | `advancedsearch.php` (9 requêtes) | 200 | 0 exemplaire. Seul « Burtchaell » trouvé : *Knights of England* (1906, avec Shaw) | impasse [FAIT NÉGATIF] |
| Open Library | works `OL12786399W` (1888), `OL24178762W` (réimpressions 2018-22) | 200 | `no_ebook`, `has_fulltext false` ; éditions sans OCLC ni LCCN ni `ocaid` | impasse |
| HathiTrust API Bib | `catalog.hathitrust.org/api/volumes/brief/oclc/10425611.json` (OCLC deviné) | 200 | `{"records":{},"items":[]}` ; aucun identifiant fiable (ni OCLC ni LCCN dans Open Library) | non concluant ; à chercher dans le navigateur |
| Wikisource, Commons, Wikidata (API) | `en.wikisource.org/w/api.php`, `commons.wikimedia.org/w/api.php`, `wikidata.org` | 200 | 0 fichier ni texte ; seulement la notice DNB « Rothe, Robert » qui cite l'article de Burtchaell de 1886 | impasse |
| Library Ireland | `libraryireland.com/Pedigrees2/rothe.php` | 200 | c'est O'Hart 1892, 0 Salinger/St Leger/Archdekin | sans rapport |
| Recherche web (3 requêtes : « Patrick Salinger » 1702, titre complet, bibliothèque de Kilkenny) | | | aucune copie, aucun extrait cité de p. 34-36 ; Kilkenny County Library : rien de numérisé trouvé | impasse |

**Conclusion [FAIT]** : la seule copie en ligne est celle de Google Books, en vue totale. Elle se télécharge d'un clic dans un navigateur normal (le lien est public et signé) ; l'anti-robot ne s'est déclenché que sur cette machine. **Cela règle la ligne « Burtchaell : bloqué » de COUVERTURE et NOTES : ce n'est plus « aucun scan », c'est « scan existant, à ouvrir par Engue ».** Lire : p. 34-36 (chapitre sur Kilkenny où figure « Patrick Salinger, 1702 »), p. 17 et le chapitre Rothe/Archdekin, puis l'index.

Rebond : Burtchaell cite d'ordinaire sa source (acte, procès, Registry of Deeds) : la noter ; vérifier si Meagh, Fontenoy, la conversion y figurent (EXIL §3.8).

## 3. Cible 2 : Simms, *The Williamite Confiscation in Ireland 1690-1703* (1956) et thèse de 1952

| Voie testée | URL | Code HTTP | Résultat |
|---|---|---|---|
| archive.org (titre, auteur, 3 requêtes) | `advancedsearch.php` | 200 | 0 |
| Open Library | works `OL5113064W` : éditions Faber 1956 (`OL6219398M`, OCLC 2036625, LCCN 57003592), Greenwood 1976 (`OL4900649M`, OCLC 2493536, LCCN 76044839, ISBN 0837193060) | 200 | `no_ebook`, pas de `ocaid`, `public_scan_b false` |
| Google Books (flux) | `tigXAQAAMAAJ` (1956), `ok8iAQAAIAAJ` (Greenwood 1976) | 200 | `view_no_pages` : ni aperçu ni extrait |
| HathiTrust API Bib | `.../brief/oclc/2036625.json` | 200 | notice 000195630, exemplaire `mdp.39015056236204` (Michigan), droits `ic`, **« Limited (search-only) »**. Le Greenwood (OCLC 2493536) n'est pas dans Hathi |
| HathiTrust recherche dans le volume | `https://babel.hathitrust.org/cgi/pt/search?q1=Leger&id=mdp.39015056236204` | **403 Cloudflare** | non contourné |
| TARA TCD, thèse 1952 (notice) | `https://www.tara.tcd.ie/handle/2262/77249` | 403 Cloudflare | non contourné |
| TARA, fichier PDF (trouvé par recherche web ; ~69 MB, « Simms TCD THESIS 134 The Williamite.pdf ») | `https://www.tara.tcd.ie/bitstreams/252d526e-d56d-4a24-aea3-e391cb50ec80/download` | 403 (`cf-mitigated: challenge`) | non contourné. [À VÉRIFIER] que le PDF est bien le texte intégral (435 p.) |
| Miroir `edepositireland.ie/handle/2262/77249` | | 403 | impasse |
| CORE (agrégateur) API v3 | `https://api.core.ac.uk/v3/search/works/?q=title:"Williamite forfeitures"` | 200 (1re requête) | notice de la thèse (id CORE 46426000, TCD Dept of History, 1952, directeur Moody) ; `fullText` : « Not available for public API users » ; l'identifiant d'origine `http://www.rian.ie/130798/` est derrière un anti-robot. 2e requête : **429** : arrêt de CORE |
| CORE téléchargement / page | `core.ac.uk/download/pdf/143945048.pdf` | 403 Cloudflare | non contourné |
| Compte rendu | Cambridge, *Irish Historical Studies* (compte rendu du livre de 1956) | non ouvert | sans intérêt pour les noms |

**Conclusion** : 1956 = impasse en ligne (livre en bibliothèque ou achat d'occasion ; Greenwood 1976 en vente). 1952 = voie légitime et gratuite (PDF TARA), mais seulement par navigateur.

## 4. Cible 3 : *Convert Rolls*

- **IMC, éditions numériques gratuites** : liste officielle de décembre 2024, <https://irishmanuscripts.ie/wp-content/uploads/2024/12/Live-Digital-Editions-list-for-web.pdf> (HTTP 200, 3 pages, lue en entier) : **75 titres, ni *Convert Rolls* ni Simms**. [FAIT NÉGATIF]. Titres utiles de la liste, déjà lus ou à lire : *Registry of Deeds abstracts of wills* vol. i-iii ; *Civil Survey* vol. vi (comprend « Kilkenny City and Liberties (part) ») ; *A 'Census' of Ireland circa 1659* (Pender) ; *Knights' fees in counties Wexford, Carlow and Kilkenny* ; *Calendar of Ormond Deeds* i-vi ; *Patentee officers in Ireland 1173-1826*.
- **archive.org** : `convertrollscale0000unse` (*The Convert Rolls : the calendar of the Convert Rolls, 1703-1838*, IMC 2005, 522 vues) : `access-restricted-item = true`, prêt contrôlé. La recherche dans le livre renvoie **403 « livre en prêt seulement »** (3 formes). **Noté seulement, rien emprunté.**
- **Google Books** `AUIk9m80xlQC` (*The Convert Rolls*, 2005) : `view_no_pages`.
- **Index nominatif gratuit, trois portes** (à ouvrir à la main) :
  1. NAI, site généalogique gratuit, sans inscription (annonce du 14 sept. 2016 : <https://www.irishgenealogynews.com/2016/09/national-archives-of-ireland-releases.html>) : <https://genealogy.nationalarchives.ie/> -> **défi Cloudflare (403) depuis cette machine**, non contourné. Fiche d'aide NAI : <https://nationalarchives.ie/collections/genealogy-website/>.
  2. FamilySearch : <https://www.familysearch.org/en/search/collection/3499248> (page de collection lue, HTTP 200 : « 52,060 Records », « 1,295 Images », source « National Archives Ireland », originaux détruits en 1922, calendriers conservés). La recherche exige un compte gratuit.
  3. Findmypast.ie, même collection (<https://www.findmypast.ie/discover/churches-and-religion/courts-and-legal/ireland-catholic-qualification-and-convert-rolls-1701-1845>, 403 ici ; inscription gratuite sans abonnement selon l'annonce de 2016, [À VÉRIFIER] aujourd'hui).
  Ce qu'on y lit d'après l'annonce : nom, profession, date et lieu du serment. **Ce n'est donc pas le texte de la calendar d'O'Byrne** (qui donne en plus témoins et références) : si l'index donne une entrée, la calendar reste à consulter (prêt, ou bibliothèque : NLI, Kilkenny).
- FamilySearch catalogue : <https://familysearch.org/search/catalog/269078> (« Qualification Rolls index 1793-1796, and Convert Rolls 1703-1800 », microfilm) : non ouvert.
- **Statut** : [FAIT] que la collection existe en ligne gratuitement ; [À VÉRIFIER] ce qu'elle dit des St Leger / Sallinger : jamais interrogée.

## 5. Cible 4 : index des testaments

Lus **en entier par texte OCR** (livre complet téléchargé, toutes les formes cherchées avec variantes d'OCR : `St Leger`, `Seintleger`, `Sentleger`, `Sellinger`, `Sallinger`, `Salinger`, `Salenger`, `Sillinger`, `Ledger`, `Lezer`, `Sancto`) :

| Source | Identifiant / URL | Étendue | Résultat |
|---|---|---|---|
| Phillimore & Thrift, *Indexes to Irish Wills* (« five volumes in one », 1909-1920, réimpr. 1970) | <https://archive.org/details/indexestoirishwi0015wpwp> (libre, 1,36 Mo de texte) | **vol. I Ossory, Leighlin, Ferns, Kildare**, et les quatre autres (Cork et Ross, Cashel et Emly, Waterford et Lismore, etc.) | **0 Sallinger / Salinger / Sellinger / Sentleger.** St Leger : `Elinor, Kilkenny` (+ ligne « ,, John, Kilkenny » juste dessous), `Katherine, Templeshannon, co. Wexford`, `Barbara, Cork`, `Chichester, Doneraile`, `Alley, Waterford 1769`. Variantes proches non liées à notre dossier : `Sellenge Andrew`, `Selling John`, `Sellinge George`, tous de Thurles (diocèse de Cashel) : [HYPOTHÈSE] autre famille. Qualité de l'OCR : moyenne (colonnes de dates abîmées), noms lisibles. |
| Vicars, *Index to the Prerogative Wills of Ireland, 1536-1810* (1897) | <https://archive.org/details/indextoprerogati00vica> (libre, 2,1 Mo de texte) | tout | **0 forme Sal(l)inger/Sellinger** (la rubrique `Sale… Salisbury… Salkeld… Sallery` est lisible, sans Sallinger). `St. Leger` : `John, Kilkenny, gent.` ; `Robert, Newtown, co. city Kilkenny, gent.` ; `Mary, alias Butler, widow` ; `Andrew` (Ballyvoholane), `Hayward` (x3), `Jane`, `John` (Cork), `sir John` (baron de l'Échiquier), `Thomas` (Dublin, x2), `sir Warham`, `Warham` (Cork), `William` (Cork, Kilmurry). Dates absentes de l'OCR. |
| **Nouveau** : *Registry of Deeds, Dublin, Abstracts of Wills*, vol. II (1746-85), 472 p. | <https://www.irishmanuscripts.ie/digital/Registry%20Of%20Deeds%20Abstracts%20Of%20Wills%20Vol%20II%201746-85/Registry%20Of%20Deeds%20Abstracts%20Of%20Wills%20Vol%20II%201746-85.pdf> (HTTP 200, 35 Mo, couche de texte) | texte entier + index | 0 Sal(l)inger ; St Leger : testament de **Sir John St Leger, baron de l'Échiquier** (1741/1753, fils John, Arthur, William, Anthony, Barry Mathew ; p. 123 imprimée) ; `Matt. St. Leger, clerk` de Gregory Byrne, marchand de Dublin (témoin, p. 585) ; `St. Leger Gilbert` (prénom), Maryborough. **Aucun St Leger de Kilkenny.** |
| **Nouveau** : id., vol. III (1785-1832), 550 p. | <https://www.irishmanuscripts.ie/digital/Registry%20Of%20Deeds%20Abstracts%20Of%20Wills%20Vol%20III%201785-1832/Registry%20Of%20Deeds%20Abstracts%20Of%20Wills%20Vol%20III%201785-1832.pdf> (HTTP 200, 47 Mo) | texte entier + index | 0 Sal(l)inger ; `Catherine St. Leger`, petite-nièce dans un testament de Dublin (index p. 17 imprimée) ; `St. Leger Aldworth` (prénom), Cork. **Aucun St Leger de Kilkenny.** (Le vol. I, 1708-45, avait été lu par B2.) |

**Ce qui reste hors de portée** : (a) les testaments eux-mêmes (originaux détruits en 1922 ; abstracts de Betham au Genealogical Office : non numérisés en ligne libre trouvés) ; (b) les index manuscrits NAI « Diocesan and Prerogative Wills Indexes, pre-1858 » (collection gratuite du site NAI, annonce de 2016, même défi Cloudflare) : utile seulement pour vérifier les entrées de Vicars/Phillimore sur l'image ; (c) les années : Phillimore et Vicars s'arrêtent à 1800/1810.

**[FAIT]** (OCR de livre complet, lu en entier) : aucune forme Sal(l)inger/Sellinger/Salinger dans Phillimore ni Vicars ; les St Leger de Kilkenny y sont Elinor, John (gent.), Robert (Newtown). Ce [FAIT NÉGATIF] vaut pour les index imprimés, pas pour les testaments.

## 6. API et corpus interrogés (compte)

| API / corpus | Requêtes | Résultat |
|---|---|---|
| archive.org advancedsearch | ~20 | Burtchaell 0 ; Simms 0 ; Convert Rolls 1 (prêt) ; Phillimore 1 ; Vicars 2 |
| archive.org dedans (Convert Rolls) | 3 | 403 (prêt) |
| Open Library works/éditions/recherche | 9 | Burtchaell `no_ebook` ; Simms `no_ebook` ; Convert Rolls 2005 `borrowable` |
| Open Library « search inside » | 4 | bruit (Salinger romancier) ; aucun passage utile ; non retenu |
| Google Books API v1 | 1 | **429**, arrêt |
| Google Books flux Atom | 5 | Burtchaell `gH_UAAAAMAAJ` vue totale ; le reste sans aperçu |
| Google Books PDF | 1 | 302 `google.com/sorry`, arrêt |
| HathiTrust API Bib | 5 | Simms 1956 search-only ; Burtchaell introuvable |
| HathiTrust babel / catalogue | 1 | 403 Cloudflare |
| CORE API v3 | 2 | 1 notice de la thèse ; 2e = 429, arrêt |
| TARA, edepositireland, CORE web, NAI genealogy, rian.ie | 7 | 403 / défi |
| IMC (liste des éditions libres, 2 volumes de testaments) | 3 | 200 |
| FamilySearch (page de collection), Irish Genealogy News, NAI aide | 3 | 200 |
| Wikisource, Commons, Wikidata | 3 | 0 |
| Recherche web | 8 | aucune copie de Burtchaell ni de Simms en texte |

## 7. À ouvrir dans un navigateur (par ordre de rendement)

1. **Burtchaell 1888, vue totale** (Chrome d'Engue, aucune connexion requise) : <https://books.google.com/books?id=gH_UAAAAMAAJ> ; recherche dans le livre : <https://books.google.com/books?id=gH_UAAAAMAAJ&q=Salinger> (puis `&q=Leger`, `&q=Archdekin`). Pour avoir le livre entier : bouton « Télécharger le PDF » (ou menu en haut à droite), ou <https://books.google.com/books/download/Genealogical_Memoirs_of_the_Members_of_P.pdf?id=gH_UAAAAMAAJ&output=pdf>. Lire p. 17, 34-36, chapitre Rothe, index. Relever aussi la source que Burtchaell cite pour « Patrick Salinger ».
2. **Index des *Convert Rolls*** : <https://genealogy.nationalarchives.ie/> (gratuit, sans inscription ; choisir « Catholic Qualification & Convert Rolls ») ; chercher Sallinger, Salinger, St Leger, Sentleger, Archdekin ; et <https://www.familysearch.org/en/search/collection/3499248> (compte gratuit). Relever nom, métier, lieu, date.
3. **Thèse Simms 1952** : <https://www.tara.tcd.ie/items/ab0839c5-6564-4dc8-b1f5-6ed8a90fd7c1> (page ; PDF direct <https://www.tara.tcd.ie/bitstreams/252d526e-d56d-4a24-aea3-e391cb50ec80/download>, ~69 Mo), puis chercher « Leger » dans le PDF (chapitres sur Kilkenny, inquisitions de 1696).
4. **Simms 1956, recherche dans le volume** (HathiTrust, « search-only » : donne les numéros de pages avec le mot, sans le texte) : <https://babel.hathitrust.org/cgi/pt/search?q1=Leger&id=mdp.39015056236204>. Notice : <https://catalog.hathitrust.org/Record/000195630>.
5. **Index NAI des testaments (images)** pour relire Elinor/John/Robert St Leger sur l'image : même site NAI, collection « Diocesan and Prerogative Wills Indexes, pre-1858 ».
6. *Convert Rolls* en livre (prêt contrôlé, **à faire par Engue seulement s'il le souhaite**) : <https://archive.org/details/convertrollscale0000unse>.

## 8. Les trois prochaines fouilles

1. **Burtchaell p. 34-36** (5 minutes dans Chrome) : c'est la seule pièce qui relie le « Patrick Salinger » de 1702 à une source citée.
2. **Index NAI/FamilySearch des Convert Rolls** pour Sallinger/St Leger/Archdekin 1703-1740 : confirme ou infirme la conversion de Patrick.
3. **Simms 1952 (TARA)** : texte intégral des inquisitions et du sort des biens St Leger (Newtown, Fennerstown), à croiser avec Chichester House.

## 9. Corrections à reporter

- COUVERTURE et NOTES-A-REMONTER disaient « Burtchaell : aucun scan ». C'est inexact : scan **en vue totale** sur Google Books (`gH_UAAAAMAAJ`), seul le téléchargement automatique est refusé.
- « Convert Rolls (pas en libre IMC) » : confirmé par la liste IMC de 2024 ; mais l'**index** est gratuit ailleurs (NAI, FamilySearch).
- Le kit (`SOURCES-ET-API.md`) peut recevoir : le flux Atom `www.google.com/books/feeds/volumes/<id>` répond 200 quand l'API v1 est en 429 et indique `viewability` et le lien PDF ; la liste IMC des éditions libres (PDF de 3 pages) ; l'API CORE v3 sans clé (2 requêtes avant 429).
