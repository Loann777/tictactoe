# Git-Tac-Toe

Morpion en Python pour deux joueurs sur le même ordinateur. X commence. Choisis une case libre de 1 à 9 et valide avec Entrée. Le premier qui aligne trois symboles gagne. Une saisie refusée laisse la main au même joueur.

## Lancer le jeu et les tests

Dans le dossier du projet, lance `python tictactoe.py` pour jouer ou `python -m unittest -v` pour exécuter les huit tests. Le jeu utilise uniquement la bibliothèque standard de Python 3.

| Cases au départ | Après 1, 4, 2, 5, 3 |
|:---:|:---:|
| 1 · 2 · 3 | **X · X · X** |
| 4 · 5 · 6 | O · O · 6 |
| 7 · 8 · 9 | 7 · 8 · 9 |

X gagne au cinquième coup. Les numéros indiquent les cases encore libres.

## Réviser les 21 questions

Essaie de répondre à voix haute avant de lire chaque explication. Les questions suivent les étapes des deux énoncés.

[Conflit](#conflit) · [Branches](#branches) · [Relecture](#relecture) · [Match nul](#nul) · [Victoire](#victoire)

## Corrigé des 21 questions

*Réponses rédigées par IA à partir du code et de l’historique Git. Les messages d’erreur sont des exemples du scénario du cours.*

<a id="conflit"></a>

### 2 et 3 · Conflit

#### 1. Pourquoi le premier envoi de A est-il refusé ? Quel message donne le pull ?

Le serveur possède déjà le commit de B. A doit l’intégrer avant de pousser. Si les deux versions modifient la même ligne, le pull peut afficher `CONFLICT (content): Merge conflict in tictactoe.py`.

Imagine que les deux postes partent du même fichier. B publie une modification, puis A essaie de publier la sienne. Git refuse de faire avancer la branche distante si cela écarte le commit de B. Avec `git pull --no-rebase`, A récupère les commits et tente une fusion. Un conflit apparaît seulement si Git ne peut pas combiner les changements automatiquement.

#### 2. Quelles modifications viennent de A et de B ? Comment les combiner ?

Dans le conflit local, le texte de A (« Jeu pour deux joueurs ») apparaît entre `<<<<<<< HEAD` et `=======`. Celui de B (« Morpion en console ») suit le séparateur. La résolution combine les deux descriptions en « Morpion en console pour deux joueurs » et supprime les marqueurs.

Dans cette fusion, `HEAD` désigne la version de la branche active de A. Le texte après le séparateur provient de la version reçue. Lis les deux versions avant de choisir la phrase finale.

#### 3. Quel état affiche git status après l’édition puis après git add ?

Après l’édition, Git indique encore `both modified`. Après `git add`, Git considère le conflit comme résolu. Le commit termine la fusion.

Enregistrer le fichier modifie son contenu. Exécuter `git add tictactoe.py` indique à Git quelle version garder. Un dernier `git status` permet de contrôler la résolution avant le commit.

<a id="branches"></a>

### 7 à 9 · Branches

#### 4. Combien de branches au départ ? Que désigne l’astérisque ?

Dans le scénario du cours, seule `main` existe au départ. Dans la copie utilisée pour publier le jeu, il y avait aussi une branche de sauvegarde, `solution-locale`. L’astérisque indique la branche active.

Sur un poste fraîchement cloné, `git branch` liste les branches locales. Ajoute `-a` pour afficher aussi les références distantes connues. Le nombre peut donc varier selon le poste.

#### 5. Quelle est la première ligne de git status après le changement de branche ?

La première ligne du statut est `On branch victoire` avec Git en anglais.

La commande utilisée est `git switch -c victoire`. L’option `-c` crée la branche, puis Git s’y place. Au départ, les deux branches désignent le même commit.

#### 6. Où sont main, origin/main et victoire avant l’envoi ? Combien de commits d’avance ?

Avant la première publication, `main` pointait sur `f2fcd77` et `victoire` sur `4e35f39`, trois commits plus loin. Le dépôt distant était vide. Après publication, `origin/main` pointait également sur `f2fcd77`.

Les trois commits ajoutent successivement la fonction de victoire, la fin de partie et les tests. Pour les retrouver après suppression de la branche, lance `git log --oneline f2fcd77..4e35f39`.

#### 7. Pourquoi le premier git push de victoire échoue-t-il ?

Si la branche locale ne suit encore aucune branche distante, un simple `git push` peut échouer avec le message `The current branch victoire has no upstream branch`. La commande `git push -u origin victoire` établit le suivi. Dans ce dépôt, les deux branches ont été publiées ensemble avec `-u`, donc cette erreur ne s’est pas produite.

Le suivi associe une branche locale à sa destination habituelle. Après le premier envoi, `git branch -vv` permet de voir cette association.

#### 8. Sur GitHub, la page principale montre-t-elle les conditions de victoire ? Pourquoi ?

Avant la fusion, GitHub montrait le contenu de `main`. Il fallait sélectionner `victoire` pour voir la détection du gagnant.

Publier une branche rend ses commits accessibles sur GitHub. La fusion les intègre dans la branche choisie comme destination.

<a id="relecture"></a>

### 10 et 11 · Relecture

#### 9. Combien de commits dans la demande ? Que signifient le vert et le rouge ?

La [première PR](https://github.com/Loann777/tictactoe/pull/1) contient trois commits. Le vert indique les ajouts et le rouge les suppressions.

Si une ligne corrigée apparaît une fois en rouge et une fois en vert, Git montre l’ancienne version supprimée et sa remplaçante ajoutée.

#### 10. Quelle différence entre victoire et origin/victoire ?

`victoire` désigne la branche locale. `origin/victoire` indique son dernier état distant connu après synchronisation.

Si Loann publie un commit, ton PC ne le sait pas immédiatement. `git fetch origin` actualise les références distantes sans changer les fichiers sur lesquels tu travailles.

#### 11. Après une correction, que devient la demande ? Faut-il en ouvrir une autre ?

Un nouveau commit poussé sur la même branche met à jour la PR ouverte. Il suffit de demander une nouvelle relecture.

Une PR ouverte compare deux branches. Son contenu évolue avec la branche proposée. Si la PR est déjà fusionnée, prépare une nouvelle demande pour les changements suivants.

#### 12. Que contient main après la fusion ?

Le commit de fusion `7e89454` a ajouté à `main` les conditions de victoire, la détection du match nul et les tests. Les [deuxième](https://github.com/Loann777/tictactoe/pull/2) et [troisième](https://github.com/Loann777/tictactoe/pull/3) demandes ont ensuite simplifié ces vérifications.

Les noms des trois branches ont ensuite été supprimés. Les commits restent accessibles depuis `main` et les discussions restent consultables sur GitHub.

<a id="nul"></a>

### 12 · Match nul

#### 13. Combien de cases grille_pleine examine-t-elle ? Combien d’appels par partie ?

La recherche s’arrête à la première case vide et inspecte donc de 1 à 9 cases. La fonction est appelée après chaque coup valide sans victoire, soit 4 fois pour une victoire au cinquième coup, 8 pour une victoire au neuvième et 9 pour un nul.

Si la première case est libre, une seule vérification suffit. Si seule la neuvième est libre, il faut aller jusqu’au bout. Le programme saute cet appel quand un gagnant vient d’être trouvé.

#### 14. Quel est le nombre maximal de coups ? Comment le programme connaît-il le nombre joué ?

Neuf cases donnent neuf coups valides au maximum. Avant la modification, le numéro du joueur indiquait seulement à qui était le tour.

Après deux coups et après quatre coups, c’est à nouveau à X de jouer. La variable `joueur` ne suffit donc pas pour savoir combien de cases sont prises. La version actuelle conserve ce nombre dans `coups`.

#### 15. Comment suivre ce nombre sans parcourir la grille ? Faut-il conserver grille_pleine ?

Partir de zéro et ajouter un juste après chaque placement réussi. Une saisie refusée ne modifie rien. Le compteur rend inutile la fonction `grille_pleine()`.

Entre 1, puis encore 1, puis 2. Le deuxième 1 est refusé. Après ces trois saisies, il y a deux symboles sur la grille et `coups` vaut 2.

#### 16. Comment traiter une victoire au dernier coup ?

Vérifier d’abord la victoire. Par exemple, avec `1 2 3 4 5 7 8 6 9`, X gagne sur la diagonale 1-5-9 en remplissant la dernière case.

Compare avec `1 2 3 5 4 6 8 7 9`. Les neuf cases sont remplies dans les deux parties, mais cette seconde grille ne contient aucun alignement gagnant.

<a id="victoire"></a>

### 13 · Victoire

#### 17. Combien de lignes dans la première fonction ? Quelles répétitions voyez-vous ?

Elle occupait 12 lignes, définition comprise. Elle répétait huit fois la comparaison de trois cases avec le symbole.

Pour voir la première fonction, utilise `git show 7e89454:tictactoe.py`. Les huit expressions ont la même structure. Seuls les indices changent.

#### 18. Combien d’alignements gagnants existent ? Listez-les avec les numéros des cases.

Les lignes sont 1-2-3, 4-5-6 et 7-8-9. Les colonnes sont 1-4-7, 2-5-8 et 3-6-9. Les diagonales sont 1-5-9 et 3-5-7.

Les numéros correspondent à ce que voit le joueur. Dans la liste Python, 1-5-9 correspond aux indices 0, 4 et 8.

#### 19. Quels alignements peuvent changer après un coup en 5, en 1 ou en 2 ?

Seuls les alignements qui passent par la dernière case peuvent changer.

| Case jouée | Alignements à vérifier | Nombre |
|---|---|---:|
| 5 (centre) | 4-5-6, 2-5-8, 1-5-9, 3-5-7 | 4 |
| 1 (coin) | 1-2-3, 1-4-7, 1-5-9 | 3 |
| 2 (bord) | 1-2-3, 2-5-8 | 2 |

Si X joue en 2, aucune case de la diagonale 1-5-9 ne change. On peut donc l’ignorer pour ce coup.

#### 20. Quel joueur faut-il vérifier ? Combien d’alignements au maximum ?

Seul le joueur qui vient de poser son symbole peut créer une nouvelle ligne gagnante. Au centre, quatre alignements sont possibles, le maximum.

Une partie s’arrête dès qu’un joueur gagne. Si O pose son symbole, aucune nouvelle ligne de X ne peut apparaître.

#### 21. Quelle simplification avez-vous choisie et pourquoi ?

La fonction parcourt les huit triplets de cases et ignore ceux qui ne contiennent pas la dernière case jouée. Une seule comparaison avec `all()` remplace les huit comparaisons répétées. La fonction renvoie `True` dès qu’elle trouve un alignement gagnant.

Le filtre examine les numéros des huit triplets. Pour un coup en 2, seuls 1-2-3 et 2-5-8 nécessitent de lire les symboles. La fonction `all()` s’arrête dès qu’une case ne correspond pas.
