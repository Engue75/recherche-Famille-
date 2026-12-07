# CLAUDE.md — kit de recherche familiale

Dossier de recherche historique et généalogique sur une famille. Le nom, les lieux et le point de départ sont dans [`famille.conf`](famille.conf) et [`dossier/POINT-DE-DEPART.md`](dossier/POINT-DE-DEPART.md). **Lire ces deux fichiers avant toute recherche.** Si `POINT-DE-DEPART.md` est encore vide, commencer par aider la personne à le remplir (prompt `prompts/01-premier-message.md`).

Méthode complète : [`METHODE.md`](METHODE.md). Sources et API testées : [`SOURCES-ET-API.md`](SOURCES-ET-API.md).

## Règles qui priment

- **Statuts sur chaque affirmation** :
  - **[FAIT]** vu dans la source (lien + citation exacte) ;
  - **[À VÉRIFIER]** plausible, non confirmé ;
  - **[HYPOTHÈSE]** déduction sans source ;
  - **[FAIT NÉGATIF]** cherché et absent (dire où, avec quels mots).
  Ne jamais faire passer une hypothèse pour un fait. Jamais « trouvé / vérifié / fait » sans preuve produite dans le même tour.
- **Relire sur l'image.** Une citation tirée d'un texte OCR se vérifie sur l'image de la page avant d'être notée [FAIT] (l'OCR confond les lettres, les chiffres et les noms). Donner le lien vers la page exacte.
- **Tradition familiale ≠ fait.** Ce que la famille raconte ou ce que disent ses papiers est attribué (« selon la tradition de la famille… ») tant qu'aucune archive ne le confirme.
- **Une réponse d'IA, un site de généalogie collaboratif ou une compilation sans sources ne sont pas des sources.** Ils donnent des pistes [À VÉRIFIER] ; remonter à la source d'origine.
- **Ne jamais contourner** un CAPTCHA, un défi anti-robot (Cloudflare, Anubis, Altcha…), une connexion ou un paywall. Noter le blocage, donner le lien à la personne pour qu'elle l'ouvre dans son navigateur, et lui demander des captures d'écran (voir METHODE.md §6).
- **Rien ne part sans accord.** Mails, demandes de copies, messages aux archives ou aux auteurs : les rédiger (dossier `notes/`), les montrer, ne jamais les envoyer soi-même.
- **Vie privée.** Les personnes vivantes ne sont nommées qu'avec l'accord de la famille. Ne jamais envoyer à un service extérieur (recherche web, API, formulaire) l'adresse mail, le téléphone ou l'adresse de la personne.
- **Requêtes en masse.** Pas de téléchargement en rafale. Au premier HTTP 429 (« trop de requêtes »), arrêter ce site pour la journée.

## Journal

Toute découverte, correction, nouveau document ou piste → une entrée datée en bas de [`journal/journal.md`](journal/journal.md) (gabarit en tête du fichier), puis `outils/journal.sh` (page web + PDF), dans le même commit. Le hook `.githooks/pre-commit` bloque sinon. **Au début de chaque session** (les sessions cloud repartent d'une copie neuve) : `git config core.hooksPath .githooks`. Commit sans contenu de recherche : `SANS_JOURNAL=1 git commit …`.

## Fichiers

| Fichier | Rôle |
|---|---|
| `famille.conf` | Nom de la famille, titre du journal, image de couverture, dossier où copier les PDF |
| `dossier/POINT-DE-DEPART.md` | Ce que la famille sait, ses papiers, ses questions. Ne se modifie qu'avec la personne |
| `dossier/HISTOIRE.md` | Chronologie sourcée, personne par personne |
| `dossier/SOURCES.md` | Sources de CETTE famille : lien, accès testé, statut, ce qui y a été trouvé ou non |
| `journal/journal.md` | Journal daté de la recherche (source de `journal.html` et `journal.pdf`) |
| `notes/` | Rapports à la famille (`AAAA-MM-JJ-sujet.md` → PDF), demandes de copies, brouillons de mails. Images dans `notes/img/` |
| `sources/` | Transcriptions et images de documents (petits fichiers seulement) |
| `outils/archive.py` | archive.org et Open Library en ligne de commande (`python3 outils/archive.py aide`) |
| `outils/pdf.sh` | Markdown → PDF avec couverture |
| `outils/journal.sh` | Journal → page web + PDF |
| `prompts/` | Demandes types, prêtes à copier |
| `modeles/` | Modèles de rapport et de demande de copie |
| `.claude/agents/` | Sous-agents : `fouilleur` (par défaut pour toute recherche : contexte, réseau, notes, balayage de toutes les API), `chercheur-sources`, `catalogues-archives`, `verificateur`, `lecteur-document` |

## Sous-agents

- `model` toujours explicite : `sonnet` pour chercher et lire, `haiku` pour un simple relevé.
- **Aucune commande git dans leurs consignes.** Seul l'agent principal commite.
- Un agent = un sujet ou une famille de sources, et un fichier de sortie à lui (`notes/agents/AAAA-MM-JJ-<sujet>.md`). Les lancer en parallèle, en arrière-plan.
- Leur rapport est une piste, pas une preuve : relire soi-même chaque [FAIT] important (ouvrir le lien, voir la page) avant de l'écrire dans `dossier/` ou dans un rapport. Un agent qui « confirme » l'hypothèse qu'on lui a donnée est suspect par défaut.

## Git

- Commits en français, une intention par commit. Pousser après chaque commit significatif.
- Dépôt **privé** : il contient des noms de famille et des papiers personnels.
- Ne pas committer de gros fichiers (PDF de livres entiers, scans haute définition) : les garder hors du dépôt ou dans `telechargements/` (ignoré).

## Session cloud (claude.ai/code) : pièges connus

- Beaucoup de sites bloquent les serveurs (403, défi anti-robot) : Gallica, Geneanet, FranceArchives, HathiTrust, JSTOR, la recherche dans les livres Google Books, irishgenealogy.ie… La liste testée est dans SOURCES-ET-API.md. Passer par la personne (navigateur + captures).
- Le réseau de l'environnement peut refuser un site (message du proxy « blocked » ou « not allowed ») : c'est un réglage de l'environnement, pas une panne du site. Dire à la personne quel site est bloqué ; elle l'autorise dans les réglages de l'environnement (menu de l'environnement en haut de la session → Edit → Network access).
- Certains sites exigent un User-Agent de navigateur (403 sinon) : `outils/archive.py` en envoie un.
- Chromium pour les PDF : `/opt/pw-browsers/chromium-*/chrome-linux*/chrome`. S'il échoue avec l'erreur réseau -202, ajouter les certificats du proxy à son magasin NSS (`apt-get install -y libnss3-tools`, puis `certutil -A -d sql:$HOME/.pki/nssdb -t "C,," -n proxy -i <certificat>` pour chaque certificat « O = Anthropic » de `/root/.ccr/ca-bundle.crt`). Ne jamais désactiver TLS.
- Si Pillow (PIL) ne s'importe pas, recadrer les images avec ImageMagick : `convert page.jpg -crop LxH+X+Y extrait.jpg`.
- Sur Mac : `curl -4` si une requête traîne (IPv6), et User-Agent de navigateur.
