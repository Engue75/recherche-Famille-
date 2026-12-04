# Guide pas à pas

Pour commencer sans rien connaître à GitHub ni à la programmation. Compter une demi-heure pour les étapes 1 à 4, une seule fois.

## 1. Ce qu'il te faut

- **Un compte Claude avec Claude Code.** Claude Code est inclus dans les abonnements payants (Pro, Max). Les tarifs à jour sont sur <https://claude.com/pricing>.
- **Un compte GitHub**, gratuit : <https://github.com/signup>. GitHub garde ton dossier de recherche et son historique ; Claude y lit et y écrit.

## 2. Créer ton dépôt

Ta recherche doit vivre dans **ton** dépôt, privé : il contiendra des noms, des papiers de famille et des photos.

1. Va sur <https://github.com/new>.
2. Nom : par exemple `recherche-famille-martin`. Coche **Private** et **Add a README file**. Clique sur **Create repository**.

## 3. Relier Claude à GitHub

1. Va sur <https://claude.ai/code> et connecte-toi.
2. Relie ton compte GitHub quand c'est proposé (ou par <https://claude.ai/connect-github>), et autorise l'application Claude sur ton nouveau dépôt.

## 4. Ouvrir une session et installer le kit

1. Sur <https://claude.ai/code>, choisis ton dépôt `recherche-famille-…`.
2. **Accès réseau.** Une session tourne dans un environnement « cloud » dont l'accès à internet est réglable. Pour la recherche, Claude doit pouvoir ouvrir beaucoup de sites d'archives : dans le menu de l'environnement (en haut de la session), **Edit** → **Network access**, choisis un niveau d'accès large, ou ajoute les sites un par un dans **Allowed domains**. Explications officielles : <https://code.claude.com/docs/en/cloud-environments#network-access>. Si Claude te dit qu'un site est refusé par le réseau de l'environnement, c'est ce réglage.
3. **La première fois seulement**, installe le kit avec ce message :

   > Copie tout le contenu du dossier `kit-recherche-familiale/` du dépôt public https://github.com/Engue75/grove-tullaghanbrogue à la racine de ce dépôt, y compris les dossiers cachés `.claude` et `.githooks`. Active les hooks (`git config core.hooksPath .githooks`), commite et pousse.

4. Puis, dans une **nouvelle** session (pour que Claude lise les règles du kit), écris ton premier message : copie celui de [`prompts/01-premier-message.md`](prompts/01-premier-message.md) et complète-le.

On peut aussi utiliser Claude Code sur son ordinateur (application de bureau Claude, ou Claude Code dans le Terminal). C'est utile pour fabriquer les PDF avec Chrome et pour les sites qui refusent les serveurs, mais ce n'est pas nécessaire pour commencer.

## 5. Ce que tu fais, ce que fait Claude

| Toi | Claude |
|---|---|
| Raconter ce que la famille sait, envoyer les photos des papiers de famille | Remplir `dossier/POINT-DE-DEPART.md`, faire la liste des questions |
| Choisir la question à creuser | Lancer des agents en parallèle sur plusieurs familles de sources |
| Ouvrir dans ton navigateur les sites bloqués pour Claude, envoyer des captures | Lire chaque capture, relire chaque citation sur l'image de la page |
| Décider ce qui part (mails, demandes de copies aux archives) | Rédiger les rapports, les demandes et les brouillons, sans jamais rien envoyer |
| Corriger Claude quand il se trompe | Corriger le dossier partout et le noter dans le journal |

## 6. Envoyer des documents à Claude

- **Photos, captures, PDF** : glisse-les dans la conversation (ou le trombone). Claude lit les images et les PDF, y compris l'écriture ancienne, plus ou moins bien : demande-lui toujours ce qu'il n'arrive pas à lire.
- Photographie les papiers à plat, bien éclairés, **une page par photo**, en entier (bords visibles).
- Dis d'où vient chaque document : « livre de l'oncle Paul, page 12 », « acte trouvé aux archives du Gers, 3 E 1234 ».

## 7. Quand un site bloque Claude

Beaucoup de sites refusent les robots : Gallica, Geneanet, FranceArchives, la recherche dans les livres de Google Books, JSTOR, etc. Claude ne doit pas forcer ces blocages. À la place :

1. Claude te donne le lien exact, souvent déjà prêt avec la recherche (par exemple `https://books.google.com/books?id=IDENTIFIANT&q=martin` pour chercher « martin » dans un livre de Google Books).
2. Tu l'ouvres dans ton navigateur et tu fais la recherche.
3. Tu fais une **capture de chaque page de résultats et de chaque passage**, lisible, et tu les envoies toutes, en disant combien de résultats le site a affichés.
4. Claude lit tout, et le note [FAIT] avec la mention « lu par toi dans ton navigateur le … ».

## 8. Récupérer les rapports

- Les rapports s'écrivent dans `notes/` puis se transforment en PDF (`outils/pdf.sh`). Demande : « Fais le rapport en PDF et envoie-le-moi. »
- Le journal de recherche (`journal/journal.md`) devient une page web et un PDF avec `outils/journal.sh`. Demande-le de temps en temps.
- Sur ton ordinateur, `COPIE_DANS` dans `famille.conf` copie chaque PDF dans le dossier de ton choix.

## 9. Bonnes habitudes

- **Une question à la fois.** « Qui étaient les parents de Jean Martin, né vers 1780 à Auch ? » marche mieux que « trouve tout sur les Martin ».
- **Demande les statuts** : « Qu'est-ce qui est [FAIT], qu'est-ce qui est [HYPOTHÈSE] ? »
- **Demande d'approfondir** quand une recherche semble finie : Claude relance une seconde vague dans d'autres types de sources (voir `prompts/08-approfondir.md`).
- **Corrige-le** quand il se trompe, même sur un détail (un nombre de résultats, une date) : il doit reprendre tout ce qui en dépend.
- **Ta limite d'utilisation** : les agents en parallèle consomment plus vite le quota de ton abonnement. Si la limite est atteinte, attends qu'elle se réinitialise et écris « continue ».
- **Rien ne part sans toi** : Claude prépare les mails et les demandes de copies, c'est toi qui les envoies.
