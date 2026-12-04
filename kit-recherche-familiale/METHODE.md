# Méthode

Comment mener la recherche, et les erreurs qui ont coûté cher la première fois. Claude lit ce fichier ; la personne qui cherche aussi.

## 1. Le cycle de recherche

1. **Point de départ** (`dossier/POINT-DE-DEPART.md`). Ce que la famille sait, d'où elle le tient (souvenir, livre de famille, acte, tombe), et les questions. Chaque élément est attribué : « selon le livre des oncles », « selon la mémoire de la grand-mère ». Rien n'y est [FAIT] tant qu'une archive ne le confirme pas.
2. **Inventaire des sources.** Avant de chercher un nom, savoir où il pourrait être : quelles archives couvrent ce lieu à cette époque, ce qui a été détruit, ce qui est numérisé, ce qui est bloqué. Agent `catalogues-archives` ; résultat dans `dossier/SOURCES.md`.
3. **Recherche ciblée, en parallèle.** Une question précise, découpée par familles de sources (registres, actes notariés, armée, imprimés anciens, presse, cartes). Un agent par famille, chacun dans son fichier. Agents `chercheur-sources` et `lecteur-document`.
4. **Vérification.** Chaque résultat important est relu sur l'image de la page (§3). Agent `verificateur`, puis relecture par l'agent principal.
5. **Écriture.** `dossier/HISTOIRE.md` (chronologie sourcée), une entrée de journal, et si la famille l'attend un rapport en PDF (`modeles/rapport.md`).
6. **Demandes.** Ce qui n'est pas en ligne : demandes de copies aux archives, questions aux auteurs, aux sociétés savantes, aux bibliothèques (`modeles/demande-de-copie.md`). Rédigées par Claude, envoyées par la personne.
7. **Approfondir.** Quand la première vague semble finie, une seconde vague cherche ailleurs : autres orthographes, autres types de sources, sources secondaires citées en note, voisins, témoins, parrains (`prompts/08-approfondir.md`).

## 2. Les statuts

| Statut | Sens | Exemple |
|---|---|---|
| **[FAIT]** | Vu dans la source, avec lien vers la page et citation exacte | « Jean Martin, laboureur, parrain » relu sur la vue 34 du registre |
| **[À VÉRIFIER]** | Plausible, vu dans une source secondaire ou partiellement | Une généalogie en ligne donne la date, sans citer l'acte |
| **[HYPOTHÈSE]** | Déduction, raisonnement, sans source directe | « Il est sans doute le fils de Pierre, vu les parrains » |
| **[FAIT NÉGATIF]** | Cherché et absent | « Aucun Martin dans les tables de 1780 à 1790, cherché avec Martin, Marty, Martyn » |

- Une hypothèse ne devient jamais un fait par répétition. Elle reste [HYPOTHÈSE] jusqu'à ce qu'un document la confirme.
- Un résultat négatif est un résultat : il dit où ne plus chercher. Noter la source, la période couverte, les mots cherchés.
- Quand une hypothèse se révèle fausse, la corriger **partout** (histoire, rapports, journal) et l'écrire dans le journal comme Correction. La première recherche a cru qu'un ancêtre avait « sauvé » une terre en 1700 ; un registre de 1701 a montré que la terre avait été confisquée sur un autre membre de la famille. Tout ce qui s'appuyait sur l'hypothèse a été repris.

## 3. Vérifier sur l'image, pas sur l'OCR

Le texte « OCR » des livres numérisés est lu par une machine. Il se trompe sur les noms propres, les chiffres et les lettres anciennes (ſ long lu « f », u/n, rn/m, c/e).

- Exemples réels : un nom de famille imprimé avec deux « l » que l'OCR lisait avec un seul (la recherche plein texte passait à côté) ; une base de données en ligne qui affichait une date fausse pour une terre, que seule l'image de la carte d'origine a corrigée.
- **Règle** : toute citation notée [FAIT] a été relue sur l'image de la page, et le lien mène à cette page (`https://archive.org/details/IDENTIFIANT/page/nN/mode/1up`, ou la vue exacte d'un site d'archives).
- Pour lire une page : `python3 outils/archive.py page IDENTIFIANT N` télécharge l'image ; Claude peut la lire, la recadrer (`convert page.jpg -crop LxH+X+Y extrait.jpg`) et la mettre dans `notes/img/` pour un rapport.
- L'OCR rate aussi des mots : une recherche plein texte vide n'est pas une preuve d'absence si le texte est mauvais. Le dire dans le [FAIT NÉGATIF] (« OCR médiocre, lecture page à page non faite »).

## 4. Noms, dates, lieux : les pièges

- **Orthographes.** Avant de chercher, dresser la liste des formes possibles du nom : variantes anciennes, latines, phonétiques, fautes de copiste, traductions, noms abîmés par l'OCR (« Saint-Martin » → « St. Martin », « S. Martin », « St. Mart in », « Martin » seul). Chercher chaque forme. La liste vit dans `dossier/POINT-DE-DEPART.md`.
- **Homonymes.** Un même nom à la même époque peut désigner plusieurs personnes. Vérifier le lieu, la profession, les proches, les témoins. La première recherche a trouvé un homonyme à Londres, sans rapport avec la famille irlandaise.
- **Dates anciennes.**
  - En Angleterre et en Irlande, l'année commençait le 25 mars jusqu'en 1752 : « 23 janvier 1692 » dans un document anglais est notre 23 janvier 1693 (on écrit 1692/3).
  - La France est passée au calendrier grégorien en 1582, l'Angleterre en 1752.
  - Calendrier républicain en France de 1793 à 1805.
  - Un « âge au décès » est souvent approximatif.
- **Lieux.** Les noms et les limites changent (paroisses, communes fusionnées, lieux-dits disparus). Noter le nom ancien et le nom actuel, avec la source.
- **Nombres.** Quand la personne envoie des captures, les compter et les lire toutes. Ne jamais résumer « trois résultats » sans avoir tout relu : la première fois, Claude a annoncé 3 résultats alors que les captures en montraient 10.

## 5. Ce qui n'est pas une source

- Une réponse d'IA (y compris de Claude), un résumé de moteur de recherche.
- Un arbre en ligne (Geneanet, FamilySearch, WikiTree, MyHeritage…) sans acte cité : piste [À VÉRIFIER], remonter à l'acte.
- Une compilation généalogique ancienne ou récente sans sources primaires : [À VÉRIFIER], même imprimée.
- Une tradition familiale : précieuse, à attribuer, jamais à présenter comme prouvée.

## 6. Sites bloqués, livres introuvables

- **Ne jamais contourner** un CAPTCHA, un défi anti-robot, une connexion ou un paywall. Pas de faux navigateur pour passer un défi, pas de service tiers de contournement.
- **Passer par la personne.** Claude prépare le lien exact (avec la recherche déjà dans l'adresse quand c'est possible) ; la personne l'ouvre dans son navigateur et envoie des captures de chaque résultat. Très efficace pour Google Books (recherche dans un livre : `https://books.google.com/books?id=ID&q=TERME`), Gallica, Geneanet, JSTOR.
- **Chercher l'API.** Beaucoup de sites modernes sont des applications JavaScript qui appellent une API publique (JSON). Lire le code de la page pour la trouver ; elle est souvent plus fiable que la page elle-même. Exemples dans SOURCES-ET-API.md.
- **Livre introuvable ou pas encore paru.** Chercher : une autre édition numérisée (archive.org, HathiTrust, Google Books), un article de l'auteur qui en reprend le contenu, la bibliothèque la plus proche qui l'a (WorldCat, catalogue de la BnF, SUDOC), le prêt entre bibliothèques, l'auteur lui-même (par son éditeur ou sa société savante), l'éditeur. La première recherche a ainsi préparé un message à l'auteur d'un livre annoncé pour l'année suivante, dont les listes existaient déjà.
- **Archives non numérisées.** Trouver la cote exacte dans l'inventaire en ligne, puis rédiger une demande de reproduction (`modeles/demande-de-copie.md`). Beaucoup d'archives ont un formulaire ; certaines facturent.

## 7. Travailler avec des agents

- Découper par **familles de sources**, pas par personne : un agent sur les registres, un sur les imprimés anciens, un sur les inventaires d'archives, un sur la presse.
- Chaque agent reçoit : la question, ce qu'on sait déjà (pour ne pas le refaire), les variantes du nom, les sources déjà épuisées, les règles (statuts, pas de contournement), et son fichier de sortie.
- Les lancer **en parallèle, en arrière-plan**, et continuer pendant ce temps.
- **Relire leurs résultats** : un agent peut se tromper avec assurance, ou « confirmer » l'hypothèse qu'on lui a soufflée. Ouvrir soi-même chaque source citée comme [FAIT] avant de l'intégrer.
- Si un agent tourne en rond (même rapport renvoyé plusieurs fois), l'arrêter.

## 8. Écrire pour la famille

- **Rapport** (`modeles/rapport.md`) : un titre clair, « En bref » en tête (5 lignes), puis personne par personne, ce qui est prouvé, ce qui ne l'est pas, où une preuve pourrait se trouver, les questions pour la famille, et les sources en liens cliquables.
- Langue simple, phrases courtes, pas de jargon d'archiviste sans explication.
- Les citations en langue étrangère : l'original entre guillemets, puis la traduction.
- Les images de documents (recadrées, lisibles) valent mieux qu'une longue description.
- Les questions à la famille à la fin : ce qu'elle peut chercher dans ses papiers, qui interroger.

## 9. Le journal

- Une entrée par découverte, correction, nouveau document ou piste, à la date du jour, la plus récente en bas.
- Il sert à savoir **ce qui a été cherché, où, quand, avec quels mots** — y compris les recherches vides. C'est ce qui évite de refaire deux fois le même travail.
- Mise en page : `outils/journal.sh` (page web filtrable par type + PDF).
