# F2 : voies d'accès aux sources françaises bloquées (fouilleur, 2026-12-07)

Tests faits depuis le Mac d'Engue (curl -4, User-Agent de navigateur, une requête à la fois, aucun contournement). Au premier 429 ou défi anti-robot, arrêt du site.

## 1. En bref

- **Gallica : impasse prouvée par machine.** Toutes les adresses officielles (SRU, `texteBrut`, ContentSearch, manifeste IIIF, page d'accueil) renvoient 403 « Cloudflare ». La BnF l'a annoncé elle-même : un CAPTCHA sur Gallica depuis le 18 décembre 2025. Seule voie : le Chrome d'Engue (liste § 6).
- **S'est ouvert** : catalogue BnF (SRU), data.bnf.fr (SPARQL), Europeana (API démo), **MDZ / BSB Munich (API IIIF Search, texte plein par livre)**, flux Atom Google Books (métadonnées), site de la bibliothèque numérique de la Défense (notices), archives et manuscrits BnF (catalogue). Rien de neuf sur les St Leger dans ces voies, mais la méthode est posée.
- **Geoffray 1894** : aucun exemplaire hors Gallica et Google Books (`4f1AAAAAYAAJ`, vue intégrale, mais CAPTCHA/429). Le fac-similé 2004 est seulement une notice (Défense). À lire dans le navigateur.
- **Pas-de-Calais** : ancien site fermé le 21 octobre 2026 (faille PHP), nouveau site éditorial en ligne, **archives numérisées toujours en maintenance, aucune date de réouverture annoncée** au 2026-12-07.

## 2. Gallica (BnF) : voies testées

| Voie | URL testée | Réponse | Statut |
|---|---|---|---|
| SRU | `https://gallica.bnf.fr/SRU?operation=searchRetrieve&version=1.2&query=...` | 403, page « Just a moment » Cloudflare | [FAIT] impasse |
| Texte brut | `https://gallica.bnf.fr/ark:/12148/bpt6k104830s.texteBrut` | 403 | [FAIT] impasse |
| ContentSearch | `https://gallica.bnf.fr/services/ContentSearch?ark=bpt6k104830s&query=...` | 403 | [FAIT] impasse |
| IIIF | `https://gallica.bnf.fr/iiif/ark:/12148/bpt6k104830s/manifest.json` | 403 | [FAIT] impasse |
| Accueil | `https://gallica.bnf.fr/` | 403 | [FAIT] impasse |
| Annonce BnF | [bnf.fr/fr/actualites/un-captcha-pour-gallica](https://www.bnf.fr/fr/actualites/un-captcha-pour-gallica) | « un CAPTCHA est mis en place à compter du 18 décembre 2025 » | [FAIT] cause officielle |
| Wayback Machine | CDX `gallica.bnf.fr/ark:/12148/bpt6k104830s*` | 2014-2016 : pages de visionneuse (`f102.image.r=.langFR`, 200) sans le texte ; aucune capture de `texteBrut` | [FAIT] inutile (lu : 78 Ko de HTML, aucune ligne du livre) |
| Catalogue BnF (SRU) | `https://catalogue.bnf.fr/api/SRU?version=1.2&operation=searchRetrieve&query=...` | **200**, XML Unimarc, donne les arks (Geoffray : `bpt6k104830s`) | [FAIT] marche, notices seulement |
| data.bnf.fr | `https://data.bnf.fr/sparql?query=...&format=application/json` | **200** (Gailly de Taurines = `cb12531068s`) | [FAIT] marche, notices seulement |
| archivesetmanuscrits.bnf.fr | `.../ark:/12148/cc54515g/cd0e1155` | **200** | [FAIT] marche (catalogue des manuscrits, pas les images) |
| Europeana (clé `api2demo`) | `https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=...` | **200** ; « Saint-Léger » + irlandais, St Leger + Fontenoy, Saint-Léger + Roth, Dillon : 0 ; « preuves de noblesse » + « écoles militaires » : 1 notice BnF (`btv1b9000980f`, lettres sur les sous-lieutenants et élèves des Écoles militaires) ; Sellinger : 44, tous allemands/autrichiens sans rapport | [FAIT] marche, renvoie vers Gallica (bloqué) |

Piste notée par le catalogue (Catalogue général des manuscrits français, *Anciens petits fonds*, t. V, [archive.org](https://archive.org/details/cataloguegnrald05manugoog), p. 490 et p. 1324) : les procès-verbaux d'Hozier de Sérigny pour l'École royale militaire sont au **Cabinet des titres, Fr. 32060-32099** (1753-1790, un volume par période, table alphabétique en tête) et **Fr. nouv. acq. 33164** (« Preuves de noblesse des élèves des Écoles royales militaires », **1779-1787**, parchemin, table alphabétique, blasons). **[HYPOTHÈSE]** le volume de Louis-Justin (nommé le 31 décembre 1780) est dans l'un de ces deux ensembles, probablement 33164 ; la cote est à demander dans le catalogue BnF Archives et manuscrits (accessible) puis à ouvrir sur Gallica si numérisée. Autre cote voisine : Fr. nouv. acq. 33141, « Armes de familles d'Angleterre, d'Irlande, d'Écosse et de Hollande » (XVIIe-XVIIIe, blasons peints) **[À VÉRIFIER : contenu]**.

## 3. Livre par livre

| Livre | Voie qui marche | Ce qui s'y lit | Statut |
|---|---|---|---|
| **Geoffray 1894** (Gallica `bpt6k104830s`) | Aucune hors navigateur. Google Books `4f1AAAAAYAAJ` (vue intégrale ; flux Atom 200 ; page du livre = « Sorry » CAPTCHA ; lien PDF du flux = 429). Fac-similé 2004 : notice seule sur la [bibliothèque numérique de la Défense](https://bibliotheques-numeriques.defense.gouv.fr/document/2d83c086-ca65-4952-82db-5ce0d5b5efaf) (« 1 vol. (XI-186 p.) », livre papier). archive.org : titre, auteur, phrases : 0. HathiTrust API : rien à l'ISBN. Commons : 0. | Rien | [FAIT] impasse machine ; **[À VÉRIFIER] à lire dans le navigateur** |
| **La Roque et Barthélemy 1867** (« Catalogue des preuves de noblesse reçues par d'Hozier pour les écoles militaires, 1753-1789 », [archive.org](https://archive.org/details/cataloguedespreu00laro), libre) | archive.org | **Relu sur l'image** (p. 24, vue 29) : « Saint-Léger (Saint-Omer), 1787. » Seule entrée Saint-Léger ; aucune autre graphie (Leger, Liger, Sellinger : 0 dans l'OCR de 47 000 caractères). Le catalogue marque l'origine des Irlandais : « Devereux (d'Irlande, diocèse de Ferns), 1780 » ; l'entrée Saint-Léger ne dit pas « d'Irlande ». | [FAIT]. Niveau : intégral. Rebond : 1787 = plutôt Maurice (né 1774, treize ans) ; **Louis-Justin (nommé 1780) n'est pas dans ce catalogue** : [HYPOTHÈSE] sa nomination du 31 décembre 1780 a eu lieu avant l'arrêt de 1783, donc sans « preuves reçues » au sens de La Roque ; Geoffray (liste des admis par année) tranchera. |
| **La Chenaye-Desbois** | 2e éd. sur **MDZ** : vol. 12 = `bsb10358429` (vol. n = `bsb1035841(7+n)`, vérifié pour 2, 5, 8, 12) ; API : `https://api.digitale-sammlungen.de/iiif/services/search/v1/bsb10358429?q=Irlande` (200, 12 occurrences, mots localisés par canevas) ; image : `https://api.digitale-sammlungen.de/iiif/image/v2/bsb10358429_00266/full/1400,/0/default.jpg`. Aussi archive.org (3e éd. 1863, `dictionnairedela14aube` à `...18aube`, texte). | Vol. 12 p. 254 (vue 266), **relu sur l'image** : « Jean [de la Zouche], marié à Catherine de Saint-Leger, dont vinrent : Jean, Daniel, Dudley, et Marguerite de la Zouche » : c'est la famille anglaise des La Zouche, sans rapport avec les Irlandais. Les « Saint-Léger » du vol. 12 (vue 663, p. 659) sont les Tonduti, seigneurs de Saint-Léger (Avignon). | [FAIT] ; aucune famille Saint-Léger irlandaise. Niveau : nom (occurrences « Léger » du vol. 12 listées, 2 relues). Non lu : le volume « S » de la 3e éd. entre les mains de la recherche antérieure (EXIL.md : rien). |
| **Chaix d'Est-Ange** | archive.org (déjà balayé, EXIL §3.5) | rien de neuf | [À VÉRIFIER] non refait |
| **Lart, *Jacobite Extracts*** | archive.org (déjà balayé, rapport D) | idem | non refait |
| **O'Hart** | archive.org (déjà balayé, rapport B2) | idem | non refait |
| ***États militaires*** 1758-1793 | archive.org (EXIL §3.5 : Louis-Justin dans l'*État militaire de 1793*, p. 316) ; MDZ : recherche web sans exemplaire repéré | voir EXIL.md | non refait |
| **Gailly de Taurines 1904** | Le titre exact est « *Fontenoy (11 mai 1745), liste, par régiment, des officiers tués ou blessés, tirée des archives de la Guerre* », Paris, Picard, in-16, 45 p. (Annuaire-Bulletin de la Société de l'histoire de France, `annuairebulleti17frangoog`, notices 150 et 230 ; notice de la Défense [b34754c1...](https://bibliotheques-numeriques.defense.gouv.fr/document/b34754c1-ca0a-4483-abde-b88e198faecd)). Notice sans scan : archive.org (titre, auteur, `partout`) 0 ; la *Revue de la Société des études historiques* 1904 (`revuedelasocietehist70`, libre) n'en donne que l'annonce ; Google Books `-7A6QwAACAAJ` : pas d'aperçu. Catalogue BnF : aucune version Gallica. | Rien | [FAIT] impasse ; la liste qui compte (régiment de Roth à Fontenoy : capitaines Windham, St. Leger, Grace, Christian tués, O'Callaghan, rapport B2) reste sans second témoin français. À demander : bibliothèque de l'École militaire / SHD, ou HathiTrust (voir § 6). |
| **Presse ancienne** | RetroNews (payant, accueil 200) | non lu | [FAIT] noté seulement |

## 4. Les copies ailleurs : état

- **MDZ / BSB** : le site de recherche est derrière un écran de preuve de travail (« Making sure you're not a bot », Anubis) : **non contourné**. En revanche l'API IIIF Search et l'API image sont publiques et répondent ; il faut connaître l'identifiant `bsb…` du livre (le trouver par une recherche web limitée à `digitale-sammlungen.de`, ou par la page de détails). Le SRU du BVB (`bvbr.bib-bvb.de:5661`) renvoie vide.
- **Google Books** : flux Atom `https://www.google.com/books/feeds/volumes?q=...` (200, 3 697 résultats pour Geoffray) ; API `googleapis.com/books/v1` : 429 « quota par jour » ; pages et PDF : CAPTCHA / 429. Arrêt.
- **HathiTrust** : API Bib (200) ne connaît pas l'ISBN de Geoffray ; recherche plein texte : navigateur.
- **e-rara** : ne répond pas (000). **Internet Culturale** : accueil seul.
- **Geneanet** (`geneanet.org`, `/registres/view/...`) : 403 Cloudflare. **FamilySearch** (`familysearch.org/en/search/collection/4469407`) : refus Incapsula depuis cette machine ; fonctionne dans le navigateur d'Engue (EXIL §3.1). **Geneabank** : accueil 200, recherche à compte.

## 5. Registres du Pas-de-Calais

**[FAIT] Cause et état** (lus le 2026-12-07) :
- [Revue française de Généalogie, 30.11.2026](https://www.rfgenealogie.com/node/66954) : « La découverte d'une faille de sécurité mondiale liée au langage PHP a précipité la fermeture de l'ancien site, le 21 octobre 2026 » ; le nouveau site est en ligne, mais la consultation des documents numérisés « nécessite encore des interventions techniques portant notamment sur la sécurité avant sa réouverture, dont la date n'est pas encore annoncée ».
- [Archives 62, « Un nouveau site internet pour les Archives »](https://archivespasdecalais.fr/un-nouveau-site-internet-pour-les-archives) : l'interface « Archives en ligne » (`archivesenligne.pasdecalais.fr`) n'est « pas encore opérationnelle » ; « les agents ... restent également à votre disposition pour délivrer les copies de documents clairement identifiés (typologie, lieu et date) dans la mesure de leurs moyens techniques actuels - pour les recherches ne pouvant être différées. » Contact : archives62 [at] pasdecalais [point] fr (adresse du service, publiée par lui).
- Test direct : `https://archivesenligne.pasdecalais.fr/` → **503 « Maintenance en cours »** ; `archives.pasdecalais.fr` ne se résout plus (DNS vide).
- **Date de réouverture : aucune.** (Un résumé de recherche web citait « fin novembre » : c'était la date du nouveau site, pas des archives numérisées.) Le compte Facebook « Archives départementales du Pas-de-Calais » est l'endroit où les AD62 annoncent les avancées : non lisible sans connexion, à regarder à la main.

**Quels actes sont visés** (EXIL §3.1, index FamilySearch, tous à vérifier sur l'acte) : Saint-Omer, mariage du 12 novembre 1771 (paroisse Sainte-Marguerite selon un arbre Geneanet) ; sépulture d'Antoine « de Leger », 16 mai 1747 ; baptêmes de Louis-Justin (Sainte-Aldegonde, 6-7 août 1772) et de Maurice (6 avril 1774) ; sépultures de Bregitte Christine (24 octobre 1769) et de Marie Louise Dubois (29 mars 1774) ; Arras, baptême de Richard Magloire (2 mai 1726). Le mariage de Mathieu (4 mai 1723) et le baptême de Jean-Bertin (1724) restent introuvables (Lille, Nord : autre dépôt).

**Copies de secours** :
| Voie | État | Statut |
|---|---|---|
| FamilySearch, collection « France, Pas-de-Calais, registres paroissiaux et d'état civil, 1553-1902 » (n° 4469407) | index lu par Engue ; images des actes non affichées sur les fiches ; page de collection bloquée pour la machine | [À VÉRIFIER] : dans Chrome, ouvrir la collection, bouton « Parcourir les images » (Saint-Omer) ; le catalogue FamilySearch (« Catalogue », lieu : Pas-de-Calais, Saint-Omer) dira si des films existent |
| Geneanet (registres et relevés collaboratifs, Pas-de-Calais) | 403 Cloudflare | à ouvrir à la main (§ 6) |
| Archives départementales du Nord | `archivesdepartementales.lenord.fr` répond 200 (hCaptcha sur formulaire) | utile pour Lille/Condé, pas pour Saint-Omer ni Arras |
| Cercle généalogique, GenNPdC, Geneabank | aucune page de relevés Saint-Omer 1700-1775 trouvée ; Geneabank sur compte | [HYPOTHÈSE] faible rendement |
| Archives de Saint-Omer / bibliothèque d'agglomération | non testé : la ville peut conserver des doubles | à demander par écrit |
| Demande de copies aux AD62 | seule voie sûre pendant la maintenance : indiquer paroisse, nature et date de chaque acte | à envoyer par Engue |

## 6. À ouvrir dans un navigateur (Chrome d'Engue)

1. Geoffray, Gallica : <https://gallica.bnf.fr/ark:/12148/bpt6k104830s> (coche anti-robot, puis loupe « rechercher dans le document » : Saint-Léger, Saint-Leger ; alphabétique, la lettre S est vers les 3/4 du livre) ; texte : <https://gallica.bnf.fr/ark:/12148/bpt6k104830s.texteBrut>.
2. Geoffray, Google Books : <https://books.google.com/books?id=4f1AAAAAYAAJ&q=Saint-L%C3%A9ger> (vue intégrale, recherche dans le livre) ; PDF : bouton de téléchargement de la page.
3. Procès-verbaux d'Hozier : catalogue BnF Archives et manuscrits, rechercher « Nouveau d'Hozier » / « Nouvelles acquisitions françaises 33164 » ; puis <https://gallica.bnf.fr/services/engine/search/sru?operation=searchRetrieve&query=(gallica all "preuves de la noblesse des élèves de l'École royale militaire")> dans le navigateur.
4. Gailly de Taurines : HathiTrust, <https://babel.hathitrust.org/cgi/ls?q1=%22Saint-L%C3%A9ger%22+Fontenoy&a=srchls&anyall1=phrase&lmt=ft> ; à défaut, Gallica recherche « Gailly de Taurines Fontenoy ».
5. FamilySearch (Pas-de-Calais) : <https://www.familysearch.org/en/search/collection/4469407> puis « Parcourir les images » ; recherche sur « Leger » / « Saint Leger », Saint-Omer 1747, 1771, 1772, 1774.
6. Geneanet relevés Pas-de-Calais : <https://fr.geneawiki.com/wiki/Au-del%C3%A0_de_l%27%C3%A9tat_civil_-_62> (page de liens vers « tous les registres et relevés en ligne sur Geneanet pour le Pas-de-Calais »).
7. État de la réouverture AD62 : <https://archivespasdecalais.fr/un-nouveau-site-internet-pour-les-archives> (à relire chaque semaine) et la page Facebook des Archives départementales du Pas-de-Calais.
8. Presse (payant, noter seulement) : <https://www.retronews.fr/> : « Saint-Léger » irlandais 1695-1790.

## 7. Lu sans résultat / APIs sondées

Sondés : Gallica SRU, texteBrut, ContentSearch, IIIF (4 × 403) ; catalogue BnF SRU (3) ; data.bnf.fr SPARQL (2) ; Europeana (7 requêtes) ; MDZ IIIF (manifeste + recherche, 14 requêtes) ; flux Google Books (3) ; googleapis (429 : arrêt) ; HathiTrust Bib (2, vides) ; Commons (1, 0) ; archive.org (≈ 25 requêtes : Geoffray, Gailly, La Chenaye, La Roque, revue 1904) ; Wayback CDX (3) ; archivespasdecalais.fr (6 pages) ; archivesenligne (3 × 503) ; web (7 recherches). Formes cherchées : Saint-Léger, Saint-Leger, Léger, Sellinger, St Leger, Irlande, Irlandais.

## 8. Les trois prochaines fouilles

1. **Geoffray dans Gallica ou Google Books** (§ 6, 1-2) : une page, et la réponse sur l'année d'admission de Louis-Justin et la référence du procès-verbal.
2. **Fr. nouv. acq. 33164 et Fr. 32060-32099** : l'acte de preuves lui-même, avec la table alphabétique ; demander la cote exacte du volume 1780-1781 dans le catalogue BnF (accessible).
3. **Copies AD62 par écrit** des actes de Saint-Omer 1747, 1771, 1772 (et Arras 1726) : la réouverture n'a pas de date.
