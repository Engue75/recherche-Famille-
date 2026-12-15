<!--
Gabarit d'une entrée (la plus récente en bas, sous le titre de son jour) :

## AAAA-MM-JJ

### Titre court de la découverte ou du changement

Découverte · Fichiers : HISTOIRE.md §x.y

- [FAIT] Ce qui a été vu, avec la source en lien.
- [À VÉRIFIER] / [HYPOTHÈSE] selon le cas.

> [!NOTE]
> La remarque : limite, point d'attention, piste suivante.

Types possibles, séparés par une virgule : Découverte, Correction, Mise à jour, Nouveau document, Carte, Dossier, Piste.
Après modification : ./journal.sh (page web + PDF + copie sur le Bureau).
-->

# Journal chronologique St Leger

Recherche sur Grove / Tullaghanbrogue (Co. Kilkenny, Irlande) et les St Leger. Chaque découverte, correction ou nouveau document y est consigné à sa date, du plus ancien au plus récent.

Statuts : [FAIT] vu dans la source · [À VÉRIFIER] plausible, non confirmé · [HYPOTHÈSE] déduction sans source. Le cadre doré sous chaque entrée est la remarque : une limite, un point d'attention ou la piste suivante.

## 2026-09-28

### Le point envoyé est un monument protégé

Découverte · Fichiers : CADRE_LEGAL.md

- [FAIT] Le point envoyé par le père d'Engue (52.600940, -7.328378) tombe sur le site à douves SMR KK023-031004, townland de Grove, paroisse de Tullaghanbrogue, baronnie de Shillelogher.
- [FAIT] C'est le village médiéval déserté de Tullaghanbrogue, inscrit au registre des monuments (RMP) du comté de Kilkenny en 1996 (KK023-030, -031, -032).
- [FAIT] Lois de 1987 et 1994 lues sur [irishstatutebook.ie](https://www.irishstatutebook.ie/eli/1987/act/17/enacted/en/html) : sur un monument inscrit, posséder un détecteur est un délit ; partout ailleurs, chercher des objets archéologiques demande un consentement ministériel.

> [!NOTE]
> Conséquence pour tout le dossier : recherche historique et généalogique uniquement, sans cible ni conseil de prospection.

### L'histoire du manoir et les noms de lieux

Découverte · Fichiers : HISTOIRE.md, TOPONYMIE.md, data/toponymes.geojson

- [FAIT] Manoir anglo-normand fondé par William de St Leger : chartes de St Thomas's Abbey, 1202-1230.
- [FAIT] Les St Leger le tiennent jusqu'à la confiscation de 1653. Inquisitions de 1607 et 1626-7 lues dans le texte latin.
- [FAIT] En 1666, les terres sont concédées à Joseph Cuffe : c'est l'origine du domaine Desart.
- 50 noms de lieux relevés (logainm.ie, Carrigan).

> [!NOTE]
> Source principale : Carrigan, *History and Antiquities of the Diocese of Ossory* (1905), vol. 3, relu dans le [texte intégral](https://archive.org/download/historyantiquiti0003revw/historyantiquiti0003revw_djvu.txt). Une date corrigée au passage : la charte de la grange cistercienne est de 1221-1229 (confirmée en 1252).

### 43 sources inventoriées

Nouveau document · Fichiers : SOURCES.md

- 43 sources en 9 catégories (archéologie, cartes anciennes, archives, folklore…), avec l'adresse, l'accès testé et la licence.
- [FAIT] Le RMP de Kilkenny de 1996 prouve l'inscription du complexe de Grove.

> [!NOTE]
> Aucun relevé LiDAR ouvert ne couvre le point (9 index du Geological Survey vérifiés). Plusieurs sites bloquent les requêtes automatiques : ils sont à ouvrir dans un navigateur ordinaire.

### Les monuments autour de Grove

Découverte · Fichiers : SITES.md, data/monuments.geojson

- [FAIT] Le complexe de Grove compte 10 fiches au registre archéologique (SMR) : motte, site à douves, enceinte, village déserté, église, et la tombe d'un St Leger, seigneur de Tullaghanbrogue (Oliver, dans la lecture de Carrigan), mort le 5 septembre 1597, et d'Ellen Comerford, sa femme.
- 134 monuments dans un rayon de 5 km et 5 bâtiments à l'inventaire du patrimoine bâti (NIAH).
- Folklore recueilli en 1937-1938 dans 3 écoles (dúchas.ie).

> [!NOTE]
> Les récits de trésor du folklore sont gardés comme des motifs de conte, sans aucune localisation.

### Les deux châteaux St Leger et la dépossession

Découverte, Correction · Fichiers : HISTOIRE.md §4.6

Relu dans Carrigan 1905, vol. 3, p. 386-389 :

- [FAIT] En 1607, Edmund St Leger tient deux châteaux : Tullaghanbroge et Lyslonyn, l'actuel Desart.
- [FAIT] 1653 : confiscation sur George et Patrick St Leger, « Irish Papists ». 1654 : ils sont condamnés à la transplantation au Connaught.
- [FAIT] 20 avril 1691 : Geoffry St Leger « of Dizart » et Patrick St Leger « of Tullaghene » sont mis hors-la-loi comme jacobites.
- [FAIT] Carrigan note qu'en irlandais le nom se prononce « Sallinger ».

> [!NOTE]
> Section écrite après l'échange avec la famille. Elle ne prouve pas de lien entre la famille d'Engue et ces St Leger. Correction : Desart Court a brûlé en février 1923 (IRA), et non en 1928.

### Une synthèse à partager et une carte interactive

Nouveau document, Carte · Fichiers : SYNTHESE.md, Grove-Tullaghanbrogue-St-Leger.pdf, plan-grove.svg, carte.html, README.md

- Synthèse de 6 pages A4, avec un plan du site à l'échelle.
- Carte satellite : 134 monuments en 6 catégories, 75 zones de protection, 50 noms de lieux, 20 bâtiments NIAH, une fiche par point avec le lien vers la fiche officielle.
- Un index du dossier (README).

> [!NOTE]
> La carte ne permet ni d'ajouter des points ni d'exporter un tracé GPS, à dessein.

## 2026-09-29

### Le dossier devient un projet à part, la carte passe en ligne

Dossier, Carte · Fichiers : deploy.sh, CLAUDE.md, llms.txt

- Le dossier quitte le projet de l'application de détection pour un dépôt privé à lui.
- La carte est publiée : <https://carte-grove-production.up.railway.app>

> [!NOTE]
> Plus rien en commun avec l'application de détection : ni code, ni données, ni mise en ligne.

### Down Survey : les terres des St Leger en 1641 et leur nouveau maître

Découverte, Correction · Fichiers : HISTOIRE.md §5.1, SOURCES.md, TOPONYMIE.md, SYNTHESE.md

Lu sur [downsurvey.ie](https://www.downsurvey.ie/) (carte de la baronnie de Shillelogher, [registre des terres, page 407](https://www.downsurvey.ie/down-survey-of-ireland-data-prep/data/output/bsd/images/full/QRO_1_1_3_12_Page407.jpg)) et dans le recensement de 1659 (Pender, Irish Manuscripts Commission) :

- [FAIT] George St Leger, « Irish papist » : Tullaghane, 876 acres, et Lislonen, 520 acres, données à Joseph Cuffe. Les chiffres de Carrigan se retrouvent à l'acre près.
- [FAIT] Patrick St Leger : Petennytewke (Derrin), même sort.
- [FAIT] La carte de la baronnie est datée de 1657 par son cartouche (« By Lt Draper Admeasured 1657 »), et non de 1655-6.
- [FAIT] En 1659, Tulleghane compte 86 habitants et aucun notable nommé. Un « George St Leger gent » vit à Killfane, dans la baronnie de Gowran.

> [!NOTE]
> [À VÉRIFIER] Le George de Killfane est-il celui de Tullaghanbrogue ? Piège repéré : le champ « 1670 » de la base du site est faux pour Grove (il répète les St Leger). Toujours ouvrir l'image du registre.

### Les cartes anciennes : des liens plutôt qu'une superposition

Carte · Fichiers : carte.html

- Liens vers la carte de l'Ordnance Survey de 1839, la carte du Down Survey de 1657 et la carte officielle des monuments, centrés sur Grove.

> [!NOTE]
> La National Library of Scotland exige un accord écrit avant de superposer sa carte de 1839 sur un site public ; la version officielle irlandaise est payante. Si on veut la superposition, il faut d'abord écrire à la NLS.

### Le nom après 1691 : plus personne à Grove, des porteurs autour d'Inistioge

Découverte, Correction · Fichiers : HISTOIRE.md §4.6, §6.2 bis, §6.3, §6.3 ter, SOURCES.md, SYNTHESE.md, pdf.sh

- [FAIT] Aucun St Leger, St Ledger ni Sallinger à Grove ni dans la paroisse : registres de la dîme (années 1820-1830), [Griffith's](https://www.failteromhat.com/griffiths/kilkenny/tullaghanbrogue.php) (vers 1850), [recensements de 1901 et 1911](https://nationalarchives.ie/collections/search-the-census/).
- [FAIT] Le nom vit dans le sud-est du comté, autour d'Inistioge, à une vingtaine de kilomètres : « Salinger » en 1829, « St. Ledger » vers 1850, puis 8 « St Leger » et 31 « St Ledger » en 1901-1911.
- [FAIT] Grove : 21 lignes chez Griffith's (et non 18 comme écrit la veille), 6 habitants en 1901, 11 en 1911.
- La synthèse et son PDF sont mis à jour.

> [!NOTE]
> [HYPOTHÈSE] « Salinger » en 1829, là où on lit « St. Ledger » vingt ans plus tard, illustre la prononciation notée par Carrigan. [À VÉRIFIER] Aucun lien établi entre ces familles d'Inistioge et les St Leger de Tullaghanbrogue. Archive.org a bloqué nos requêtes ce jour-là : les registres de la dîme d'Inistioge restent à finir.

## 2026-09-30

### Le rapport « De Cromwell à la France (1597-1746) »

Nouveau document · Fichiers : hors dépôt, sur le Bureau : RECHERCHE ST LEGER / 1 - Les St Leger de Tullaghanbrogue (rapport).pdf

Rapport de 22 pages en réponse au message de Jean-Christophe de Saint Leger, complété le soir même avec ses corrections. Ce qu'il avance :

- La famille ne quitte pas la région après Cromwell : en 1665, Patrick et George St Leger habitent la ville de Kilkenny.
- 1689 : les Cuffe sont évincés ; trois St Leger servent dans l'armée de Jacques II. En 1691, ils sont mis hors-la-loi.
- Le rapport classe comme fait qu'un capitaine St Leger du régiment de Rothe est tué à Fontenoy le 11 mai 1745 (O'Callaghan, 1870, p. 365). Selon la famille, c'est Richard, neveu de John.
- Selon la famille : vers 1695, Antoine (11 ans) et Mathieu, fils de John, arrivent en France et servent dans les Brigades irlandaises ; Mathieu meurt à Culloden en 1746. La lignée se poursuit par Jean-Bertin, né à Lille en 1724, puis à Paris.

> [!NOTE]
> Ce rapport n'est pas dans le dépôt. La partie France (Antoine, Mathieu, Fontenoy) est reprise et sourcée le 4 octobre dans le dossier de l'exil ; le reste (1665 à Kilkenny, éviction des Cuffe en 1689, les trois St Leger de l'armée de Jacques II) n'est pas encore recoupé ici. Deux écarts avec le dossier : il date la carte du Down Survey de 1655 (le cartouche dit 1657) et cite un LiDAR 1 m du Geological Survey, alors qu'aucun LiDAR ouvert n'avait été trouvé sur le point le 28 septembre. À reprendre source par source.

## 2026-10-01

### Le domaine St Leger de 1607 dessiné sur la carte

Découverte, Carte · Fichiers : HISTOIRE.md §4.7, data/domaine-1607.geojson, sources/bornage-1607-traduction.md, carte.html

Point de départ : la traduction française du bornage de l'inquisition de Thomastown (1607), tapuscrit familial envoyé par le père d'Engue. Méthode : trouver l'ensemble de townlands actuels dont les voisins et les points de jonction sont ceux du texte. Trois passes dans la journée :

1. Premier tracé : 17 townlands.
2. Le sud-ouest calé sur le texte anglais de Carrigan : Foxcover et Greatoak entrent ; trois points de jonction du texte (Kilbehe, Cowlishill, le Pallagh) se retrouvent sur les limites actuelles.
3. Recoupement avec la carte de 1839 et les paroisses civiles : Muck, dans une autre baronnie, sort du domaine.

- Résultat : 19 townlands, 1 375 ha.
- [FAIT] Tous sont dans la baronnie de Shillelogher : paroisse de Tullaghanbrogue (947 ha, soit Tullaghane et Lislonen) et paroisse de Killaloe (429 ha, soit Derrin), exactement comme au Down Survey.
- [FAIT] Le gué où commence le bornage, « le Maddeduffe », est l'actuel Black Stick Bridge, à 8 m de la limite est.

> [!NOTE]
> [HYPOTHÈSE] Le tracé reste une reconstitution. Il dépasse le Down Survey (1 375 ha contre 1 206), surtout côté Killaloe (429 ha contre 291) : Greatwood et Deerpark (129 ha, bois et parc de Desart) en faisaient-ils partie ? Aucun lieu-dit du bornage (Tobernedoihy, Pallagh…) n'est écrit sur la carte de 1839.

### La synthèse s'enrichit du domaine de 1607

Mise à jour · Fichiers : SYNTHESE.md, domaine-1607.jpg, Grove-Tullaghanbrogue-St-Leger.pdf

- Nouvelle section sur le domaine de 1607, avec la carte du tracé.

> [!NOTE]
> C'est ce PDF qui est rangé en n° 2 dans le dossier du Bureau.

### Le blason de la famille en couverture

Nouveau document · Fichiers : blason.jpg, blason.svg, pdf.sh, README.md, carte.html ; sur le Bureau : Blason - propositions

- Armes « d'azur fretté d'argent, au chef d'or », dessinées en plusieurs versions ; retenue : la gravure rehaussée aux couleurs d'époque.
- Placées en couverture du PDF, en tête de l'index du dossier et dans l'en-tête de la carte.

> [!NOTE]
> Le lien entre la famille d'Engue et les St Leger de Tullaghanbrogue repose sur la tradition et les papiers de famille (livre des oncles : branche de John, fils Antoine et Mathieu en France vers 1695). Aucune archive publique consultée ne le prouve encore. Piste : le Service historique de la Défense, à Vincennes.

### La carte sans internet, et le dossier du Bureau

Carte, Dossier · Fichiers : hors-ligne/, data/osm-fond.json ; sur le Bureau : RECHERCHE ST LEGER

- Carte hors ligne en un seul fichier, avec un fond OpenStreetMap intégré (routes, chemins, haies, bâtiments, eau, bois) : elle s'ouvre sans connexion.
- Dossier « RECHERCHE ST LEGER » sur le Bureau : 1, le rapport ; 2, la synthèse ; 3, la carte interactive ; 4, la carte hors ligne ; le raccourci vers la carte en ligne ; les propositions de blason.

> [!NOTE]
> Pas de vue satellite hors ligne : les conditions d'Esri l'interdisent.

## 2026-10-02

### Une note de la « Bible » familiale : la mission de 1713

Piste · Fichiers : EXIL.md

- Note du père d'Engue citant la page 340 de la « Bible » familiale : en 1713, Torcy, ministre de Louis XIV, confie une mission à « Laurent (Lawrence) », capitaine au régiment de Sheldon.
- Deux recherches lancées en parallèle : sources françaises, puis sources irlandaises et jacobites.

> [!NOTE]
> La note datait la lettre de juin et envoyait l'agent en Angleterre : les deux points sont corrigés le 4 octobre, à la lecture des lettres elles-mêmes.

## 2026-10-04

### La mission « Sellinger » à Hanovre (1713) et la branche française

Découverte, Correction, Nouveau document · Fichiers : EXIL.md, mission-sellinger/, HISTOIRE.md §4.6, SOURCES.md §6.7, README.md

Lu dans le *Calendar of the Stuart Papers* (vol. I et VI), chaque citation relue sur l'image de la page :

- [FAIT] 24 juillet 1713, Berwick à Jacques III : « I believe M. Tallon will employ M. Sellinger (St. Leger) in Mr. Horne's (Elector of Hanover's) country ». Torcy envoie un St Leger chez l'Électeur de Hanovre ([page 270-271](https://archive.org/details/calendarofstuart01grea/page/n379/mode/2up)).
- [FAIT] 31 août 1713 : départ prévu sous quatre ou cinq jours, équipé par Torcy. Après septembre 1713, plus aucune lettre n'en parle.
- [FAIT] Dans la clé du chiffre de Jacques III, « Selinger » a son propre numéro : S 1.
- [FAIT] 28 mars 1714 : la conversion exigée de Jacques III bloque sa restauration. La reine Anne meurt le 1er août 1714 et l'Électeur de Hanovre devient le roi George Ier.
- [À VÉRIFIER] Laurent de Saint-Leger (1659-1737), d'après les papiers de famille et la généalogie Pattou : cavalerie de Tyrconnell, Brigade irlandaise, blessé à Ramillies en 1706, chevalier de Saint-Louis en 1729.
- [FAIT] En 1905, Carrigan (p. 203) publie le pedigree remis par un Jean Maurice de St Leger, de Paris : il fait naître Mathieu à Kilkenny en 1695 et son fils à Lille en 1724, et se rattache aux St Leger de Ballyfinnan. Carrigan en doute et penche pour la branche de la ville de Kilkenny.
- Une page illustrée de la mission (lettres, portraits, chiffre, carte) : dans le dossier et sur [claude.ai](https://claude.ai/artifact/LU1gnDg8MtCvECm5n5q6h1).

> [!NOTE]
> [HYPOTHÈSE] Laurent est-il « M. Sellinger » ? Très cohérent, pas prouvé : aucune lettre ne donne son prénom, son grade ni son régiment. Piège : dans ces lettres, « Laurence » est un nom de code de l'Électeur, pas le prénom de Laurent. [À VÉRIFIER] Le rattachement à Tullaghanbrogue porté par la tradition reste à concilier avec Ballyfinnan (1905) et la branche de Kilkenny (Carrigan). Prochaine étape : les papiers de Laurent pour 1712-1715, puis son acte de sépulture à Mézières (1737) et le SHD.

### Ouverture du journal chronologique

Dossier · Fichiers : Journal Chronologique St Leger/, journal.sh, .githooks/pre-commit

- Chaque découverte, correction, nouveau document ou changement de la carte est désormais consigné ici, daté, avec sa remarque.
- Le journal existe en page web et en PDF ; une copie part dans le dossier du Bureau à chaque mise à jour.

> [!NOTE]
> Les entrées précédentes ont été reconstituées le 4 octobre, à partir de l'historique des modifications du dossier, du rapport du 30 septembre et du dossier de l'exil. À partir d'ici, chaque entrée est écrite le jour même.

### Les états de service de la famille, et deux rôles de 1689 qui les recoupent

Nouveau document, Découverte, Correction · Fichiers : EXIL.md §2.1, §2.3, §3.0, §3.2-3.4, §5 ; sources/etats-de-service-famille.md

- [À VÉRIFIER] Document familial « St Leger : Brigades Irlandaises et Legion Irlandaise », envoyé par le père d'Engue : états de service de Laurent, des deux John, de Richard, d'Antoine, de Mathieu, de Jean-Bertin, de ses frères et de son fils Louis-Justin, et de la branche de Mayo dans la Légion irlandaise.
- [FAIT] Rôle de 1689 de la cavalerie de Tyrconnell : un « St. Leger » maréchal des logis, sous le lieutenant-colonel Sheldon. Rôle du régiment de Richard Butler : un lieutenant « St. Leger » dans la compagnie du capitaine Archer (*Jacobite army in Ireland, 1689*, p. 241 et 204 ; D'Alton, vol. II). La famille y place Laurent et John.
- [FAIT] Carrigan (vol. 3, p. 46) cite deux Anthony St. Leger proscrits à Kilkenny en 1690-96, dont un « Anthony St. Leger fitz George », sur la même liste que des Archer.
- [HYPOTHÈSE] Si le père de John est cet Anthony fils de George, la chaîne George de Tullaghanbrogue → Anthony → John → Mathieu (né en 1695) a des écarts de génération normaux, et l'objection de Carrigan au pedigree de 1905 tombe.
- Réglé : le capitaine tué à Fontenoy est Richard ; Mathieu meurt à Culloden ; Jean-Bertin est lieutenant sur la liste française et capitaine sur la liste anglaise.
- Correction : le résultat « aucun St Leger dans D'Alton » venait d'une erreur d'OCR.

> [!NOTE]
> Deux incohérences à soumettre à la famille : la date de naissance d'Antoine (1683 selon le document, 1673 selon Pattou, alors qu'un cadet de 11 ans en 1696 est né vers 1685), et l'ordre des fils de Mathieu (Richard, né en 1733, est dit troisième ; Guillaume, né en 1737, second). Meilleure piste pour une preuve d'archive : les preuves de noblesse de Jean-Bertin et de Louis-Justin, faites sur les pièces venues de Kilkenny.

### Le domaine de 1607 : Cowlishill retrouvé, Ballykeefe écarté, et un document à part

Découverte, Carte, Nouveau document · Fichiers : HISTOIRE.md §4.7, SYNTHESE.md, data/domaine-1607.geojson, domaine-1607/

- [FAIT] Registre des confiscations de la baronnie de Crannagh (BSD, folio 202, [image 493](https://www.downsurvey.ie/down-survey-of-ireland-data-prep/data/output/bsd/images/full/QRO_1_1_3_12_Page493.jpg)) : la comtesse d'Ormond tient en 1641 « Ballykeife & Killballykeife, part of Tulloghan parish » (831 acres) et « Cooleshillmore in Killalooe parish » (234 acres). La carte de Crannagh envoyée par le père d'Engue écrit « Coolechill more ».
- [HYPOTHÈSE] « Cowlishill » du bornage = Cooleshillmore = les townlands actuels de Cooleeshal et de Ballykeefe Bog. Deux bornes de l'ouest se placent alors sur la carte, et l'anomalie d'« Aghsowllyn » notée le 1er octobre disparaît.
- [HYPOTHÈSE non retenue] Un empiètement du domaine sur Ballykeefe : les townlands actuels du groupe Ballykeefe font 528 ha, autant que la terre d'Ormond de 1641 (545 ha), et le texte de 1607 nomme Ballikife comme voisin.
- [FAIT] L'écart de surface avec le Down Survey (environ 258 acres de trop sur la carte) tient presque entier dans Greatwood et Deerpark ; les autres parties tombent à moins de 4 % près.
- Nouveau document « Domaine St Leger de 1607, carte et méthode » (3 pages), copié dans le dossier du Bureau ; carte en ligne et carte hors ligne mises à jour.

> [!NOTE]
> Reste à savoir si Greatwood et Deerpark, le bois et le parc de Desart, étaient aux St Leger en 1641. La ligne exacte du nord-ouest (la Dromyne, le bois de Muck) reste inconnue à quelques centaines de mètres près.

## 2026-10-05

### Les réponses de la famille, la maintenue de 1783 et une pension pour la veuve d'un officier de Culloden

Découverte, Mise à jour, Nouveau document, Dossier · Fichiers : EXIL.md §3.0, §3.5, §5

- [À VÉRIFIER] Selon la famille, George a deux fils, Patrick et Anthony, mariés tous deux à des Archer. Anthony est le père de John, John celui d'Antoine et de Mathieu : l'« Anthony fitz George » de Carrigan est bien ce maillon. Laurent est un fils de Patrick, cousin germain de John.
- [À VÉRIFIER] « Bible », p. 384-387, transcription de l'arrêt du Conseil du 21 juin 1783 qui maintient Jean-Bertin dans sa noblesse : « cinq degrés d'une filiation suivie » jusqu'à « Geoffroi (lire George) », un aïeul qui vivait en 1641. Cela fait exactement Jean-Bertin, Mathieu, John, Anthony, George.
- [FAIT] Pièce du SHD (photo de Philippe Florentin) : en 1748, le prince Charles-Édouard demande « 150 à la veuve du S<sup>r</sup> de S<sup>t</sup> Leger ci-devant lieutenant dans la Brigade de Bulkeley qui a servi 30 ans et est mort des blessures qu'il a reçues à la bataille de Culloden ». [HYPOTHÈSE forte] C'est Mathieu.
- Réglé : Antoine est né en 1683 (son testament) ; Richard (1733) est le second fils de Mathieu, Guillaume (1737) le troisième.
- Cotes à vérifier à la BnF : Chérin 183, dossier 3664, et Nouveau d'Hozier 206.
- Nouveau dossier « Pièces jointes » sur le Bureau : les pièces des mails échangés depuis septembre, et les registres et scans consultés pendant la recherche.

> [!NOTE]
> Le grade ne concorde pas : « lieutenant » dans la pièce du SHD, « capitaine d'artillerie » dans le certificat de Melfort. La « Bible » transcrit l'arrêt de 1783 sans le reproduire : l'original est à chercher aux Archives nationales. La photo du SHD est en basse définition, et une meilleure prise de vue préciserait la date et la cote.

### Le dossier Saint-Leger de la BnF : les pièces de 1777, lues en ligne

Découverte, Nouveau document · Fichiers : EXIL.md §3.5, §3.6

- [FAIT] La cote donnée par la famille est juste : BnF, Chérin 183, dossier 3664, numérisé sur [Gallica](https://gallica.bnf.fr/ark:/12148/btv1b10081108f/f183.item). Chérin y résume les six pièces de Jean-Bertin : l'attestation du maire de Kilkenny (24 janvier 1777), la généalogie de Molloy (27 janvier 1777), le certificat de Melfort (1781), le certificat du collège des Irlandais sur la naissance de Mathieu (22 mai 1695) et deux extraits de baptême à Saint-Omer.
- [FAIT] Les pièces de 1777 font descendre Mathieu de Geoffroy St Leger « de Newtown » et d'Hélène Knaresborough, par Antoine (et Cécile Archer) puis Jean (et Honora Leigh). Molloy ajoute que ce Geoffroy perdit ses biens après 1641, donnés à un Cuffe dont l'arrière-petit-fils fut fait baron de Desart en 1733.
- [HYPOTHÈSE] Ce sort est celui de George de Tullaghanbrogue (registre de 1653) : Molloy aurait réuni deux hommes sous un seul nom. Les générations penchent aussi pour George.
- [FAIT] Louis-Justin dans la base Léonore (LH/2437/64) : né le 6 août 1772 à Saint-Omer, parrain son oncle Guillaume-Joseph ; membre de la Légion d'honneur en 1804 comme capitaine du génie.
- La seconde cote (Nouveau d'Hozier 206) ne contient pas de dossier Saint-Leger.

> [!NOTE]
> Ni l'attestation ni la généalogie de 1777 ne nomment George ou Tullaghanbrogue : la correction « lire George » vient de la « Bible ». Pistes suivantes : l'arrêt du 21 juin 1783 aux Archives nationales (série E), et le dossier d'élève de Louis-Justin (Archives nationales, fonds de l'École royale militaire).

## 2026-10-06

### Des tombes St Leger et Sallinger à Burnchurch (XVIIIe siècle)

Découverte, Nouveau document · Fichiers : HISTOIRE.md §4.6, EXIL.md §3.6

- [FAIT] Photos de Bernie Kirwan, cimetière de Burnchurch : « Patrick St Leger », mort le 27 février 17[70] à 65 ans, et sa femme « Mary St Leger alias Nowlan », morte le 3 juin 1826 à 99 ans, stèle élevée par leur fils John ; à côté, « Edm[un]d Sallinger », mort le 2 février 1771 à 70 ans, stèle élevée par son neveu Timothy Martin.
- [FAIT négatif] Carrigan (1905) ne relève pas ces stèles ; à Burnchurch, il ne donne que les tombes des Fitzgerald, dont celle d'Anastatia St. Leger, femme de Roland Fitzgerald (XVIe siècle).
- [FAIT] Carrigan p. 202 : un Geoffrey de Newtown est proscrit le 21 avril 1691 avec son fils James, le même jour que Geoffrey « of Desart » et Patrick « of Tullaghene » (p. 388). Il y a donc bien deux Geoffrey.
- [HYPOTHÈSE] Patrick et Edmund, nés vers 1701-1705, sont peut-être frères. Ce sont des St Leger restés catholiques et modestes à côté de leurs anciennes terres ; leur branche n'est pas établie.

> [!NOTE]
> Le « Patrick Sallinger » cité par Carrigan vers 1908-1911 ne peut pas être celui de 1770. Pistes : registres catholiques de Danesfort, Tithe Applotment Books et Griffith's Valuation pour Burnchurch.

### Le dossier existe aussi en anglais

Nouveau document, Carte, Dossier · Fichiers : en/, journal.sh, pdf.sh, deploy.sh

- Traduits en anglais : le rapport « De Cromwell à la France (1597-1746) », la synthèse, le document sur le domaine de 1607 (avec sa carte) et ce journal. Les deux schémas du rapport (frise et arbre des deux branches) sont redessinés en anglais.
- La carte existe en anglais, en ligne ([version anglaise](https://carte-grove-production.up.railway.app/en/)) et sans internet ; un bouton passe d'une langue à l'autre.
- Le tout est sur le Bureau, dans « English version ».

> [!NOTE]
> Chaque nouvelle découverte devra être reportée dans les deux langues. Les citations de sources anglaises (Carrigan, registres) sont rendues dans leur anglais d'origine, pas retraduites.

### Le texte latin de l'inquisition de 1607, et l'article de Bunbury sur les Cuffe

Découverte, Correction · Fichiers : HISTOIRE.md §4.3, §5.2 ; sources/bornage-1607-traduction.md

- [FAIT] L'original de l'inquisition de Thomastown est localisé : *Inquisitionum Repertorium* I (1826), Kilkenny, Jacques Ier, n° 2, « Ib' 5 Sept' an' 5 », [vue 153 du scan](https://archive.org/details/india.history.resource.77918/page/n153/mode/1up). Biens d'Edmund en bas à gauche, bornage latin en haut à droite.
- [FAIT] La même inquisition cite « Patric' Sentleger de Kilken' », qui tient d'Edmund deux enclos (lieu laissé en blanc dans l'édition, voir la correction du 7 octobre) (« Oliver's croft », « James his croft ») : la branche de la ville, liée au chef de Tullaghanbroge dès 1607.
- [FAIT] Article de Turtle Bunbury (2002), copie archivée transmise par le père d'Engue : Joseph Cuffe élu député de Knocktopher en 1665 et invalidé sur pétition ; confirmé en 1678 dans la possession de Castleinch ; 420 acres « in Killaloe » ; Agmondesham maire de Kilkenny de juin à décembre 1687, puis député en 1695-1699 malgré une enquête sur des électeurs fabriqués.
- Correction : Bunbury inverse les deux noms de la patente de 1666 ; Carrigan donne Tullaghane = Cuffe's grove et Lislonen = Cuffe's Desert.

> [!NOTE]
> L'article ne nomme aucun St Leger. Il règle deux souvenirs de la famille : le siège perdu sur pétition était un siège de député (Knocktopher), pas une mairie, et la « confirmation de 1678 » porte sur Castleinch.

### La version anglaise mise à jour

Mise à jour · Fichiers : en/RAPPORT-1597-1746.en.md, en/SYNTHESE.en.md, en/journal.en.md, SYNTHESE.md

- Le rapport anglais intègre l'article de Bunbury : Joseph Cuffe député de Knocktopher en 1665, confirmé à Castleinch en 1678, Agmondesham maire en 1687. La question « Cuffe maire de Kilkenny en 1678 » est close.
- Les deux synthèses (française et anglaise) renvoient directement à la page de l'inquisition de 1607 dans le *Repertorium*.

> [!NOTE]
> Le rapport français « Les St. Leger de Tullaghanbrogue » (document Claude) garde encore l'ancienne version sur les Cuffe : à aligner sur le rapport anglais.

## 2026-10-07

### Les retours de la famille sur l'inquisition de 1607 : Patrick, Callan et Lyslonen

Correction, Découverte, Piste · Fichiers : HISTOIRE.md §4.3, §4.6

- Correction : l'édition de 1826 laisse **en blanc** le lieu des deux enclos que Patrick St Leger « de Kilken' » tient d'Edmund. La lecture du 6 octobre les plaçait à tort « à Kilkenny » ; les oncles les placent à Callan, ce que la suite du texte rend plausible. [À VÉRIFIER]
- [À VÉRIFIER] Pour la famille, ce Patrick est un frère de George, riche marchand (10 foyers en 1665), mort sans postérité en 1671, veuve Mary Wading. [HYPOTHÈSE] George étant né vers 1603, le Patrick tenancier de 1607 pourrait plutôt être le « Patrick St. Leger, who died in 1607-8 » de Carrigan, souche de la branche de la ville.
- [FAIT] Inquisition de 1626 (*Repertorium* I, n° 11, [vue 165](https://archive.org/details/india.history.resource.77918/page/n165/mode/1up)) : biens et rentes d'Edmund, fidéicommis du 20 juillet 1621 (dont « Wil' Sweetman de Castleife »), mort le 10 octobre 1625, George héritier, veuve « Eliz' ». Le résumé imprimé ne cite ni Callan ni château à Callan, qui viennent de la liste de 1641.
- [FAIT] Un St Leger est dit « of Dizart » en 1691, alors que les Cuffe vivent à Castleinch puis Burnchurch : réponse partielle à la question « qui habite Lyslonen ? ».
- Piste : « Notes on Kilkenny woods and nurserymen », *Old Kilkenny Review* n° 22 (1970), p. 17-23, sur les bois (Greatwood).

> [!NOTE]
> La description du château de Lyslonen par les oncles (« Bible », p. 304) vient sans doute de la carte de baronnie du Down Survey (BnF, « Anglais 1 »), la seule carte de Petty connue pour Shillelogher : un bâtiment à pignon et une tour carrée à « Lislonenn ». À comparer avec le texte des oncles.

### Rapport au père : « Retour sur l'inquisition de 1607 »

Nouveau document, Correction · Fichiers : notes/2026-10-07-retour-inquisition-1607.md, notes/Retour-inquisition-1607.pdf, HISTOIRE.md §4.3

- Rapport de 5 pages pour le père d'Engue, avec les extraits de la page de 1826 (1607 : Edmund, Callan, Patrick ; 1626 : le fidéicommis avec William Sweetman), et trois questions pour lui.
- Correction : en 1626, le manoir compte 13½ acres grande mesure (l'OCR lisait 131), relu sur l'image.

> [!NOTE]
> Copie sur le Bureau : « 7 - Retour sur l'inquisition de 1607 (7 octobre).pdf ».

### Le journal devient plus simple à lire

Mise à jour · Fichiers : journal.sh

- Sur la page web, chaque entrée tient en une ligne (titre et type) ; un clic l'ouvre. Les plus récentes sont en haut, avec un bouton pour inverser l'ordre.
- Une barre de recherche (un nom, un lieu, une année) n'affiche que les entrées qui en parlent et surligne le mot ; des boutons filtrent par type (Découverte, Correction, Piste…).
- Le PDF s'ouvre sur un sommaire d'une page, puis les entrées dans l'ordre chronologique. Les noms de fichiers techniques n'apparaissent plus.

> [!NOTE]
> Le contenu n'a pas changé, seulement la présentation : chaque entrée garde sa remarque.


### Le nom s'écrit Saint Leger, sans accent

Correction · Fichiers : blason.svg, blason.jpg, carte.html, EXIL.md, README.md, mission-sellinger/index.html

- Le nom de la famille s'écrit « Saint Leger » ou « de Saint Leger », sans accent, à la demande d'Engue. Corrigé sur le blason (« DE SAINT LEGER »), sur la couverture des PDF, sur les cartes, dans les deux journaux et dans les textes du dossier, en français et en anglais.
- Les titres et les cotes de sources restent tels qu'ils sont écrits, avec l'accent quand il y en a un : Pattou, « Famille(s) de Saint-Léger », et les transcriptions du document familial des états de service.

> [!NOTE]
> Les archives françaises du XVIIIe siècle écrivent le nom de plusieurs façons (« St Leger », « Saint-Léger »). Pour chercher dans les catalogues, essayer les deux graphies.

### Les pistes ouvertes, reprises une à une : Patrick, les Sweetman, 1691, Seton, la carte de Petty

Découverte, Correction, Piste · Fichiers : HISTOIRE.md §4.3, §4.6 ; EXIL.md §3.3, §5 ; sources/petty-1657/

- [FAIT] Patrick St Leger, greffier de la Couronne du comté, fils de James de Ballyfinnan, meurt le 21 février 1608, époux de Margaret Shee (Carrigan, vol. 3, p. 202). [HYPOTHÈSE forte] C'est le « Patric' Sentleger de Kilken' » tenancier d'Edmund en 1607, et non un frère de George.
- [FAIT] Rôle des foyers de Kilkenny, 1665 (Fewer, OKR 2001, lu) : George (4 foyers, Hightowne Ward), Patrick (10, North Ward), Anthony (2, The Butts), William (1, Kilcreen). Aucun testament ni Mary Wading dans Carrigan, Vicars ou Phillimore.
- [FAIT] Le William Sweetman de 1621 est celui de Castle Eve, près de Callan. Sur la dalle de John Sweetman de Castle Eve (mort en 1605), l'écu parti porte « the fretty of the St. Legers » (Carrigan, vol. 3, p. 328) : indice d'une alliance, à interpréter.
- [FAIT] Liste complète des proscrits de 1690-1696 (Carrigan, vol. 4, app. V, p. 403) : Geoffry « of Dizart », Patrick « of Tullaghene », Anthony de la ville, Geoffry et James de Newtown (21 avril 1691), Anthony fitz George (6 novembre 1696).
- [FAIT] Jean-Bertin dans Seton et Arnot, *The Prisoners of the '45* (vol. III, n° 2954) : capitaine au Royal-Écossais, Inverness puis Marshalsea, libéré.
- [FAIT] Carte de Petty (1657) en pleine résolution : à Lislonenn, maison à pignon et tour crénelée ; à Tullohaue, église et bâtiment rectangulaire sans créneaux.
- [FAIT] Article d'Eileen McCracken sur les bois (OKR 1970) lu : chênaie de Desart au XVIIIe siècle, rien sur les St Leger.
- Négatif : pas de fonds « Desart » à la NLI ; les papiers Cuffe (Grattan Bellew, MS 49,674) n'ont pas de bail détaillé avant 1701.

> [!NOTE]
> Restent hors ligne : l'arrêt de 1783 et les preuves de Louis-Justin (Archives nationales, répertoire Geoffray), la liste des officiers français de 1746 (British Library, Add. MS 29674), les extraits de Carrigan (St Kieran's College) pour Patrick et Mary Wading, et la date du 20 ou 21 avril 1691 (Harleian MS 7545).

## 2026-10-09

### Deuxième vague de recherches : les Sweetman, les fiants Tudor, Glasgow, Kilkenny 1660-1700

Découverte, Correction · Fichiers : HISTOIRE.md §4.3, §4.6 ; EXIL.md §3.3

- [FAIT] Acte du 20 avril 1604 (inquisition de 1638 sur John Sweetman, baron d'Erley) : il remet Erley et Castle Eve à « Edm' St. Leager » et trois autres. En 1621, William Sweetman est à son tour fidéicommissaire d'Edmund : la confiance est réciproque.
- Correction : la dalle de Newtown Erley est celle de John Sweetman et d'Ellen Fanning ; le fretté St Leger est dans la moitié de l'épouse, elle-même partagée. [HYPOTHÈSE] Il vient de la famille Fanning, pas d'un mariage Sweetman–St Leger direct.
- [FAIT] Fiants Tudor : Patrick St Leger de Tullaghanbroge pardonné en 1549, sa femme Johanna Grace (1553), Edmund fitz Patrick (vers 1574), Oliver (1584), ses fils Edmund, Thomas et Robert (1602), William « of Dirintoake » (1602-1603).
- [FAIT] Base des officiers jacobites de Glasgow : « ST LEGER, Mathieu. Captain, Artillery, Picquets. K, Culloden » (source : *No Quarter Given*, 2001). Première source publique, hors papiers de famille, sur la mort de Mathieu à Culloden.
- [FAIT] Appendice V de Carrigan relu : Patrick « of Tullaghene » est proscrit le 21 avril 1691. Testament de Lewis Bryan (prouvé en 1671) : « John St. Leger and Luke Archer » ses neveux. « Michael St. Leger » admis aux articles de Limerick (Simms).

> [!NOTE]
> Les réponses du père (« Retour n° 3 », 1611, 1639) sont traitées en parallèle par la session « Journal Chronologique ». Point à lui expliquer : l'édition imprimée porte bien 13½ acres grande mesure (et non 131), ce qui donne environ 1 200 à 1 600 acres ordinaires pour Tullaghanbroge.

### Rapport au père : « Les pistes reprises une à une »

Nouveau document · Fichiers : notes/2026-10-09-pistes-reprises.md, notes/Pistes-reprises-9-octobre.pdf

- Rapport de 6 pages en réponse au « Retour n° 3 » : les 13½ acres (extrait de 1626), Patrick de 1607, Patrick et Anthony en 1665, l'acte de 1621, les Sweetman (1604, dalle corrigée), la carte de Petty, Mathieu à Culloden (Glasgow, Seton), et trois questions.

> [!NOTE]
> Copie sur le Bureau : « 8 - Les pistes reprises une à une (9 octobre).pdf ». Les points 1611, Kilseline et 1639 feront l'objet d'un retour séparé.

### Le second rapport complété par les actes de Lodge

Mise à jour · Fichiers : notes/2026-10-09-pistes-reprises.md, HISTOIRE.md §4.3

- [FAIT] Patente du 17 décembre 1607 (Lodge/2/205) : « 13 A. & ½ of great Country measure », seconde confirmation des 13½ acres. Acte du 20 juillet 1621 : inféodation à usages, pas un testament (Lodge/18/2769). « House & Castle on the south side of Callan » dans l'acte du 29 mars 1639 (Lodge/6/268). Relevés par la session « Journal Chronologique ».

> [!NOTE]
> Le rapport n° 8 sur le Bureau est remplacé par cette version complétée.

### Les actes royaux de 1607 et 1639, et l'échange de 1611 avec Ormond

Découverte, Correction, Piste · Fichiers : sources/lodge-patentes-1607-1639.md, HISTOIRE.md §4.7, SOURCES.md

- [FAIT] Concession à George du 29 mars 1639 (NAI, manuscrits de John Lodge, Lodge/6/268), trouvée par le père d'Engue et lue en pleine résolution sur le [Virtual Record Treasury](https://virtualtreasury.ie/item/NAI-Lodge-6-268) : le manoir de Tullaghanbroge est érigé avec ses cours et sa garenne, « A House & Castle on the south side of Callan », et Killtullaghmaine apparaît. Correction de date : le « 10 April 1639 » ferme l'acte précédent.
- [FAIT] Concession à Edmund du 17 décembre 1607 (Lodge/2/205), après la remise de ses terres le 9 : le bornage complet en anglais, 30 acres grande mesure, et des rentes et droits de pâture hors du domaine, dont Pontraght (Coontraght), « parcell of Ballimacka ». C'est la « patente de 1608 » des papiers de famille.
- [FAIT] 1611 : deux fines entre Edmund et le comte d'Ormond, le 14 avril, conservées à la NLI ([D. 3487](https://catalogue.nli.ie/Record/MS_UR_054404), Carlow ; [D. 3488](https://catalogue.nli.ie/Record/MS_UR_054405), « Derrynestocke, etc. »), non numérisées.
- [FAIT] La base du Down Survey donne 16 townlands à George en 1641, dont Coontraght, Ballybur et Muck Meadows, hors de notre tracé.
- « Kilseline » : c'est « Kibshelane » (Kilsheelan, Tipperary), dans l'acte suivant, à Richard Butler.

> [!NOTE]
> [HYPOTHÈSE] Une acre grande mesure vaut environ 40 ha (99 acres anglaises), d'après les 30 acres de 1607 et les 1 840 acres du Down Survey. Cowlishill appartient encore à Ormond en 1641 : la carte ne change pas. Pour savoir ce que les fines de 1611 transfèrent, il faut en commander une copie à la NLI.

### Rapport au père : « Les actes de 1607, 1611 et 1639 »

Nouveau document · Fichiers : notes/2026-10-09-actes-1607-1611-1639.md, notes/Actes-1607-1611-1639.pdf, notes/img/

- Retour séparé de 6 pages sur ses mails du 9 octobre : l'acte de 1639 lu en entier (date corrigée au 29 mars), la patente d'Edmund de 1607 (bornage, Cowlishill voisin, rente sur Pontraght), les fines de 1611 à la NLI, « Kilseline » (Kibshelane, Tipperary) et les surfaces de sa carte (1 594 + 246 acres, environ 40 ha par acre grande mesure). Trois questions pour lui.
- Pièces jointes de ses trois mails rangées dans « Pièces jointes / Mails avec Papa / 2026-10-09 … » ; pages complètes des actes de Lodge dans « Sources consultées pour la recherche ».

> [!NOTE]
> Copie sur le Bureau : « 9 - Les actes de 1607, 1611 et 1639 (9 octobre).pdf ». Réponse envoyée au père le 9 octobre à 18 h 18, avec les rapports n° 8 et n° 9 en pièces jointes, sur l'accord d'Engue.

## 2026-10-12

### Les réponses du père du 11 et du 12 octobre : les fines de 1611, Mooretown, Boly, l'acte de 1621

Piste · Fichiers : HISTOIRE.md §4.7, EXIL.md §3.0, sources/lodge-patentes-1607-1639.md §5

- [FAIT] Transcription des oncles (« Bible », p. 305-306) des deux fines du 14 avril 1611 : c'est un échange. Edmund abandonne au comte d'Ormond et à ses hommes de confiance Loghill, Ballyosker, Castellmarrig et Rosseconnell (6 300 acres) ; le comte lui abandonne ses droits sur 360 acres « à Dyrrintoicke, aux deux Ballynemonies et ainsi qu'à Mooretown ». Chaque partie paie cent marcs.
- [À VÉRIFIER] Notes des oncles : Mooretown serait Cooleshill ; la terre laissée en blanc en 1607 pour les enclos de Patrick serait Boly (« Patrick Saint Leger de Boly », 1617) ; Élisabeth, femme d'Edmund, serait fille de George Sweetman, exécuté en 1583 (d'après O'Hart).
- [À VÉRIFIER] Selon le père, l'acte du 20 juillet 1621 est le contrat de mariage de George avec « Megge » (Margaret) Rothe, et Kilseline y figure. Jean-Bertin arrive en Écosse lieutenant et Charles-Édouard le nomme capitaine sur place.
- Le père approuve la demande de copie à la NLI (11 octobre), renonce à la superposition des parcelles et demande quatre recherches : les « Terriers » de Petty, Mooretown et Kilseline, les « Ossory Administration Bonds », l'arrêt de 1783.

> [!NOTE]
> Pièces jointes de ses mails (rapports n° 8 et n° 9 annotés, carte de Crannagh, photos de la Bible) à ranger sur le Mac dans « Pièces jointes / Mails avec Papa ». Les photos de l'acte de 1621 ne sont arrivées qu'en vignettes : demandées en grand.

### Le terrier de Ballicallan et Tullohan, et les symboles des cartes de Petty

Découverte, Correction · Fichiers : HISTOIRE.md §5.1, §7.3, SOURCES.md §2.1, notes/img/

- [FAIT] Le serveur du Down Survey garde, hors de son menu, les cartes de paroisse et les terriers (copies de 1786, NLI). Pour Crannagh : « The Parrish of Ballicallan part of Tullohan and part of Killalooe Parrishes lyeing together », relevé de 1655 ([terrier](https://www.downsurvey.ie/down-survey-of-ireland-data-prep/data/output/maps/04-Terrier/Kilkenny/Cranagh/Ballicallan%20and%20Tullohan%20t/ImageProperties.xml)).
- [FAIT] Lignes E et F : la comtesse d'Ormond tient « Ballikeife and Kilballikeife » (831 acres) et « Cooleshilmoore in the Parrish of Killaloe » (234 acres), comme au BSD (folio 202). « A very Spacious House at Ballykeife » : sur la carte, une tour crénelée dans un grand enclos hachuré (un *bawn*).
- [FAIT] Neuf cartes de Crannagh comparées à leurs terriers : la croix sur un pignon marque une église, la tour crénelée un château, le rectangle à pignon une maison. Aucun château n'est dit « ruinous ». [HYPOTHÈSE] Le dessin n'indique pas l'état d'un bâtiment : le rectangle sans créneaux de Tullohane ne veut pas dire « en ruine ».
- Correction : le dossier disait « pas de terrier pour Shillelogher ». [FAIT] (d'après la notice) Il existe mais n'est pas en ligne : terrier de Draper (1657), avec « Tullahane » et « Killalow », British Library, Add MS 72872, f. 17-22, non numérisé.

> [!NOTE]
> La superposition des parcelles est abandonnée, à la demande du père. Réserve : les cartes de Crannagh sont des Greene et de Dalton, celle de Shillelogher est de Draper ; leurs conventions peuvent différer.

### Mooretown et Kilseline introuvables ; Kilsheelan retiré

Correction · Fichiers : HISTOIRE.md §4.7, sources/lodge-patentes-1607-1639.md §4

- [FAIT NÉGATIF] Aucun Mooretown dans le comté de Kilkenny : ni parmi les 3 072 townlands, ni parmi les 1 535 townlands du comté dans la base du Down Survey, ni dans le *Repertorium* de 1826. Cooleshillmore (aujourd'hui Cooleeshal) est aux Ormond en 1641 et en 1670 ; Cooleshillbeg, à 14 km au nord (paroisse d'Odagh), est un homonyme.
- [HYPOTHÈSE] Mooretown vient d'une lecture de « Coolechill more », ou de la « magna mora » du bornage de 1607 (Ballykeefe Bog), ou désigne Killtullaghmaine, qui occupe la même place dans la liste de 1639.
- Correction de l'entrée du 9 octobre : « Kilseline » n'est pas « Kibshelane » (Kilsheelan, Tipperary). Selon le père, il figure dans l'acte de 1621. [FAIT NÉGATIF] Aucun Kilseline, Kilsellan ni Kilshelan dans le comté de Kilkenny (townlands, Down Survey, *Repertorium*, Carrigan).

> [!NOTE]
> logainm.ie (CAPTCHA) n'a pas été consulté. Seules la copie de la fine D. 3488 et le texte de l'acte de 1621 trancheront.

### Les terres d'Odogh (1317-1550) et un second Patrick, dans la base « Sources » de la NLI

Découverte, Piste · Fichiers : HISTOIRE.md §4.3, §4.5, §4.7, SOURCES.md §6.8

- [FAIT] Les quatre manoirs cédés en 1611 sont des terres St Leger du pays d'Odogh, au nord du comté : Rosconyll en 1317, « Leauvghyll, Balyesk, Castellemarge » en 1333, « the manor of Lewghill, Ballioskill » en 1428, baux de 1500 à 1537, procès de 1550 avec Sir Bryan FitzPatrick « as to lands in Rosconell, Lawghyll and Ballyosker, Co. Kilkenny » ([recherche « Sentleger »](https://sources.nli.ie/Search/Results?lookfor=Sentleger&type=AllFields)).
- [HYPOTHÈSE FORTE] Le « Leawghill, Hackettstown, Co. Carlow » de la fine D. 3487 est une erreur du catalogue : c'est ce Loughill du Kilkenny.
- [FAIT] Un Patrick St Leger prête serment comme officier d'Ormond le 13 août 1608 ; un « P. St. Leger » reçoit une fine d'Ormond le 20 novembre 1615 ; le 18 août 1623 (*Repertorium*, Kilkenny, Jacques I<sup>er</sup>, n° 41), un Patrick St Leger est homme de confiance du baron de Burnchurch pour des terres dont « Bwolye » (Booley). [HYPOTHÈSE] Le greffier Patrick étant mort le 21 février 1608 (Carrigan), c'est un second Patrick, adulte dès 1608.
- [FAIT] (d'après la notice) Piste : « St. Leger - Comerford tomb at Grove, near Grange, Co. Kilkenny », *Old Kilkenny Review* n° 21 (1969), p. 86-88.

> [!NOTE]
> Les notices détaillées de la base sont protégées contre les robots : leur texte a été lu dans les pages de résultats. L'entrée de 1623 est à relire sur l'image du *Repertorium*. L'article de 1969 reste à lire (site de la Kilkenny Archaeological Society en panne ce jour).

### Les « Ossory Administration Bonds » et l'arrêt du 21 juin 1783

Piste · Fichiers : SOURCES.md §6.7, §6.8, EXIL.md §5

- [FAIT] Les bonds d'Ossory ont brûlé en 1922 ; l'index de 1660 à 1857 a survécu (microfilm NLI et NAI). Transcription partielle : Hilary Walsh, « Ossory and Leighlin Administration Bonds », *The Irish Genealogist*, vol. 4, n° 5 (1972), p. 477-489. [HYPOTHÈSE] C'est la source des oncles.
- [FAIT NÉGATIF] (limité à ce qui est en ligne) Ni Anthony († 1667), ni Patrick († 1671), ni Lucia Langton, ni Mary Wading. Carrigan a vu les bonds avant 1922 ; ses carnets sont à St Kieran's College.
- [FAIT] Aux Archives nationales, les arrêts en commandement de la Guerre ne sont décrits pour 1783 que pour juillet-décembre (E 2597). L'inventaire après décès de Louis-Justin (28 avril 1851) est au Minutier central, MC/ET/LII/913.
- Correction : le répertoire de Geoffray (1894) est en ligne sur [Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k104830s), bloqué depuis une session cloud. [HYPOTHÈSE] La « Saint-Léger (Saint-Omer), 1787 » de La Roque et Barthélemy (1867) est Maurice.

> [!NOTE]
> Rien de ce qui compte n'est en ligne : les articles de 1970-1972, les carnets de Carrigan et le volume de juin 1783 passent par des demandes écrites (rapport n° 10).

### Rapport au père : « Terriers, Mooretown, Ossory et 1783 », et six demandes de copies

Nouveau document · Fichiers : notes/2026-10-12-rapport-10.md, notes/Rapport-10-Terriers-Mooretown-Ossory-1783.pdf, notes/2026-10-12-demandes-copies.md, notes/pdf.sh

- Rapport n° 10, illustré d'extraits du terrier et de la carte de Ballicallan : les « Terriers » et leurs symboles, les deux accords de 1611, Mooretown, Boly et le second Patrick, Sweetman et l'acte de 1621, les bonds d'Ossory, l'arrêt de 1783, la tombe St Leger–Comerford de Grove. Trois questions au père : les photos de l'acte de 1621 en grand, la source du retour des St Leger à Killaloe, l'étendue de la commande à la British Library (f. 17-22, ou seulement 17 et 20 à 22).
- Six demandes rédigées, en anglais pour l'Irlande et Londres, en français pour Paris : NLI (fines D. 3487 et D. 3488, avec la remarque sur Loughill), British Library (Add MS 72872, f. 17-22), St Kieran's College par Bernie Kirwan (carnets de Carrigan), IGRS (*The Irish Genealogist*, 1970-1972), Archives nationales d'Irlande (index des bonds d'Ossory, transcription « 40 RC 5/4 » de l'acte de 1621), Archives nationales à Paris (MC/ET/LII/913, et le volume de janvier-juin 1783).
- Nouveau script `notes/pdf.sh` : met en page un rapport au père, sur le Mac comme en session cloud.

> [!NOTE]
> Rien n'est envoyé : ni le rapport, ni les demandes, qui attendent l'accord d'Engue (la demande à la NLI est déjà approuvée par le père). Adresses marquées [À VÉRIFIER] à confirmer avant l'envoi. Sur le Mac : copier le rapport sur le Bureau sous « 10 - Terriers, Mooretown, Ossory et 1783 (12 octobre).pdf » et relancer ./journal.sh pour le PDF du journal.

### La tombe d'Oliver à Grove, restaurée par un « Baron St Leger of Tallaghan » vers 1968 ; l'enquête de 1623 relue

Découverte · Fichiers : HISTOIRE.md §4.3, §4.5, SITES.md (KK023-030003), EXIL.md §4, SOURCES.md §6.8, sources/inquisition-burnchurch-1623-repertorium-p162.jpg, notes/2026-10-12-rapport-10.md

- [FAIT] Margaret M. Phelan, « St. Leger-Comerford Tomb at Grove, near Grange, Co. Kilkenny », *Old Kilkenny Review* n° 21 (1969), p. 86-88 ([PDF](https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2021/05/OKR1969-87-Margaret-M-Phelan-St-Leger-Comerford-Tomb-at-Grove-near-Grange-Co-Kilkenny.pdf)) : la tombe d'Oliver St Leger et d'Ellen Comerford (1597 ; l'imprimé dit « 1957 ») porte la Passion sur le côté sud et le fretté des St Leger sur le côté ouest (dessins de Mai McElroy, 1968).
- [FAIT] Elle « was recently restored and cleaned by the Baron St Leger of Tallaghan who is now the representative of the family living in Paris, and a member of the Kilkenny Archaeological Society ». [HYPOTHÈSE] Un membre de la famille d'Engue : question posée au père.
- [FAIT] Autres tombes citées : Anastatia St Leger et Rowland FitzGerald à Burnchurch (1544) ; Richard Comerford et Joanna St Leger à Kilree (1622). [À VÉRIFIER] L'article inverse ensuite les noms (croix de Ballintee, Carrigan vol. 4, p. 40).
- [FAIT] Enquête du 18 août 1623 relue sur l'image ([vue 162](https://archive.org/details/india.history.resource.77918/page/n162/mode/1up)) : Patrick St Leger est co-saisi avec le baron de Burnchurch d'un château, de deux moulins et de terres dont « Bwolye al' Liffirgill » ; tout est cédé par une fine à Michael Cowley et Peter Roth, les fidéicommissaires d'Edmund en 1621.

> [!NOTE]
> Le rapport n° 10 est complété en conséquence (9 pages, quatre questions au père). L'enquête de 1623 ne date pas la saisine : Patrick est nommé en 1623, il a pu agir plus tôt.

## 2026-10-30

### La carte ouvre directement la carte de Petty, et la carte de paroisse de Ballicallan

Carte, Correction · Fichiers : carte.html, en/carte-ui-en.json, en/carte-en.html, hors-ligne/carte-hors-ligne.html, en/carte-offline-en.html, HISTOIRE.md §5.1, SOURCES.md §2.1, CLAUDE.md

- Demande du père (message du 30 octobre) : le lien vers la carte de Petty menait à l'accueil du Down Survey, et il fallait chercher longtemps la bonne carte.
- [FAIT] Le site accepte un lien direct : `?c=Kilkenny&bm=Sheelogher` ouvre la carte de la baronnie de Shillelogher sans aucun clic (vérifié dans un navigateur). Dans « Cartes anciennes », le lien s'appelle désormais « Carte de Petty (Down Survey), 1657 » et y mène directement.
- Nouveau lien juste dessous : la carte de paroisse de Ballicallan et Tullohan (1655, copie de 1786), avec son terrier, où Ballykeefe et Cooleshill sont à la comtesse d'Ormond en 1641.
- Correction de l'entrée du 12 octobre : les cartes de paroisse et les terriers ne sont pas hors du menu du site ; ils s'ouvrent en choisissant la paroisse dans la liste « Parish ».
- Versions anglaise et hors ligne refaites. Le père demande aussi les documents en anglais pour Leslie : ils existent depuis le 6 octobre (en/), et sont envoyés à Engue.

> [!NOTE]
> La mise en ligne se fait depuis le Mac (./deploy.sh) : la session cloud n'a pas Railway. Recopier ensuite les cartes hors ligne sur le Bureau (« Cartes » et « English version »).

## 2026-11-13

### 1691-1696 : aucune trace d'un St Leger rapparee, mais un enseigne St Leger arrêté à Kilkenny en 1692

Découverte, Correction, Piste · Fichiers : EXIL.md §3.7, SOURCES.md §6.9, notes/img/2026-11-13-cspd-1693-kilkenny.jpg

- Question du père (mail et messages du 12 novembre) : James et Michael de Newtown, Patrick et Geoffrey, Anthony et John disparaissent entre 1691 et 1695. Étaient-ils des rapparees, tués sans jugement ? Il envoie l'article de Simms (1961), une réponse de l'IA de Google et le livre de Cosgrave (1747).
- [FAIT] La lettre du vicomte Sydney du 23 janvier 1693 (*Calendar of State Papers Domestic*, 1693, p. 15-17) ne nomme ni Patrick ni Geoffrey : pour Kilkenny, elle cite un « Ensign St. Leger » parmi sept officiers catholiques arrêtés en décembre 1692 par crainte d'un débarquement français, puis relâchés sous caution.
- [FAIT] Anthony de la ville de Kilkenny a deux entrées de proscription (21 avril 1691, 6 novembre 1696), pas cinq ; Michael et John ne sont pas proscrits. Michael est admis au bénéfice du traité de Limerick (Simms, p. 19).
- [FAIT NÉGATIF] Aucun St Leger rapparee, proclamé tory, tué ou exécuté dans les papiers d'État de 1689 à 1697, les manuscrits Ormonde, Carrigan, l'*Old Kilkenny Review* (1947-2016), le catalogue des proclamations de Steele ou Cosgrave.
- [FAIT] La loi irlandaise de 1695 contre les tories et rapparees : condamnation pour haute trahison du tory proclamé qui ne se rend pas, jusqu'à 20 livres pour qui le prend ou le tue. Un « Antony St. Leger », bandit de grand chemin à Londres en 1690, est un homonyme sans lien.

> [!NOTE]
> L'hypothèse de la famille n'est pas réfutée, mais rien ne la soutient : le silence des archives est attendu pour des catholiques dépossédés. Pistes : *Analecta Hibernica* n° 22 (listes de Simms, 1960), l'original de la liste à Kew (SP 63/355), les réclamations de Chichester House, Murtagh 2026, et les sources familiales des dates de 1691 et 1695.

### Rapport au père : « Proscrits, rapparees et disparitions »

Nouveau document · Fichiers : notes/2026-11-13-rapport-11.md, notes/Rapport-11-Proscrits-rapparees-1691-1696.pdf, notes/img/

- Rapport n° 11, 6 pages : le document de Simms (c'est le chapitre 12 de *War and Politics in Ireland*), personne par personne de James à John, ce que disent les sources sur les rapparees et la loi de 1695, où une preuve pourrait se trouver, comment lire le livre de Simms (pas de copie gratuite en ligne ; Google Books, prêt entre bibliothèques), le livre de Cosgrave. Quatre questions au père sur ses sources des dates de 1691 à 1695.

> [!NOTE]
> Rien n'est envoyé. Sur le Mac : copier le rapport sur le Bureau sous « 11 - Proscrits, rapparees et disparitions (13 novembre).pdf » et relancer ./journal.sh pour le PDF du journal.

### Seconde recherche sur 1689-1703 : la charte de 1687, Robert de Newtown en 1729, et le livre de Murtagh reporté à 2027

Découverte, Mise à jour, Piste · Fichiers : EXIL.md §3.7, SOURCES.md §6.9, notes/2026-11-13-rapport-11.md, notes/Rapport-11-Proscrits-rapparees-1691-1696.pdf, notes/2026-11-13-demande-murtagh.md

- À la demande d'Engue, seconde recherche plus large : confiscations williamites, registres jacobites de Saint-Germain-en-Laye, papiers Stuart, *London Gazette*, livres et papiers du Trésor, catalogues de Kew et du Virtual Record Treasury, registre irlandais des actes.
- [FAIT] Charte de Jacques II pour Kilkenny (1687) : « James St. Leger, merch. » et « Geoffry St. Leger, gent. » parmi les bourgeois du conseil catholique, avec des Knaresborough, des Ley et des Archer (Vallancey, 1786).
- [FAIT] Sydney compte 4 000 proscrits en Irlande en octobre 1692, la plupart très pauvres ; 5 373 en 1699 : la proscription est une procédure de masse.
- [FAIT] Le 30 mars 1729, Robert St Leger de Fennerstown (Newtown) épouse Elinor Ryan, de Cashel (registre des actes, mémoire n° 44049) : la branche de Newtown vit après 1695.
- [FAIT NÉGATIF] Aucun St Leger de Kilkenny dans les autres sources fouillées. Le livre de Murtagh, attendu pour 2026, est annoncé pour mai 2027 ; un message à l'auteur est prêt.

> [!NOTE]
> Le rapport n° 11 est complété (7 pages). Deux sources en ligne restent bloquées depuis le cloud et sont à ouvrir dans un navigateur : les réclamations de Chichester House (1701) et le journal des communes d'Irlande, vol. 2 (Google Books). Rien n'est envoyé.

### Les réclamations de 1700 : Newtown confisquée sur Geoffrey, et les St Leger témoins à Kilkenny de 1660 à 1689

Découverte, Correction · Fichiers : EXIL.md §3.7, SOURCES.md §6.9, notes/2026-11-13-rapport-11.md, notes/Rapport-11-Proscrits-rapparees-1691-1696.pdf, notes/img/2026-11-13-chichester-*.jpg

- Engue ouvre dans son navigateur la liste des réclamations de Chichester House (Dublin, 1701), bloquée depuis le cloud, et cherche « Leger », « Archer » et « Newtown ». Les dix résultats « Leger » sont relus sur ses captures.
- [FAIT] P. 354 : « Martin St. Leger » (acte du 4 avril 1683) et « Ellen St. Leger, Wife of Geoffery St. Leger » (un tiers des terres pour sa vie, 24 avril 1683) réclament sur « Ballyfennow, Kilnebole » (Newtown), ancien propriétaire « Geoffery St. Leger » ; témoin « Law. St. Leger » ; réclamations rejetées.
- [FAIT] Témoins St Leger d'actes de Kilkenny : George (1660, 1671/2, avec John Knaresborough), Patrick (1672, avec Peter Archer), Laurence (janvier 1684), Anthony (1685, 20 décembre 1689) ; John arbitre avec James Bryan pour la veuve de Luke Archer (novembre 1684).
- Correction : Michael n'a pas sauvé Newtown, confisquée sur son père ; la famille la retrouve avant 1729 par un moyen inconnu.
- [HYPOTHÈSE] Ellen est l'« Helena Knaresborough » de la généalogie de 1777 ; Geoffrey vit peut-être encore en 1700 (« Wife », pas « Widow ») ; Lawrence est Laurent, à Kilkenny en 1683-1684.

> [!NOTE]
> Aucune veuve St Leger ne réclame de douaire en 1700 : rien ne date les morts de 1691 à 1695. Rapport n° 11 complété (9 pages, cinq questions au père). Prochaine piste en ligne : le registre des ventes de 1703, pour savoir à qui Newtown a été vendue.

### Les ventes de 1702-1703 : Newtown n'est pas vendue

Découverte, Piste · Fichiers : EXIL.md §3.7, SOURCES.md §6.9, notes/2026-11-13-rapport-11.md, notes/Rapport-11-Proscrits-rapparees-1691-1696.pdf

- Le registre des ventes de 1703 (*Book of Postings and Sale*) n'est pas numérisé. Ses ventes enregistrées sont résumées dans le quinzième rapport de la commission des archives irlandaises (1825), p. 348-396, sur archive.org.
- [FAIT NÉGATIF] Aucune vente de Ballyfennow, Kilnebole, Fennerstown ou d'un bien de Geoffrey St Leger.
- [FAIT] Les Archer vendus : Coniger (Henry Archer) à Marmaduke Coghill, 9 juin 1703 ; une maison de William Archer, fils de feu Luke Archer, à Stephen Sweet, 23 juin 1703.
- [HYPOTHÈSE] Newtown est restée invendue ou a été récupérée par la famille, ce qui expliquerait Robert St Leger à Fennerstown en 1729.

> [!NOTE]
> Les résumés, tirés des manuscrits de Lodge, ne couvrent que les ventes enregistrées. Pour savoir comment la famille a retrouvé Newtown : les papiers des administrateurs des biens confisqués, à localiser.

## 2026-12-04

### Le dépôt devient public, avec un kit de méthode pour d'autres familles

Dossier · Fichiers : kit-recherche-familiale/, README.md, CLAUDE.md

- Engue décide de rendre ce dépôt public, pour qu'un ami s'en serve pour la recherche sur sa propre famille. Tout y devient lisible : le nom du père d'Engue, le résumé de ses mails, les papiers de famille cités, l'historique complet.
- [FAIT] Vérifié avant : ni adresse mail personnelle, ni numéro de téléphone, ni clé d'API ou mot de passe dans les fichiers et dans tout l'historique (les commits portent des adresses GitHub « noreply »).
- Le dossier `kit-recherche-familiale/` reprend la méthode de cette recherche, sans aucun résultat : guide pour débutant, règles pour Claude, méthode, sources et API testées depuis le cloud, quatre agents, dix demandes types, modèles de rapport et de demande de copie, outils (`archive.py`, `pdf.sh`, `journal.sh`). Il s'installe en le copiant à la racine d'un nouveau dépôt (`GUIDE.md` §4).
- [FAIT] Engue rend le dépôt public et le renomme `recherche-Famille-` : l'API de GitHub répond `"visibility": "public"` pour `Engue75/recherche-Famille-`, et l'ancienne adresse redirige vers la nouvelle. Les liens du kit et de `CLAUDE.md` pointent sur le nouveau nom.

> [!NOTE]
> Le passage en public se fait par Engue dans les réglages GitHub du dépôt (Settings → General → Danger Zone → Change visibility) : une session cloud de Claude n'a pas le droit de modifier ces réglages. Une fois public, des copies peuvent subsister même si le dépôt redevient privé.

### La synthèse pointe sur le dépôt public

Mise à jour · Fichiers : SYNTHESE.md, Grove-Tullaghanbrogue-St-Leger.pdf, en/SYNTHESE.en.md, en/Grove-Tullaghanbrogue-St-Leger.en.pdf, pdf.sh

- La synthèse (française et anglaise) renvoie au dépôt public `Engue75/recherche-Famille-` au lieu de l'ancien dépôt privé « accès sur demande ». Les deux PDF sont régénérés.
- `pdf.sh` marche maintenant aussi en session cloud (Chromium de `/opt/pw-browsers`).

> [!NOTE]
> Fabriqués dans le cloud, les PDF utilisent d'autres polices que sur le Mac et font 9 pages au lieu de 8. Relancer `./pdf.sh` et `en/pdf-en.sh` sur le Mac redonne la mise en page habituelle et met à jour les copies du Bureau.

### Ce qui manquait au dossier, retrouvé dans les anciennes conversations

Nouveau document, Mise à jour · Fichiers : notes/2026-09-30-rapport-1.md, notes/Rapport-1-St-Leger-1597-1746.pdf, notes/img/2026-09-30-*.svg, sources/retour-3-pere-2026-10-07.md, HISTOIRE.md §2.3 et §4.3, EXIL.md

- Inventaire des sept conversations Claude sur la famille (28 septembre au 4 décembre) comparées au dépôt : tout le contenu de recherche y est, sauf quatre points, ajoutés aujourd'hui.
- Le rapport n° 1 en français (« Les St. Leger de Tullaghanbrogue, de Cromwell à la France, 1597–1746 », 30 septembre), qui n'existait ici qu'en anglais : texte repris du document claude.ai d'origine, avec les corrections du 6 octobre sur les Cuffe ; frise et arbre traduits en français ; PDF de 13 pages.
- Le « Retour n°3 » du père (7 octobre), copié mot pour mot dans `sources/`. Ajoutés au dossier : Patrick fils de Thomas et Patrick fils d'Edmund écartés ; le Tableau VIII des oncles, qui date de 1607 la mort du greffier (février 1607-8) ; la patente « du 17 Déc. 1608 » ; Anthony († 1667), sa veuve Lucia Langton et leurs fils Edmond et Bartholomew ; le mariage de Jean-Jacques-Maurice avec Louise-Françoise « Robertston ».
- Les conseils de Bernie Kirwan (7 octobre) pour l'avenir du travail, et l'idée du père d'une version anglaise de la « Bible ».
- [FAIT] Le bail des dîmes de 1574 va à Jasper Horsey, à la suite d'un bail de 1537 à Walter Archer et Nicholl Kranesbrughe (Carrigan, vol. 3, p. 389, relu sur l'image).
- [FAIT NÉGATIF] « Wasseshayes », ancien nom de Sheestown (Carrigan, vol. 3, p. 223), n'a aucun rapport avec les St Leger.

> [!NOTE]
> Les originaux (pièces jointes du père, photos, .odt) restent hors du dépôt, sur le Mac : c'est voulu, le dépôt est public. Rien ne date ni ne source le mariage de Jean-Jacques-Maurice. Le « 1627 » du mail du père du 6 octobre est l'inquisition du 18 janvier 1626-7, déjà au dossier (§4.3).

### Les origines de la famille, et un arbre de toutes les personnes de la recherche

Découverte, Nouveau document · Fichiers : HISTOIRE.md §4.0 et §4.1, SOURCES.md §6.10

- [FAIT] Le plus ancien acte : « Willelmus de Sancto Leodegario » donne l'église St-Nicolas de « Tulachbroc » à l'abbaye St Thomas de Dublin, « pour le salut de mon âme et de mon seigneur, William Marshal », avant 1208 (un témoin, Meiler fitz Henry, est alors justicier d'Irlande). Charte relue sur l'image.
- [FAIT] Vers 1247, au partage de l'héritage des Marshal, « William de St. Leger » doit un fief de chevalier pour « Rosconnyl and Taluchambrok ». Relu sur l'image.
- [FAIT] Un William de St Leger et sa femme Isabel donnent aux moines de Duiske la rivière de leur terre de « Thulachanbroc », vers 1235.
- [HYPOTHÈSE] Un William de St Leger, chevalier, sénéchal de la liberté de Kilkenny vers 1300, époux de Joan Purcell, pourrait être le maillon suivant.
- [LÉGENDE] Robert de Saint-Léger aurait aidé Guillaume le Conquérant à débarquer en 1066 (tradition de la famille du Kent, rapportée par Hasted). Le Domesday ne cite aucun St Leger à Ulcombe en 1086.
- [HYPOTHÈSE] Berceau normand : Saint-Léger, près d'Avranches, proposé par des érudits sans aucun acte.
- [FAIT NÉGATIF] Aucun historien ne relie les St Leger de Tullaghanbrogue à ceux du Kent.
- Arbre généalogique de toute la recherche : 96 personnes, la lignée directe selon la famille et le degré de preuve de chaque lien, sur une page claude.ai privée.

> [!NOTE]
> Trou documentaire de 1247 à 1543 : aucun acte lu ne nomme le seigneur de Tullaghanbrogue entre les deux. Prochaines pièces : le Calendar of Ormond Deeds (en prêt seulement en ligne) et les manuscrits Graves. Le père d'Oliver (Thomas selon la famille, Edmund fitz Patrick selon Carrigan) reste inconnu.

### Rapport n° 12 au père : les origines et l'arbre ; l'arbre lisible sur téléphone

Nouveau document, Mise à jour · Fichiers : notes/2026-12-04-rapport-12.md, notes/Rapport-12-Origines-et-arbre.pdf, notes/img/2026-12-04-*.jpg, HISTOIRE.md §4.0 et §4.1

- Rapport n° 12 (7 pages) : le plus ancien acte (avant 1208) et le partage de vers 1247, reproduits ; le nom, le berceau normand supposé et la légende de 1066 ; le trou de 1247 à 1543 ; l'arbre de la branche aînée en deux images ; ce qui a été ajouté au dossier ; cinq questions au père.
- L'arbre en ligne a maintenant une vue « liste par génération », choisie d'office sur téléphone : la lignée directe en colonne, les autres enfants repliés sous chaque génération, la branche de Newtown à part.
- Précisions de prudence dans HISTOIRE.md : la fin de charge de Meiler fitz Henry en 1208 vient des listes des justiciers, non relues ; Doneraile est à vérifier.

> [!NOTE]
> La page de l'arbre est privée sur claude.ai : Engue doit la partager pour que le père puisse l'ouvrir. Les questions du rapport portent surtout sur les générations de 1774 à aujourd'hui, le plus grand vide de l'arbre.


## 2026-12-07

### Retour du père sur 1690-1696 : l'Anthony de 1690 était un cambrioleur de Londres

Découverte, Correction, Nouveau document, Dossier · Fichiers : EXIL.md §3.8, notes/2026-12-07-rapport-13.md, notes/docx.sh

- Rattrapage des deux derniers retours du père (13 et 16 novembre), restés sans réponse : son récapitulatif « Que sont-ils devenus ? » et son arbre de la branche de Tullaghanbrogue de 1641 à 1696, rangés avec toutes les pièces jointes d'octobre et de novembre.
- [FAIT] Les papiers d'État anglais de 1690 que citent les oncles visent un « Anthony St. Leger » accusé d'avoir cambriolé la maison de Lord Overkirk à Londres, pas Anthony de Kilkenny.
- [FAIT] Le « Captain St. Leger » recherché pour haute trahison en août 1690 n'a ni prénom ni régiment ; [HYPOTHÈSE] ce n'est pas John, déjà en France.
- [FAIT] La dalle de la branche de Ballyfennon à St Canice (James † 1597) ; à Burnchurch, une famille Nowlan alliée. [HYPOTHÈSE] Le « John Sallinger » mort vers 1860 serait le fils de Patrick et de Mary Nowlan.
- Rapport n° 13 au père, en PDF et en Word, avec le rapport n° 11 en Word comme il le demandait.

> [!NOTE]
> Trois sources du père ne se lisent pas en ligne : Analecta Hibernica n° 22, Burtchaell (1888) et le manuscrit Graves 2081. Les photocopies des oncles sont demandées, ainsi que les pages de D'Alton sur les rapparees.

### Deux actes de Lodge lus sur l'image : Fennerstown en 1639, et un autre George St Leger en 1609

Découverte · Fichiers : sources/lodge-patentes-1607-1639.md §7 et §8, EXIL.md §3.8

- [FAIT] Le 10 avril 1639, James St Leger reçoit de la Couronne « Tenorstowne, alias Ballyfenon, Killnebolt, Killbrenin, Lisdonin, & Gortglogh » : c'est Fennerstown, la terre de la branche de Newtown.
- [FAIT] Le 14 juin 1609, Edmund St Leger de Tullaghanbrogue et un « George St Leger of Kilkenny, Merchant » vendent ensemble une moitié de Dowganston (Carlow). Ce George n'est pas le fils d'Edmund, qui n'a alors que 6 ans.
- [HYPOTHÈSE] L'« Anthony St. Leger fitz George » proscrit en 1696 pourrait donc être le fils de ce George marchand, de la branche de la ville, plutôt que de George de Tullaghanbrogue.
- Recherches du jour sans résultat nouveau : le registre des actes de Dublin (1708-1850, toutes les formes du nom) ne donne que le contrat de mariage de Robert de Fennerstown (1729) ; le Virtual Record Treasury ne donne rien pour 1688-1700 ni pour Burnchurch ; Gallica bloque désormais cette machine.

> [!NOTE]
> La seconde lecture du « fitz George » ne détruit pas la filiation de la famille, mais elle montre qu'elle repose sur un prénom porté par au moins deux George à Kilkenny. Une pièce qui nomme le père d'Anthony, ou le grand-père de John, reste à trouver.

### Dans le Chrome d'Engue : 24 actes Ormond à Dublin, et les dossiers St Leger de la BnF

Découverte, Source · Fichiers : HISTOIRE.md §4.1, SOURCES.md, EXIL.md §3.3 et §3.6

- [FAIT] Le catalogue de la Bibliothèque nationale d'Irlande décrit 24 actes originaux des St Leger dans les archives des Ormond, de 1235 à 1613. Ils comblent le vide de 1247-1543 : William donne des terres de Rosconnell à son fils James en 1317, un John St Leger en 1333 et 1366, un Henry en 1428, Edmund et Oliver Sentleger louent Rosconnell aux Bergyn et aux Mac Gillepatrick de 1500 à 1537.
- [FAIT] En 1613, le maire de Kilkenny reçoit l'ordre d'enquêter sur les biens d'un « James St. Leger » mort. [HYPOTHÈSE] James de Ballyfennon ou un homonyme.
- [FAIT] Le répertoire d'Ulysse Robert (BnF) donne les dossiers « Saint-Léger » du Cabinet des titres : Pièces originales 2760, Dossiers bleus 388, Nouveau d'Hozier 206, Chérin 183. La cote ND 206 donnée par le père est la bonne. Gallica bloque l'adresse d'Engue, même dans son navigateur.
- [FAIT] À Kew, le catalogue confirme John St Leger parmi les officiers français pris en Écosse en 1746 (SP 36/85 à 36/161). La recherche anglaise sur toutes les graphies (Sellinger, Sentleger, Sallinger, Leidger…) n'ajoute aucun St Leger de Kilkenny.

> [!NOTE]
> Les actes Ormond se lisent en entier dans le *Calendar of Ormond Deeds* de Curtis, ou sur place à la NLI (salle des manuscrits). JSTOR (Analecta Hibernica n° 22) demande un compte gratuit qu'Engue doit créer.

### Recherche française sur toutes les graphies : Louis-Justin élève du génie en 1793

Découverte · Fichiers : EXIL.md §3.6

- [FAIT] L'*État militaire de France* de 1793 nomme « Saint-Léger (Louis-Justin-Joseph de), détaché à Saint-Omer », élève sous-lieutenant de l'École du génie de Mézières.
- [À VÉRIFIER] Le même volume cite un sous-lieutenant « Saint-Léger (Michel) » au 87e régiment, l'ancien régiment irlandais de Dillon. Personne ne le connaît dans la famille.
- Rien d'autre dans les livres imprimés lus (Lart, O'Hart, Chaix d'Est-Ange, La Chenaye-Desbois, États militaires de 1758 à 1793).

> [!NOTE]
> Les archives françaises en ligne (Archives nationales, catalogue de la BnF) ne se lisent pas par programme : la suite passe par le navigateur d'Engue.

### Analecta Hibernica n° 22 lu : les cinq St Leger proscrits et Michael admis à Limerick

Découverte, Source · Fichiers : EXIL.md §3.8, notes/2026-12-07-rapport-13.md

- [FAIT] La liste des proscrits pour haute trahison en Irlande publiée par Simms (1960) nomme « Anthony St Leidger, gent » (ville de Kilkenny), « Geoffrey St Leidger, Newtowne » et son fils « James St Leidger FitzJeffery », « Geoffrey St Leidger, Dysort » et « Patrick St Leidger, Tullaghane ».
- [FAIT] Michael St Leger de Fennerstown est admis au bénéfice des articles de Limerick le 17 mai 1692 : c'est la date que donnait le père.
- [FAIT] Ni John, ni Laurent, ni aucun St Leger en 1694. Patrick et Geoffrey de Dysart sont dans deux listes différentes.
- Registres paroissiaux : le Pas-de-Calais est hors ligne (changement de site) ; à Lille, les registres de Saint-Sauveur en ligne sautent de 1715 à 1737, donc pas de baptême de Jean-Bertin (1724).
- Rapport n° 13 complété avec tout cela avant l'envoi au père.

> [!NOTE]
> Lu dans le navigateur d'Engue, sur son compte JSTOR gratuit (une des dix lectures du mois).

### Le texte complet des actes Ormond : quatre générations de seigneurs, et l'échange de Loughill avant 1589

Découverte, Source, Correction · Fichiers : sources/actes-ormond-curtis.md, HISTOIRE.md §4.1 et §4.7, SOURCES.md

- [FAIT] Les six volumes du *Calendar of Ormond Deeds* de Curtis (1932-1943) sont en PDF libre sur le [site de l'Irish Manuscripts Commission](https://www.irishmanuscripts.ie/digital/Calendar%20of%20Ormond%20Deeds%20Vol.%20I.%201172-1350/Calendar%20of%20Ormond%20Deeds%20Vol.%20I.%201172-1350.pdf) (ici le vol. I). Le texte de presque tous les actes St Leger de la NLI y est, avec une quarantaine d'autres mentions : relevé complet dans `sources/actes-ormond-curtis.md`.
- [FAIT] Le 20 novembre 1550, Patrick Sentleger de Tullaghanbrogue expose sa filiation devant la Chancellerie : son arrière-grand-père Patrick, puis Edmund, puis Oliver, puis lui (relu sur l'image).
- [FAIT] En 1543-1544, James de Ballyfennon prouve la possession de son grand-père Patrick et de son père William ; témoigne Katherine St Leger, veuve, 90 ans, fille de Patrick. Un « Patrick Sieger alias de sancto Leodegario, principal of his nation » est à Burnchurch en 1494.
- [FAIT] Tullaghanbrogue est un demi-fief de chevalier qui doit 20 shillings de service royal vers 1400 ; vers 1413, ils sont payés par un Richard St Leger. William de St Leger est sénéchal de Kilkenny en 1312.
- [FAIT] Entre 1589 et 1593, des tenanciers d'Ormond déposent que le comte tient Loughill « accordinge the exchannge past betwene his lordship and St. Leger » : les fines de 1611 confirment un échange déjà fait.
- Corrections : la « donation » de 1550 est un bail de cinq ans à James St Leger, vicaire de Knocktopher ; le bail de 1576 est fait à Patrick St Leger « of Kilkenny ». [HYPOTHÈSE] L'acte daté de 1333 a les mêmes témoins que celui de 1428 : il serait de 1429.

> [!NOTE]
> Restent à lire en entier les actes de 1604, 1611 et 1613 (D. 3411, D. 3488, D. 3547), postérieurs à Curtis : seule une copie demandée à la NLI les donnera. Les pages des volumes de Curtis qui citent les St Leger sont réunies dans « Pièces jointes » sur le Bureau.

### Rapport n° 14 au père : les actes Ormond, et le Patrick « de Kilkenny » identifié

Nouveau document · Fichiers : notes/2026-12-07-rapport-14.md, notes/Rapport-14-Actes-Ormond-1282-1603.pdf, notes/img/2026-12-07-ormond-*.jpg, HISTOIRE.md §4.1, sources/actes-ormond-curtis.md

- Rapport n° 14 au père, en PDF et en Word : les actes Ormond de Curtis, avec cinq extraits de pages (Richard vers 1413, l'acte de 1428, les témoins de 1544, le décret de 1550, l'échange de Loughill).
- [HYPOTHÈSE forte] Le Patrick St Leger « of Kilkenny » de Curtis (1576-1603), receveur du comte en 1595 et clerc de la couronne du comté en 1596, est le greffier de Carrigan : second fils de James de Ballyfennon, mort le 21 février 1607-8. Ce n'est pas le Patrick de Tullaghanbrogue de 1550.

> [!NOTE]
> Questions posées au père : le livre des oncles donne-t-il la suite Patrick → Edmund → Oliver → Patrick, ou une Katherine St Leger ? Le Richard de 1413 et le Henry de Kilkenny de 1428 lui disent-ils quelque chose ?

### Mathieu et Marie-Louise Dubois dans les registres : FamilySearch, et les tables de Lille

Découverte, Source · Fichiers : EXIL.md §3.1

- [FAIT, index] FamilySearch (compte gratuit d'Engue) : mariage de Jean Bertin St Leger, fils de Mathieu et de Marie Louise Dubois, avec Marie Françoise Josephe Courtin, Saint-Omer, 12 novembre 1771. Les parents donnés par Carrigan et Pattou sont dans un acte.
- [FAIT, index] Sépultures à Saint-Omer d'Antoine « de Leger » (16 mai 1747, la date de Pattou) et de Marie Louise Dubois, veuve de Mathieu (29 mars 1774, 82 ans).
- [FAIT, index] Enfants de Mathieu : Richard Magloire (Arras, 1726), Bregitte Christine (Condé, 1732), Marie (inhumée à Lille, 1736), Guillaume Joseph (Lille, 1737, futur parrain de Louis-Justin). Les villes suivent les garnisons de Pattou.
- [FAIT, index] Jean Jacques Maurice St Leger et Louise Isabelle Françoise Robertson ont une fille à Saint-Omer en 1800 : la « Robertston » du père.
- [FAIT] Les tables des baptêmes de six paroisses de Lille (Saint-André, Sainte-Catherine, Saint-Étienne, Madeleine, Saint-Maurice, Saint-Pierre) n'ont pas Jean-Bertin en 1724 ; Saint-Sauveur, sa paroisse selon Pattou, manque en ligne de 1716 à 1736.

> [!NOTE]
> Index seulement : les images des actes ne s'affichent pas, et le Pas-de-Calais a ses registres hors ligne. Lille a une famille Saintleger locale (1655-1792), sans lien connu. Le Richard de Pattou (né en 1710) ne peut pas être fils de Mathieu ; le Richard Magloire de 1726 pourrait être le Richard de Fontenoy (hypothèse).

### Rapport n° 1 en Word, mis en page pour être annoté

Nouveau document · Fichiers : notes/Rapport-1-St-Leger-1597-1746.docx, notes/2026-09-30-rapport-1.md

- Version Word du rapport n° 1, tirée de `notes/2026-09-30-rapport-1.md` (texte à jour des corrections du 6 octobre) : couverture au blason, sommaire, une partie par page, étiquettes de certitude en couleur dans les tableaux, frise et arbre en images. 20 pages, fichier validé.
- Elle sert au père pour annoter avec le suivi des modifications de Word.

> [!NOTE]
> Aucune découverte nouvelle : même contenu que le PDF. Si le rapport en Markdown change, le Word est à refaire.

### La fouille profonde : nouvelle méthode et premier chantier 1690-1696

Dossier, Nouveau document · Fichiers : fouille/, .claude/agents/fouilleur.md, notes/2026-12-07-methode-fouille.md

- Nouvel agent `fouilleur` (copié dans le kit) : lire autour de chaque mention, suivre le réseau des proches, remonter les notes des historiens, lire le camp d'en face, relire les silences, et balayer toutes les API et tous les textes intégraux avec chaque forme du nom et chaque lieu-surnom. Décision d'Engue : toute recherche passe désormais par lui.
- Carnet `fouille/` : carte de couverture (niveau de lecture de chaque source pour 1690-1703), réseau (Archer, Knaresborough, Lee, Meagh, Rothe, Baron…), notes à remonter.
- Note n° 15 au père (PDF et Word) : la méthode, ce que deviennent ses sources surlignées du récapitulatif 1690-1696, les pièces à demander.
- Trois fouilles lancées : justice et confiscations 1690-1696 ; Kilkenny après 1696 (cautions des prêtres de 1704, convertis, testaments) ; le passage en France.

> [!NOTE]
> Pistes nouvelles à tester : les « cinq prêtres » de Patrick pourraient être des cautions de l'enregistrement des prêtres de 1704 (hypothèse) ; l'enquête du 25 avril 1694 reste sans source identifiée.

### Pilote 1690-1696 : cinq fouilles, les cinq prêtres de Patrick, la procédure « outre-mer » de 1696

Découverte, Correction, Nouveau document · Fichiers : fouille/rapports/, notes/2026-12-07-demande-shd.md

- [FAIT, relu sur l'image] Liste imprimée des prêtres enregistrés en juillet 1704 ([archive.org](https://archive.org/details/bim_eighteenth-century_a-list-of-the-names-of-t_1705/page/n76/mode/1up), fol. 37-38) : « Patrick St. Leger of the City of Kilkenny, Merchant » est caution à 50 livres de cinq prêtres (Ryan, Headen, Michael Phelane, Martin Archer, Marcus Shee), soit 250 livres, la somme de la tradition familiale. C'est une caution de bonne conduite, pas un parrainage.
- [FAIT, relu sur l'image] 17e rapport du Deputy Keeper (1885), p. 16-18 ([archive.org](https://archive.org/details/op1251609-1001)) : commission du 24 février 1696 pour rechercher les personnes « in rebellion in parts beyond the sea » ; enquêtes de Kilkenny le 6 mars 1696 ; proclamation de la ville de Kilkenny le 6 novembre 1696 (date de la proscription d'Anthony). Les proscriptions de 1691 sont du 20 avril (comté, Gracetown) et du 21 avril (ville, Tholsel).
- Correction : aucune enquête du 25 avril 1694 à Kilkenny dans les sources lues ; les cinq St Leger sont proscrits en avril 1691.
- [FAIT, relu sur l'image] Chichester House (1701), lu dans le navigateur d'Engue : Anthony St Leger témoin de deux actes de la famille Rothe, à Kilkenny (29 novembre 1685, maison de pierre d'Edward Cadan) et en 1689 (succession de John Roth, ancien propriétaire Michael Roth).
- Fouilles C, D, E : rien sur la traversée des orphelins ni sur le sort d'Anthony après 1696 ; loi de 1695-1696 contre l'envoi d'enfants à l'étranger (7 Guillaume III c. 4, OCR seulement) ; pas de contrôle de troupes avant 1716 au SHD : demande préparée sur la correspondance de la Guerre (GR A1 1285, 1329…).

> [!NOTE]
> [HYPOTHÈSE forte] En mars 1696, Anthony était tenu pour réfugié outre-mer, pas pour mort ; les enquêtes elles-mêmes ont brûlé en 1922. L'identité du proscrit « fitz George » avec le grand-père des orphelins (fils de Geoffroy en 1777) reste à prouver.

### Chichester House lu en entier : la liste des St Leger est complète

Vérification · Fichiers : fouille/rapports/2026-12-07-chichester-lu-en-entier.md, notes/img/2026-12-07-chichester-*

- Engue a téléchargé les deux exemplaires numérisés de la liste des réclamations de 1700 ([4GhZ](https://books.google.com/books?id=4GhZAAAAYAAJ), annoté à la main ; [m2NZ](https://books.google.com/books?id=m2NZAAAAYAAJ), sans annotation). Les deux ont été lus en entier, avec toutes les formes du nom et tous les lieux-surnoms, et chaque mention a été relue sur l'image.
- [FAIT NÉGATIF] Le livre ne contient que les dix entrées St Leger déjà relevées le 13 novembre (rapport n° 11) : pas d'entrée cachée derrière la limite de 10 résultats de Google Books. Aucune mention de Tullaghanbrogue, de Dysart ni des formes « Sentleger » ou « Sellinger ».
- [FAIT, relu sur l'image] Les décisions manuscrites de l'exemplaire annoté : « Dismist » pour Martin St Leger (n° 3094) et pour Ellen, femme de Geoffrey (n° 3097) ; Margaret Archer est admise « as to Closhduff » dans l'arbitrage de John St Leger (n° 2628).

> [!NOTE]
> Ces décisions sont l'annotation d'un seul exemplaire. L'édition de l'Irish Manuscripts Commission (2025) dirait si ce sont des décisions finales.

### Nouvel arbre de la famille, avec les trouvailles en rouge

Nouveau document · Fichiers : arbre/construire.py, arbre/arbre.html, arbre/Arbre-St-Leger.pdf

- Arbre refait à partir de l'arbre du père (1641-1696) et de celui du 4 décembre, mis à jour avec les trouvailles jusqu'au 7 décembre : 53 personnes en trois planches (les origines 1200-1597, Tullaghanbrogue 1597-1696, la France 1696-aujourd'hui), plus la liste des dix trouvailles qui changent l'arbre.
- Code de lecture : case rouge = personne trouvée par la recherche (19) ; point rouge = fait nouveau sur une personne déjà connue (15) ; or = lignée directe ; trait plein = lien écrit dans une archive, tirets = famille ou à vérifier, pointillés = hypothèse ou générations inconnues.
- Page sur [claude.ai](https://claude.ai/artifact/TUXh8k6YPvz7NZu2vEbifE) (privée) et PDF A3 de 4 pages sur le Bureau (n° 17).

> [!NOTE]
> Les statuts restent ceux du dossier : la lignée directe après 1597 et la plupart des liens en tirets viennent de la famille. Le lien entre le Patrick de 1494 et les deux branches est une hypothèse, dessinée comme telle.

### Rapport n° 18 au père : le pilote 1690-1696 vérifié sur les pages

Nouveau document, Découverte, Correction · Fichiers : notes/2026-12-07-rapport-18.md, EXIL.md §3.9, fouille/rapports/

- Les cinq fouilleurs (justice, Kilkenny, passage en France, traversée vue de France, Chichester House) ont fini leur seconde passe. Les faits clés ont été relus sur les pages par une seconde lecture.
- [FAIT, relu sur l'image] « Witness, Pat. St Leger » au testament de Martin Archer, de la ville de Kilkenny, le 13 mai 1729 ([Lawrence-Archer 1867, p. 230](https://archive.org/details/jstor-25502697/page/n18/mode/1up)).
- [FAIT, relu sur l'image] John Nowlan, co-caution de Patrick en 1704, est sur la liste des citoyens de Kilkenny proscrits en 1690-1696 avec les deux Anthony St Leger ; Patrick n'y est pas ([Carrigan, vol. 3, p. 46](https://archive.org/details/historyantiquiti0003revw/page/n71/mode/1up)).
- [FAIT, relu sur l'image] En mars 1696, Michael Roth a fait passer en France et en Flandre les biens de son oncle ([CSPD 1696, p. 107](https://archive.org/details/calendarofstatep02grea_2/page/n158/mode/1up)) : c'est le cercle des actes que signait Anthony St Leger en 1685 et en 1689.
- [FAIT, relu sur l'image] Murtagh (Old Kilkenny Review, 1993) : le régiment de Richard Butler, où sert un officier St Leger, est dissous à son arrivée en France en 1690, et les officiers sont renvoyés en Irlande.
- [FAIT, relu sur l'image] Fontenoy : O'Callaghan donne un capitaine « St. Leger » tué dans le régiment de Roth, mais sans prénom.

> [!NOTE]
> Le rapport porte le n° 18 : le n° 16 est la synthèse du 7 décembre, le n° 17 l'arbre de la famille.

### L'arbre en anglais

Nouveau document · Fichiers : arbre/textes-en.json, arbre/construire.py, en/arbre-en.html, en/St-Leger-Family-Tree.pdf

- Version anglaise de l'arbre, même mise en page : page sur [claude.ai](https://claude.ai/artifact/5Lp8NJRMshNiVVmnt7ooQx) (privée) et PDF A3 dans « English version » sur le Bureau (n° 17).
- Fabrication : `LANGUE=en python3 arbre/construire.py --pdf`. Les textes anglais sont dans `arbre/textes-en.json` ; le script s'arrête si un texte français de l'arbre n'a pas de traduction.

> [!NOTE]
> Toute modification de l'arbre français (`PLANCHES` dans `construire.py`) doit être reportée dans `textes-en.json`, puis les deux versions refaites et republiées.

## 2026-12-08

### La généalogie Pattou relue : preuves de 1783, « exécutions », lignée médiévale

Correction, Découverte, Piste · Fichiers : EXIL.md §3.10, HISTOIRE.md §4.1, fouille/rapports/2026-12-08-F, -G, -H

- [FAIT] Pattou tient sa compilation d'un document « établi par un membre de sa famille » ([PDF](http://racineshistoire.free.fr/LGN/PDF/Saint-Leger.pdf), p. 1) : après 1600, il recopie les papiers de la famille et ne les confirme pas.
- [FAIT NÉGATIF] Aucune exécution attestée pour James (1691) ni pour Michael (1695) ; Michael est admis aux articles de Limerick le 17 mai 1692 (*Analecta Hibernica* n° 22).
- [FAIT, relu sur l'image] Un seul « Saint-Léger (Saint-Omer), 1787 » dans le catalogue des preuves de La Roque et Barthélemy ([vue 29](https://archive.org/details/cataloguedespreu00laro/page/n29/mode/1up)) ; la cote « Nouveau d'Hozier 206 » de Pattou vise une autre famille (Laonnois).
- Nouvelle source : Brooks, *Knights' Fees* (1950), sur le fief St Leger d'Obargy et de Tullaghanbrogue. Lignée 1247-1543 de Pattou : noms en partie confirmés (1317, 1366, 1385, 1413, 1428, 1494), deux points contredits, mariages et rattachement au Sussex introuvables.

> [!NOTE]
> À ouvrir à la main : le répertoire de Geoffray (1894). À demander : Genealogical Office de Dublin (pièce Hawkins du 24 février 1783), et au père le texte exact de l'acte « James condamné en 1695 ».

### Rapport n° 19 au père : la généalogie Pattou relue

Nouveau document · Fichiers : notes/2026-12-08-pattou-relu.md, notes/Rapport-19-Pattou-relu.pdf

- Synthèse des trois vérifications du jour (preuves de 1783, exécutions de 1691 et 1695, lignée 1247-1543), avec le tableau des verdicts. PDF de 4 pages sur le Bureau (n° 19).

> [!NOTE]
> Le document est prêt à joindre au prochain mail au père.

### Sommaire des 7 et 8 décembre

Nouveau document · Fichiers : notes/2026-12-08-sommaire.md, notes/Sommaire-7-8-decembre.pdf

- Sommaire des rapports n° 13 à 19 au format des rapports (5 pages), avec une partie détaillée sur les deux orphelins (1695-1696) : la loi de 1695, le grand-père Anthony « outre-mer », le réseau Rothe, les corsaires de Brest et de Saint-Malo, l'arrivée au régiment de Lee. PDF sur le Bureau (n° 20). Remplace la première version d'une page, jugée trop courte.

> [!NOTE]
> Résumé seulement : chaque point renvoie à son rapport, où se trouvent les sources.

### Le texte de Bernard de Saint-Leger (1972) sur les origines

Nouveau document, Vérification · Fichiers : fouille/rapports/2026-12-07-F-bernard-1972-origines.md, SOURCES.md, notes/img/2026-12-08-mabille-1038-villa-pari.jpg

- Engue a trouvé sur [stleger.info](https://www.stleger.info/les72StLeger/region4/78.familledesaintleger.htm) « Robert de Saint-Léger et le pays d'Yvelines », écrit par Bernard de Saint-Leger en juin 1972 (Prix de l'Yveline). L'auteur écrit « notre famille » et cite la généalogie de Molloy comme « archives familiales ». Sa thèse : le compagnon de 1066 viendrait de Saint-Léger-en-Yvelines, et non de Normandie.
- [FAIT, relu sur l'image] La charte de 1038-1040 qu'il cite existe : « S. Rotberti de Villa Pari vel de Sancto Leodegario », parmi les témoins de Gelduin, vicomte de Chartres ([Cartulaire de Marmoutier pour le Dunois, Mabille 1874, ch. XXI, p. 22](https://archive.org/details/cartulairedemar00abbegoog/page/n95/mode/1up)).
- Le fouilleur a relu les cinq chartes citées. « Gruyer », « Vilpair » et « vassal de Gilduin » sont des déductions de Bernard. Le lien entre ce Robert de Chartres et celui de 1066 n'est prouvé par aucune source. Deux notes du texte sont à corriger (Salzmann est en fait Ellis ; la duchesse de Cleveland ne dit pas « ridicule »).
- La BnF conserve *Les Saint Léger à travers l'histoire*, par Maurice et Bernard de Saint Leger (Jarrie, 1989 et 1991, 566 p.) : peut-être le livre des oncles.

> [!NOTE]
> Pattou (2023) reprend cette thèse comme un fait : ses générations du XIe siècle ne sont donc pas une source indépendante.

### La pièce Hawkins de 1783 retrouvée, et une branche restée à Dublin

Découverte · Fichiers : EXIL.md §3.11, fouille/rapports/2026-12-07-F0-navigateur-burtchaell-genealogical-office.md, -F1-, -F2-, -F3-

- Trois fouilleurs ont cherché des voies d'accès aux sources bloquées ; plusieurs s'ouvrent dans le Chrome d'Engue (Google Books, catalogue de la NLI, HathiTrust, FamilySearch). British History Online pose un CAPTCHA, Gallica aussi : non contournés.
- [FAIT, relu sur l'image] Genealogical Office, GO MS 165, p. 379-380 ([NLI](https://catalogue.nli.ie/Record/vtls000530399)) : l'arbre de « Captn. John St. Leger Knight of Saint Louis now of St. Omer », de Geoffry de Newtown à Louis-Justin et Jean-Jacques-Maurice, certifié par William Hawkins, roi d'armes d'Ulster, à Dublin le 24 février 1783. Une note au crayon plus tardive : « This Geoffrey had no son named Anthony ».
- [FAIT, relu sur l'image] *Registered Pedigrees* vol. 22, p. 141-142 ([NLI](https://catalogue.nli.ie/Record/vtls000530603)) : arbre de 1847 d'une branche de Dublin. Il donne à John de Newtown et Helen Leigh deux fils restés en Irlande, John de Kilkenny (testament du 1er décembre 1737) et Richard.
- [FAIT] Burtchaell (1888), lu en vue intégrale : mariage de George St Leger de Tullaghanbrogue avec Margaret Rothe en 1621 (p. 30) ; Ellen Meagh « married —— St. Leger » (p. 77). Aucun « Patrick Salinger, 1702 » dans le livre.
- [FAIT] Martin St Leger de Kilkenny, « Clke », converti en 1704 (Convert Book) ; index des Convert Rolls : Martin, 5 décembre 1712.
- [FAIT NÉGATIF] Louis-Justin absent de Geoffray (1894) ; aucun St Leger irlandais dans les papiers d'État 1694-1697 ni dans les volumes du registre des actes publiés par l'IMC.

> [!NOTE]
> Aucun des deux arbres ne nomme George ni Tullaghanbrogue. [HYPOTHÈSE] Le John de 1737 serait un frère de Mathieu et d'Antoine ; son testament et celui d'Henry Meagh sont les prochaines pièces à chercher. Demander au père la source de « Patrick Salinger, 1702 ».

### Le livre de 1989-1991 : pas en ligne ; « baron de Tullaghane » en 1947

Vérification · Fichiers : fouille/rapports/2026-12-08-G-livre-1989-en-ligne.md

- [FAIT] *Les Saint Leger à travers l'histoire*, par Maurice et Bernard de Saint Leger (Jarrie) : tome 1 en 1989 (VI-566-79 p.), tome 2 en 1991 (220-XXIV p.) ([BnF, tome 1](https://catalogue.bnf.fr/ark:/12148/cb350584484) ; [tome 2](https://catalogue.bnf.fr/ark:/12148/cb35511711z)). [FAIT NÉGATIF] Aucune version en ligne, ni entière ni en extraits (archive.org, Open Library, Google Books, HathiTrust, Calameo, Scribd, stleger.info). Le père d'Engue en a un exemplaire.
- [FAIT] [stleger.info](https://www.stleger.info/annonces/fourretout34.htm) : parmi les enfants de Justin Maurice de Saint Léger (1829-1896), « Henri Edouard de Saint Léger 1876-1947 baron de Tullaghane ». Le nom du lieu irlandais était donc encore porté dans la branche française au XXe siècle.

> [!NOTE]
> [HYPOTHÈSE] Justin Maurice est peut-être le « Monsieur Jean Maurice de St. Leger, Paris » qui a fourni le pedigree publié par Carrigan (vol. 3, p. 203).

### Rapport n° 20 au père : les registres de Dublin

Nouveau document · Fichiers : notes/2026-12-08-registres-de-dublin.md, .gitignore

- Le certificat d'Ulster du 24 février 1783, la note au crayon contre Geoffry, l'arbre de la branche de Dublin (1847), Burtchaell et Martin St Leger, avec les trois images des registres. PDF de 5 pages sur le Bureau (n° 21).

> [!NOTE]
> Les images de la Bibliothèque nationale d'Irlande (droits de reproduction) restent hors du dépôt public : `notes/img-nli/` et le PDF de ce rapport sont exclus par `.gitignore`. Seul le texte est publié.

### Synthèse des 7 et 8 décembre (n° 22)

Nouveau document · Fichiers : notes/2026-12-08-synthese.md, notes/Synthese-8-decembre-2026.pdf

- Synthèse pour le père des rapports n° 18 à 21 et du sommaire n° 20, avec ce qui a été trouvé depuis : Chichester House lu en entier, Patrick témoin en 1729, John Nowlan proscrit, le texte de Bernard de Saint-Leger (1972), le livre de 1989-1991 et le « baron de Tullaghane » de 1947. PDF de 8 pages et Word, sur le Bureau sous le n° 22.

> [!NOTE]
> Aucune découverte nouvelle dans ce document : il reprend des faits déjà au journal.

### Perdus entre la France et les îles Britanniques (1690-1700)

Piste, Découverte · Fichiers : EXIL.md §3.12, fouille/rapports/2026-12-08-I, -J

- [FAIT NÉGATIF] Aucun St Leger de Kilkenny dans les inventaires de la Guerre, de la Marine et des Affaires étrangères (1690-1700), ni parmi les Jacobites revenus de France sans licence (CSPD 1693-1697).
- [FAIT] Revenir de France sans licence est haute trahison en Angleterre dès 1696, et doit être déclaré en Irlande avant 1698 : un retour de John en 1694 aurait été clandestin.
- [FAIT] Des enfants traversaient avec les prisonniers échangés (février 1692) ; un paquebot venu de Brest se brise à Kenmare en novembre 1690.
- [FAIT] Les registres catholiques de Kilkenny commencent en 1754 : la naissance de Mathieu et la sépulture de John ne reposent sur aucun registre.

> [!NOTE]
> Les pièces décisives ne sont pas indexées par nom : SHD A1 1081-1083 (Irlandais réfugiés en France, 1691), AN Marine B3 (ports de Brest et Saint-Malo), amirauté de Saint-Malo (AD 35, 9 B), registres de Brest 1690-1696 en ligne, à feuilleter.

### Rapports n° 19 et 20 corrigés : la pièce Hawkins est déjà retrouvée

Correction · Fichiers : notes/2026-12-08-pattou-relu.md, notes/2026-12-08-sommaire.md, EXIL.md §3.10

- Les deux rapports demandaient la pièce du roi d'armes Hawkins (24 février 1783) au Genealogical Office de Dublin. Elle avait été retrouvée et lue le même jour dans une autre session (GO MS 165, p. 379-380, EXIL.md §3.11). Texte corrigé, PDF refaits sur le Bureau.

> [!NOTE]
> La pièce certifie la chaîne de 1777 sur les pièces de Jean-Bertin : ce n'est pas une preuve indépendante, et une note au crayon y conteste le premier maillon.

### Livre des proscriptions, licences de retour, Kew, Trésor anglais, Écosse : un seul nom, « Joffry St. Leger »

Vérification, Découverte · Fichiers : fouille/rapports/2026-12-08-K-outlawries-licences-kew.md, fouille/rapports/2026-12-08-K2-tresor-ecosse-navigateur.md, notes/img/2026-12-08-nai-priv67-2459-f51-joffry.jpg

- [FAIT, relu sur l'image] Le « Book of Outlawries », TCD MS 744, est l'ancien N.1.3 édité par Simms dans *Analecta Hibernica* n° 22 (Abbott, catalogue de 1900, p. 124) : pas de second témoin. Restent à lire les grâces (f. 140v-186v) et les concessions (f. 197v-226), sur rendez-vous à Trinity.
- [FAIT NÉGATIF] Licences de retour et redditions de 1697-1698 : aucune trace nominative dans le Virtual Record Treasury ni dans SP 63/360 (Kew). Les originaux, s'ils survivent, sont aux Archives nationales d'Irlande (salle de lecture).
- [FAIT] À Kew, les registres manuscrits cités par le calendrier sont SP 44/344, 345 et 346 (1693-1697), non numérisés : lecture sur place ou recherche payée.
- [FAIT NÉGATIF, lu dans Chrome] Comptes du Trésor anglais 1689-1700 (BHO, vol. 9-15) : le seul « Anthony St Leger » est l'homme de Londres déjà écarté (primes de 1695 et 1697). Conseil privé d'Écosse 1692-1700 (SPCR) : aucune forme du nom.
- [FAIT, relu sur l'image] Archives nationales d'Irlande, [PRIV/67/M/2459, f. 51](https://by2022-prod.adaptcentre.ie/loris/NAI_PRIV0067_M_2459_0051.jpg/full/1500,/0/default.jpg), « Cases of Remainders in the Crowne » (1697-1698 selon le catalogue) : « Joffry St. Leger Com Kilkenny », dans la liste de ceux « who are left in upon remainders ».

> [!NOTE]
> [HYPOTHÈSE] C'est Geoffrey de Newtown, dont Chichester House montre le règlement de 1683 (douaire d'Ellen, substitution au profit de Martin). Le volume entier (212 vues) reste à lire autour.

### Les deux orphelins : Mathieu à Culloden dans une source indépendante, une compagnie « St. Leger » en 1729 et 1737

Découverte, Piste · Fichiers : EXIL.md §3.13, fouille/rapports/2026-12-08-K-antoine-1696-1747.md, fouille/rapports/2026-12-08-L-mathieu-1695-1746.md, fouille/rapports/2026-12-08-M-arrivee-ports-1695-1696.md, fouille/rapports/2026-12-08-N-irlande-testaments-1720-1740.md

- [FAIT] Base *Jacobite Officers* de Glasgow ([copie Wayback](https://web.archive.org/web/20250620161627/https://www.gla.ac.uk/schools/critical/research/researchcentresandnetworks/robertburnsstudies/ourresearch/jacobiteofficersdatabase/thedatabase/s/)) : « ST LEGER, Mathieu. Captain, Artillery, Picquets. K, Culloden. Source: MR » (Livingstone, *Muster Roll*, 1984). Première confirmation hors des papiers de famille.
- [FAIT] Une compagnie « St. Leger » au régiment de Lee en 1729 et à Bulkeley en 1737 (Ó hAnnracháin 1999 ; base *Irish in Europe*). [HYPOTHÈSE] Le capitaine est Antoine ; aucun prénom dans les registres.
- [FAIT] Les orphelins de soldats n'étaient pris qu'à partir de 14 ans (Ó hAnnracháin, p. 3). [HYPOTHÈSE] La croix de Saint-Louis attribuée à Antoine pourrait être celle de Jean-Bertin.
- [FAIT, relu sur l'image] Carrigan, vol. 3, p. 202-203 : testaments de Robert (1730) et de John de Kilkenny (1737), qui nomme sa sœur Catherine Archdekin. [HYPOTHÈSE] Frère et sœur des orphelins restés en Irlande.
- [FAIT] Brest 1695-1696 : registres des Sept-Saints et de Recouvrance, pas de Saint-Louis (correction de §3.12).

> [!NOTE]
> Le prénom du capitaine « St. Leger » est sur la première page des contrôles de Lee 1729 et de Bulkeley 1737 (SHD, 1 Yc). Dates de 1723 à éclaircir : mariage le 4 mai, fils « né le 19 juin ».

### Rapport n° 23 au père : les deux orphelins, Antoine et Mathieu

Nouveau document · Fichiers : notes/2026-12-08-orphelins.md, notes/Rapport-23-Les-deux-orphelins.pdf, EXIL.md §3.13

- Tout ce qu'on sait d'Antoine et de Mathieu, de Kilkenny à Saint-Omer et Culloden : famille, départ de 1695-1696, arrivée, carrières, frères et sœur possibles restés en Irlande, questions au père. PDF de 6 pages, sur le Bureau sous le n° 23.
- [FAIT] Correction de lecture de l'arbre de 1847 : il fait de John de Kilkenny (testament de 1737) un frère des orphelins, et de Robert un oncle (EXIL.md §3.13 corrigé).

> [!NOTE]
> La lecture page par page des registres des ports (Saint-Malo, Saint-Servan, Brest, Nantes, amirauté de Saint-Malo, juin 1695 - juin 1696) est en cours ; le rapport le signale « en cours ».

### George ou Geoffry : le décret d'innocence existe, Robert et John sont frères, les testaments restent introuvables

Découverte, Correction, Piste · Fichiers : EXIL.md §3.14, fouille/rapports/2026-12-08-K0-navigateur-familysearch-nli.md, fouille/rapports/2026-12-08-K1-testaments-1730-1737.md, fouille/rapports/2026-12-08-K2-decret-innocent-geoffry.md, fouille/rapports/2026-12-08-K3-correspondance-ulster-1777-1783.md, fouille/COUVERTURE.md, fouille/RESEAU.md, fouille/NOTES-A-REMONTER.md

- [FAIT, relu sur l'image] Index des décrets d'innocents (15th Report, 1825, p. 536, [archive.org](https://archive.org/details/op1244157-1001/page/n519/mode/1up)) : « Jeffry, v. 72 » avec George, James et Robert St Leger (Roll V, 1662-1663). Texte du décret non en ligne ; résumé de tous les décrets à la NLI, MS 19,080, non numérisé.
- [FAIT, relu sur l'image] Court of Claims 1663, plainte n° 382 : Jeffery, « brother and heir » de James St Leger de Fennerstown, fils de Robert, tué au service du roi sans enfant. Aucun Anthony dans ces pièces.
- [FAIT, relu sur l'image] Registry of Deeds, mémorial n° 58331 (1736) : John St Leger de la ville, « heir at Law to his brother Robt St Leger deced » ([FamilySearch](https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSHS-G9DG-X)) ; mémorial n° 44049 : contrat de mariage de Robert et d'Elinor Ryan, 30 mars 1729.
- [FAIT, OCR] Robert tient Fennerstown, Kilnebole et les terres de Geoffry dès 1720, en vertu d'un « Deed of Settlement », et les vend avec John à Henry Hatch en juin 1730.
- [FAIT NÉGATIF] Testaments de 1730 et 1737 : aucun texte en ligne. Correspondance d'Ulster de 1777-1783 : aucune pièce décrite dans les catalogues accessibles.
- [FAIT] Corrections à l'arbre de 1847 : décret de 1662-1663 et non de 1654 ; James mort après 1635 et non avant 1630 ; Robert frère de John de Kilkenny, et non son oncle.

> [!NOTE]
> [HYPOTHÈSE] Geoffry, 3e fils de Robert († 1635), est né vers 1627-1636 : trois générations jusqu'à Mathieu (1695) tiennent mal. Rien ne tranche encore. À chercher : NLI MS 19,080, et le « Deed of Settlement » cité par Robert en 1720. Recherche plein texte FamilySearch arrêtée au HTTP 429, à reprendre lentement.

### Rapport n° 24 au père : réponses à son récapitulatif 1690-1696

Nouveau document · Fichiers : notes/2026-12-08-reponses-recap-1690-1696.md, notes/Rapport-24-Reponses-recap-1690-1696.pdf, notes/Rapport-24-Reponses-recap-1690-1696.docx

- Réponse point par point au récapitulatif « Que sont-ils devenus ? Que s'est-il passé entre 1690 et 1696 ? » (fichier ODT reçu le 8 décembre), à partir des rapports n° 13 à 23 et des fouilles K et K2. PDF de 10 pages, sur le Bureau sous le n° 24, Word dans « Versions Word ».
- Corrections rappelées : Geoffrey de Dysart dans *Analecta Hibernica* n° 22 (et non 23), p. 43 ; Michael admis aux articles de Limerick le 17 mai 1692 (et non proscrit) ; pas d'enquête du 25 avril 1694 ; Burtchaell p. 34-35 sans « Patrick Salinger ».

> [!NOTE]
> Aucun passage surligné dans le fichier ODT reçu : les sources que le père voulait signaler lui sont redemandées.

### Registres des ports 1695-1696 lus page par page ; rapport n° 25 au père

Vérification, Nouveau document · Fichiers : EXIL.md §3.13, fouille/rapports/2026-12-08-O, -P, -Q, -R, notes/2026-12-08-ports-et-george.md, notes/2026-12-08-george-ou-geoffry.md, notes/Rapport-25-Ports-et-George-ou-Geoffry.pdf

- [FAIT NÉGATIF] Brest (Sept-Saints, Recouvrance) et Nantes (Saint-Nicolas, Saint-Similien, Sanitat, Toussaints), juin 1695 - juin 1696 : aucun St Leger, Archer, Leigh, Rothe ni Kilkenny, aucun orphelin irlandais. Saint-Servan 1695, même résultat. Saint-Malo pratiquement pas lu.
- [FAIT] Colonies irlandaises dans les trois ports (corsaires à Brest, marchands de Galway et officiers à Nantes) ; « Marguerite Power, de Waterford », veuve, inhumée à Saint-Malo le 30 juin 1695. [HYPOTHÈSE] Aucun lien établi.
- [FAIT] Correction : le registre d'amirauté 9 B 555 commence en octobre 1696 ; la période est dans 9 B 461-463.
- Rapport n° 25 au père (6 p., PDF et Word) : les ports, et le chapitre « George ou Geoffry » de l'autre session. Le rapport n° 23 a aussi sa version Word.

> [!NOTE]
> Deux lectures arrêtées sur décision d'Engue (coût) : Brest et Saint-Malo. Reste la meilleure chance : les rapports des capitaines de Saint-Malo, 9 B 461 et 9 B 462 (environ 280 pages). Les images des registres sont sur le Bureau, pas dans le dépôt public.

### Rapports n° 24 et 25 refaits : « George ou Geoffry » passe dans le n° 24

Mise à jour · Fichiers : notes/2026-12-08-reponses-recap-1690-1696.md, notes/Rapport-24-Reponses-recap-1690-1696.pdf, notes/Rapport-24-Reponses-recap-1690-1696.docx, notes/2026-12-08-ports-1695-1696.md, notes/Rapport-25-Ports-1695-1696.pdf, notes/Rapport-25-Ports-1695-1696.docx

- À la demande d'Engue, le chapitre « George ou Geoffry » devient le point 15 du rapport n° 24 (réponses au récapitulatif 1690-1696), désormais de 12 pages. Le rapport n° 25 ne garde que les registres des ports (3 pages) ; ses fichiers sont renommés (`ports-1695-1696`). PDF et Word remplacés sur le Bureau.

> [!NOTE]
> Aucune découverte nouvelle : le contenu reprend EXIL.md §3.14, déjà au journal.

### L'arbre de la famille passe en gravure

Nouveau document, Mise à jour · Fichiers : arbre/gravure.py, arbre/arbre.html, arbre/Arbre-St-Leger.pdf, en/arbre-en.html, en/St-Leger-Family-Tree.pdf, arbre/planches.html, arbre/construire.py

- Trois styles proposés à Engue d'après son tableau Pinterest (généalogie gravée de la maison d'Orange, arbre gravé et colorié à rubans, arbre dessiné au trait sur un mur de musée), chacun construit avec les vraies données. Engue a choisi la gravure.
- L'arbre est désormais une affiche gravée : un seul tronc pour la lignée directe, de William (avant 1208) à Enguerrand, les autres personnes dans des cartouches pris dans le feuillage, l'écu (d'azur fretté d'argent, au chef d'or) au sommet et « Haut et bon » au pied. Trouvailles en rouge, faits nouveaux par un point rouge, liens supposés en pointillés, personnes sans parent connu sur un rameau coupé.
- PDF d'une page au format A1, net à toutes les tailles ; sur le Bureau sous le n° 17 (français et anglais), à la place de l'arbre en planches. Page claude.ai republiée au même lien, en français et en anglais.
- [FAIT] Ajoutés depuis EXIL.md §3.14 : Robert de Fennerstown et John « the last » reliés comme frères (mémorial 58331, 1736) ; point rouge sur Geoffrey de Newtown pour le décret d'« innocent papist » de 1662-1663.
- L'arbre en trois planches, avec les notes de chaque personne, reste fabriqué par `construire.py`, sous le nom `planches.html` (PDF `Planches-St-Leger.pdf`).

> [!NOTE]
> La gravure ne distingue plus le lien prouvé par une archive du lien transmis par la famille : les deux sont des branches. La distinction reste dans les planches détaillées.

## 2026-12-15

### Les sources cochées du livre de famille : Analecta Hibernica enregistré, le manuscrit Graves retrouvé

Découverte, Correction, Source · Fichiers : EXIL.md §3.8 et §3.15, SOURCES.md, notes/2026-10-12-demandes-copies.md (n° 7), fouille/rapports/2026-12-15-S-graves-2181.md

- Engue envoie la photo de la p. 558 du livre des oncles, avec les sources à retrouver marquées d'une croix.
- [FAIT] Le manuscrit Graves est le [MS 2181 de la National Library of Ireland](https://catalogue.nli.ie/Record/MS_UR_035778), un volume de transcriptions d'inquisitions et d'actes du comté de Kilkenny (XVIe et XVIIe siècles). Il n'est pas numérisé. Le récapitulatif du père portait « 2081 » : c'est pourquoi il restait introuvable. C'est le même volume que pour l'acte de 1695 sur James.
- [FAIT] *Analecta Hibernica* n° 22 relu sur l'image : Anthony, Geoffrey de Newtown et James à la p. 42, Geoffrey de Dysart à la p. 43, Patrick de Tullaghane à la p. 44, Michael à la p. 102. Pages enregistrées dans « Pièces jointes ».
- [FAIT] Le « n° 23, p. 43 » du livre est une coquille pour le n° 22 : le n° 23 est de 1966 et sa p. 43 traite du comte de Desmond. [FAIT NÉGATIF] La liste des proscrits de 1641-1647 publiée dans ce n° 23 ne nomme aucun St Leger.
- [À VÉRIFIER] La note 11 renvoie à une pièce de famille : la copie de l'acte de 1696 contre Anthony, certifiée en 1907 à Dublin.

> [!NOTE]
> Le contenu du MS 2181 n'est pas lu : la demande de copie est rédigée, pas envoyée. La copie de 1907 est la pièce à photographier en priorité, car l'original est détruit ou illisible depuis 1922.

### Ailleurs que le manuscrit Graves : neuf enquêtes imprimées jamais ouvertes

Découverte, Source · Fichiers : HISTOIRE.md §4.3 bis, EXIL.md §3.16, SOURCES.md

- À la demande d'Engue, on cherche ailleurs le contenu du MS 2181 avant de commander une copie. Premier endroit : le [recueil officiel des enquêtes de chancellerie](https://archive.org/details/india.history.resource.77918), imprimé en 1826.
- [FAIT NÉGATIF] Ses cinq enquêtes de Kilkenny postérieures à 1691 (1692-1698) ne nomment aucun St Leger : ni l'acte de 1695 sur James, ni celui de 1696 sur Anthony.
- [FAIT] Neuf enquêtes de 1622 à 1640 nomment des St Leger et n'avaient jamais été ouvertes. Edmund de Tullaghanbrogue y garde en 1606 les biens d'un Fitz-Gerald de Brownsford ; Patrick de Kilkenny, en 1599, ceux du comte d'Ormond ; John de Kilkenny, en 1603, ceux d'Edward Rothe.
- [FAIT] Une famille inconnue du dossier : William et Ellen Blansfield, leur fils Thomas de « Cloghela », mort en 1627, et son fils William, encore enfant.

> [!NOTE]
> Toutes les entrées St Leger de l'index de Kilkenny sont maintenant lues dans ce recueil. Il ne couvre que la chancellerie : les proscriptions, jugées ailleurs, n'y figurent pas. La fouille des revues et des autres copies est dans l'entrée suivante.

### Le manuscrit Graves n'a pas d'équivalent en ligne, mais Lucy Langton a une seconde source

Découverte, Correction, Piste · Fichiers : EXIL.md §3.16, SOURCES.md, notes/2026-10-12-demandes-copies.md (n° 3), fouille/rapports/2026-12-15-T-ailleurs-que-2181.md

- [FAIT NÉGATIF] Revues de Kilkenny de 1849 à 1922, Hogan, Healy, Carrigan, rapports des archives : aucune transcription de Graves sur un St Leger de 1691-1696, ni copie en ligne du MS 2181.
- [FAIT] Le recueil de 1826 n'est pas complet : en novembre 1859, la société de Graves reçoit [trois enquêtes de 1692-1693](https://archive.org/details/jstor-25502575/page/n2/mode/1up) sur des partisans de Jacques II, qui n'y figurent pas. [HYPOTHÈSE] L'acte de 1695 sur James peut être de cette sorte.
- [FAIT] Les généalogies Langton de 1679 confirment le mariage : « [Lucy married Antho. St. Leger; has two sons Antho. & Bartho.](https://archive.org/details/thejournalofthekilkennyns5/page/n119/mode/1up) » Selon la lettre de Carrigan de 1906, connue par le père, les fils étaient Edmond et Bartholomew : désaccord non tranché.
- [FAIT] En 1643, un Anglais accuse « Edmund Sellinger & Anthony Sellinger his brother », de Kilkenny, de lui avoir pris des biens ; Edmund est apothicaire et aurait fait de la poudre à canon dans deux églises ([transcription](https://1641dep.abdn.ac.uk/items/show/37983.html)).

> [!NOTE]
> La demande de copie du MS 2181 reste justifiée. St Kieran's College garde aussi des papiers de Graves : la question est ajoutée au courrier prévu. Aucun courrier n'est parti.

### Inventaire des archives de Kew : 1 492 pièces ; « John St Leger of Lisle » (1746) ; « Edward St. Leger of Tulleghabroeg » (1608)

Découverte, Nouveau document, Correction · Fichiers : notes/2026-12-15-archives-de-kew.md, notes/Rapport-26-Archives-de-Kew.pdf, data/kew-inventaire.csv, fouille/rapports/2026-12-15-S-kew-inventaire.md, EXIL.md §3.17 et §3.13, HISTOIRE.md

- [FAIT, notice] Prisonniers du *Winchelsea*, 14 juin 1746 : « John St Leger of Lisle » ([SP 36/84/1/100](https://discovery.nationalarchives.gov.uk/details/r/C15669866)). [HYPOTHÈSE forte] Jean-Bertin, né à Lille.
- [FAIT, calendrier] 28 juin 1608 : « Edward St. Leger of Tulleghabroeg », constable de la baronnie de Shillelogher ([papiers Carew](https://discovery.nationalarchives.gov.uk/details/r/fd9b19db-1be2-45f6-b5c4-248a298e000e)). [HYPOTHÈSE forte] Edmund.
- [FAIT, notices] Février 1696 : 500 prisonniers français à Kinsale, et le transport *Betty* qui vient les chercher. 1714 : un jeune du comté de Kilkenny embarqué pour Le Havre et le régiment de Lee.
- Correction : la base de Glasgow (Mathieu tué à Culloden) était au dossier depuis le 9 octobre ; l'entrée du 8 décembre la donnait à tort pour nouvelle.

> [!NOTE]
> Un catalogue résume les pièces : copies à demander à Kew, d'abord SP 36/92/2/61 (lieu de naissance, brevets). SP 63, SP 44 et SP 78 ne sont décrits que par volume pour 1695-1697.

### BnF : le dossier irlandais de la famille est retrouvé, avec deux lettres de Jean-Bertin

Découverte, Nouveau document, Correction · Fichiers : EXIL.md §3.18 (et §3.5, §3.6, §3.10), SOURCES.md, fouille/rapports/2026-12-15-W-nouveau-dhozier-206-gallica.md

- [FAIT] La cote de la famille était juste : le [Nouveau d'Hozier 206, dossier 4640](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f350.item), contient « de St Leger (Famille Irlandaise) ». Le dossier du 5 octobre disait le contraire : corrigé.
- [FAIT] L'[arrêt du 21 juin 1783](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f363.item), connu par le livre des oncles, est lu dans une archive publique : Louis XVI reconnaît Jean-Bertin « Noble et Gentilhomme d'ancienne extraction ».
- [FAIT] Jean-Bertin écrit le [23 juin 1783](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f359.item) que ses preuves originales ont été gardées à Dublin, et le [1er février 1784](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f361.item) qu'un médecin de Paris portant son nom cherche à se rattacher à sa famille « par des moyens frauduleux ».
- [FAIT] Il est baptisé à Saint-Sauveur de Lille le 15 août 1724. Le mariage de ses parents renvoie à la paroisse Saint-Aubert d'Arras. Louis-Justin n'entre à Rebais qu'en septembre 1783.
- [FAIT NÉGATIF] Rien d'irlandais dans les Dossiers bleus 388 ; Pièces originales 2760 n'est pas numérisé ; Louis-Justin est absent de Geoffray. [HYPOTHÈSE] Son certificat du 16 juillet 1783 n'a pas été recopié au registre, lu par sondage.

> [!NOTE]
> Le dossier ne tranche pas « George ou Geoffry » : il part de Geoffroy de Newtown et ne nomme ni George ni Tullaghanbrogue. Piste principale : les originaux retenus à Dublin en 1783.

### Rapport n° 27 pour le père : le dossier irlandais de d'Hozier

Nouveau document · Fichiers : notes/2026-12-15-dossier-dhozier.md, notes/Rapport-27-Dossier-d-Hozier.pdf, EXIL.md §3.18

- Le dossier 4640 expliqué en six pages, avec sept extraits des pièces : la fiche « Famille Irlandaise », l'arrêt de 1783, les deux lettres de Jean-Bertin et la généalogie de Dublin traduite.
- Trois questions au père : la famille a-t-elle l'original anglais de Hawkins, rendu en mai 1784 ? La lettre de Dublin du 26 février 1783 ? Que savent les oncles d'Edmond, médecin ?

> [!NOTE]
> Images publiées avec la mention demandée par Gallica (usage non commercial). Le rapport est sur le Bureau, pas encore envoyé.

### Le régiment de Lee en 1695-1696 ; la lettre de Kinsale relue en entier

Découverte, Correction · Fichiers : EXIL.md §3.19, SOURCES.md, rapports n° 20 et 23, fouille/rapports/2026-12-15-U et V

- [FAIT] Le colonel Lée sert en Allemagne en 1695, puis à l'armée de la Meuse sous Boufflers en 1696 ([Pinard, p. 598](https://gallica.bnf.fr/ark:/12148/bpt6k123003m/f617.item)-[599](https://gallica.bnf.fr/ark:/12148/bpt6k123003m/f618.item)).
- [FAIT] Cette armée campe encore à Gosselies, près de Charleroi, [le 9 juin 1696](https://archive.org/details/journaldang05dang/page/n433/mode/1up) ; [le 21](https://archive.org/details/journaldang05dang/page/n437/mode/1up), Versailles sait qu'elle a repassé la Sambre. [HYPOTHÈSE forte] Le régiment y est quand Antoine devient cadet, le 14 juin selon la famille.
- [FAIT] Avril 1695 : des tories irlandais rejoignent des corsaires français au Kerry « [in order to get away to France](https://archive.org/details/calendarofstatep05grea_0/page/n493/mode/1up) ». Des hommes en armes, pas des enfants.

> [!NOTE]
> Correction : les rapports n° 20 et 23 coupaient la lettre de Kinsale. La suite dit que les corsaires « pillage the country, damaging Protestant families ». Elle ne parle pas de passagers, et elle est postérieure à l'entrée d'Antoine au régiment. L'hypothèse d'un départ par corsaire reste possible, sans preuve.

### Le *Four Brothers* de Limerick, et un navire de Waterford

Découverte · Fichiers : EXIL.md §3.20, fouille/rapports/2026-12-15-W, fouille/RESEAU.md

- [FAIT, notice] Le [*Four Brothers*](https://discovery.nationalarchives.gov.uk/details/r/C18048453), pris en juin 1695 entre Limerick et La Rochelle, portait un seul passager, « Mr Connor », futur médecin. Ce n'est pas le bateau des orphelins. Aucune autre trace du navire trouvée.
- [FAIT, notices] Sur 2 141 notices de prises de 1689-1697, aucune ne signale d'enfant passant d'Irlande en France. Elles ne disent rien des navires arrivés à bon port.
- [FAIT, notice] Le [*Palm Tree*](https://discovery.nationalarchives.gov.uk/details/r/C18085739) de Waterford, pris en 1693 avec le marchand Joseph Comerford, « may have sailed directly from Waterford to Calais with false papers ». [À VÉRIFIER] Sa parenté avec les Comerford alliés aux St Leger.

> [!NOTE]
> Le *Four Brothers* montre qu'un civil tentait encore la traversée sur un navire marchand en juin 1695. Ce n'est pas une preuve pour les orphelins. Waterford, port naturel de Kilkenny, mérite la suite de la recherche.

### Les orphelins sur un navire d'échange de prisonniers ? Le trajet existe, pas la preuve

Découverte, Correction · Fichiers : fouille/rapports/2026-12-15-X-prisonniers-kinsale-1696.md, EXIL.md §3.21 et §3.17, notes/2026-12-15-archives-de-kew.md (rapport n° 26)

- [FAIT, OCR] En mai 1694, le *Betty*, capitaine Francis Purchase, doit porter à Saint-Malo des prisonniers français pris en Angleterre ou en Irlande ([CSPD 1694-95](https://archive.org/details/calendarofstatep05grea_0)). [FAIT, notice] Il revient de Saint-Malo à Plymouth le 25 avril 1696 avec 110 prisonniers rendus ([ADM 106/491/328](https://discovery.nationalarchives.gov.uk/details/r/C9430864)).
- [FAIT, OCR] Le 11 février 1696, l'épouse et les deux enfants d'un prisonnier de Londres sont autorisés à monter sur le prochain navire. [FAIT NÉGATIF] Aucun enfant seul, aucun nom de Kilkenny.
- [FAIT, notice] Objection : en février 1695, des prisonniers de Kinsale devaient partir pour Bristol ([ADM 106/471/198](https://discovery.nationalarchives.gov.uk/details/r/C16378077)).
- Correction : le rapport n° 26 affirmait que le *Betty* allait chercher les prisonniers de Kinsale ; la notice dit « there », qui peut aussi désigner Falmouth.

> [!NOTE]
> [HYPOTHÈSE] Trajet possible, rien ne met les orphelins à bord. Reste à lire : l'amirauté de Saint-Malo, de fin février à début mai 1696 (9 B 462).

### « Le verre de la famille Saint Leger » : sans doute un verre à défi

Découverte, Piste · Fichiers : EXIL.md §4, fouille/rapports/2026-12-15-Y-verre-saint-leger.md

- Engue envoie la photo d'une page de livre, figure 3 : « Le verre de la Famille Saint Leger (15°/16° siècle) ». Le livre reste à identifier.
- [À VÉRIFIER] Un verre à boire d'un trait, posé à l'envers sur son bord, avec une monture de métal : une petite figure, sans doute sur un tonneau, et une petite coupe au-dessus.
- [FAIT] Le même motif couronne un [verre à sifflet des Pays-Bas](https://www.fligny-haute-epoque.com/objet/verre-a-sifflet/), « premier tiers du XVIIe siècle », vendu à Saint-Étienne en 2022 : « un Bacchus enfant chevauchant un tonneau et levant un verre ». Ce n'est pas le même modèle.
- [FAIT] Verre et monture peuvent avoir des âges différents : sur un [verre d'Anvers](https://collections.vam.ac.uk/item/O4711) d'environ 1570, la monture « was added to the glass after 1904 ».
- [FAIT NÉGATIF] Aucune mention d'un verre des St Leger trouvée, y compris dans les quatre volumes de Carrigan.

> [!NOTE]
> [HYPOTHÈSE] La date « 15e/16e siècle » paraît trop ancienne : aucun objet de ce type lu n'est antérieur à 1570 environ. Rien ne relie le verre à Tullaghanbrogue. À demander : le texte du livre, l'étiquette collée sur le verre, les poinçons.

### Les papiers restés à Dublin, et Edmond le médecin retrouvé

Découverte, Correction · Fichiers : EXIL.md §3.22 (et §3.0, §3.18), SOURCES.md, notes/2026-10-12-demandes-copies.md, fouille/rapports/2026-12-15-X0 à X3

- [FAIT NÉGATIF] Les originaux de Jean-Bertin ne sont signalés dans aucune notice lue à la National Library of Ireland. En 1811, l'Office [ne déclare que des registres et des rouleaux](https://archive.org/details/op1243096-1001/page/n72/mode/1up).
- [FAIT, notice] Le journal du bureau de 1777 à 1799 existe : [GO MS 353](https://catalogue.nli.ie/Record/vtls000580209), non numérisé. [HYPOTHÈSE] Il peut nommer l'envoi de Jean-Bertin.
- [FAIT] En face de l'arbre de 1783, un arbre au crayon inconnu du dossier : « John St Leger / killed at Aughrim », ses fils William et Peter, puis Peter « of Waterford » ([GO MS 165](https://catalogue.nli.ie/Record/vtls000530399), p. 378). [HYPOTHÈSE forte] C'est John de Johnrothstown.
- [FAIT] Edmond Saint-Léger, médecin irlandais, commissaire à Saint-Domingue en 1791, détenu à la Conciergerie, est [acquitté le 8 janvier 1794](https://archive.org/details/marieantoinette02campgoog/page/n213/mode/1up).
- [FAIT] Jean-Edmond, fils d'Edmond, est baptisé à Paris le 14 août 1780, sert dans la Légion irlandaise et meurt à Paris le 18 juin 1834 ([base Léonore](https://www.leonore.archives-nationales.culture.gouv.fr/ui/notice/335425)). Les dates de la famille sont exactes.
- Correction : l'arrêt du 21 juin 1783 ordonne aussi d'inscrire Jean-Bertin « sur le Catalogue des Nobles du Royaume », phrase omise dans la première transcription. L'original anglais de Hawkins et la lettre du 26 février 1783 ne sont pas localisés.

> [!NOTE]
> [HYPOTHÈSE forte] Edmond est le médecin que Jean-Bertin accuse en 1784. Or la lettre dit sa famille « étrangère », quand les papiers de famille en font un cousin : la parenté avec la branche de Mayo reste à prouver. À demander : GO MS 353 à Dublin, et W 308, dossier 401, aux Archives nationales.

### Rapport n° 28 pour le père : les papiers de Dublin et Edmond le médecin

Nouveau document, Découverte · Fichiers : notes/2026-12-15-dublin-et-edmond.md, EXIL.md §3.22, SOURCES.md

- Six pages : les papiers gardés par Hawkins, l'arbre au crayon d'Aughrim, la vie d'Edmond comparée aux papiers de famille, son fils Jean-Edmond, et la fin de l'arrêt de 1783 absente du rapport n° 27.
- [FAIT] Tabago : le 17 février 1791, l'Assemblée blanchit Edmond et [le rétablit dans ses places](https://archive.org/details/rimpressiondela18univgoog/page/n439/mode/1up).
- [FAIT] À la Conciergerie, « M. de Saint-Léger, l'Américain » boit le reste du verre d'eau de Marie-Antoinette, selon la servante [Rosalie Lamorlière](https://archive.org/details/marieantoinette02campgoog/page/n213/mode/1up).
- Deux livres ajoutés à la liste des sources : la *Réimpression de l'ancien Moniteur* (t. VII) et *Marie-Antoinette à la Conciergerie* de Campardon (1863). Les passages cités ont été lus sur l'image des pages.
- Deux questions au père : d'où vient le rattachement d'Edmond au comté de Mayo ? Les notes de ses rencontres avec Jean-Bertin sont-elles datées ?

> [!NOTE]
> Le PDF contient une page de la National Library of Ireland et un acte des Archives nationales : il reste sur le Bureau, hors du dépôt public. Pas encore envoyé.
