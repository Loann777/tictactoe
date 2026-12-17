# Git-Tac-Toe

Morpion en Python pour deux joueurs sur le même ordinateur. X commence. Choisis une case libre de 1 à 9 et valide avec Entrée. Le premier qui aligne trois symboles gagne. Une saisie refusée laisse la main au même joueur.

## Installation

Avec Git et Python 3, ouvre Git Bash et exécute ces commandes une seule fois pour récupérer le projet.

```bash
git clone https://github.com/Loann777/tictactoe.git
cd tictactoe
```

## Lancer le jeu et les tests

Dans le dossier du projet, lance `python tictactoe.py` pour jouer ou `python -m unittest -v` pour exécuter les huit tests. Le jeu utilise uniquement la bibliothèque standard de Python 3.

| Cases au départ | Après 1, 4, 2, 5, 3 |
|:---:|:---:|
| 1 · 2 · 3 | **X · X · X** |
| 4 · 5 · 6 | O · O · 6 |
| 7 · 8 · 9 | 7 · 8 · 9 |

X gagne au cinquième coup. Les numéros indiquent les cases encore libres.

## Fichiers

- [tictactoe.py](tictactoe.py) affiche la grille, valide les coups et annonce le résultat.
- [test_tictactoe.py](test_tictactoe.py) vérifie les alignements, les erreurs de saisie et les fins de partie.

## Historique du projet

| Demande de fusion | Changement |
| --- | --- |
| [1 · Victoire](https://github.com/Loann777/tictactoe/pull/1) | Détection du gagnant et du match nul |
| [2 · Match nul](https://github.com/Loann777/tictactoe/pull/2) | Comptage des coups valides |
| [3 · Alignements](https://github.com/Loann777/tictactoe/pull/3) | Vérification des alignements qui passent par la dernière case |

## Corrigé des 21 questions

*Réponses rédigées par IA à partir du code et de l’historique Git. Les messages d’erreur sont des exemples du scénario du cours.*

### 2 et 3 · Conflit

#### 1. Pourquoi le premier envoi de A est-il refusé ? Quel message donne le pull ?

Le serveur possède déjà le commit de B. A doit l’intégrer avant de pousser. Si les deux versions modifient la même ligne, le pull peut afficher `CONFLICT (content): Merge conflict in tictactoe.py`.

#### 2. Quelles modifications viennent de A et de B ? Comment les combiner ?

Dans le conflit local, le texte de A (« Jeu pour deux joueurs ») apparaît entre `<<<<<<< HEAD` et `=======`. Celui de B (« Morpion en console ») suit le séparateur. La résolution combine les deux descriptions en « Morpion en console pour deux joueurs » et supprime les marqueurs.

#### 3. Quel état affiche git status après l’édition puis après git add ?

Après l’édition, Git indique encore `both modified`. Après `git add`, Git considère le conflit comme résolu. Le commit termine la fusion.

### 7 à 9 · Branches

#### 4. Combien de branches au départ ? Que désigne l’astérisque ?

Dans le scénario du cours, seule `main` existe au départ. Dans la copie utilisée pour publier le jeu, il y avait aussi une branche de sauvegarde, `solution-locale`. L’astérisque indique la branche active.

#### 5. Quelle est la première ligne de git status après le changement de branche ?

La première ligne du statut est `On branch victoire` avec Git en anglais.

#### 6. Où sont main, origin/main et victoire avant l’envoi ? Combien de commits d’avance ?

Avant la première publication, `main` pointait sur `f2fcd77` et `victoire` sur `4e35f39`, trois commits plus loin. Le dépôt distant était vide. Après publication, `origin/main` pointait également sur `f2fcd77`.

#### 7. Pourquoi le premier git push de victoire échoue-t-il ?

Si la branche locale ne suit encore aucune branche distante, un simple `git push` peut échouer avec le message `The current branch victoire has no upstream branch`. La commande `git push -u origin victoire` établit le suivi. Dans ce dépôt, les deux branches ont été publiées ensemble avec `-u`, donc cette erreur ne s’est pas produite.

#### 8. Sur GitHub, la page principale montre-t-elle les conditions de victoire ? Pourquoi ?

Avant la fusion, GitHub montrait le contenu de `main`. Il fallait sélectionner `victoire` pour voir la détection du gagnant.

### 10 et 11 · Relecture

#### 9. Combien de commits dans la demande ? Que signifient le vert et le rouge ?

La [première PR](https://github.com/Loann777/tictactoe/pull/1) contient trois commits. Le vert indique les ajouts et le rouge les suppressions.

#### 10. Quelle différence entre victoire et origin/victoire ?

`victoire` désigne la branche locale. `origin/victoire` indique son dernier état distant connu après synchronisation.

#### 11. Après une correction, que devient la demande ? Faut-il en ouvrir une autre ?

Un nouveau commit poussé sur la même branche met à jour la PR ouverte. Il suffit de demander une nouvelle relecture.

#### 12. Que contient main après la fusion ?

Le commit de fusion `7e89454` a ajouté à `main` les conditions de victoire, la détection du match nul et les tests. Les [deuxième](https://github.com/Loann777/tictactoe/pull/2) et [troisième](https://github.com/Loann777/tictactoe/pull/3) demandes ont ensuite simplifié ces vérifications.

### 12 · Match nul

#### 13. Combien de cases grille_pleine examine-t-elle ? Combien d’appels par partie ?

La recherche s’arrête à la première case vide et inspecte donc de 1 à 9 cases. La fonction est appelée après chaque coup valide sans victoire, soit 4 fois pour une victoire au cinquième coup, 8 pour une victoire au neuvième et 9 pour un nul.

#### 14. Quel est le nombre maximal de coups ? Comment le programme connaît-il le nombre joué ?

Neuf cases donnent neuf coups valides au maximum. Le numéro du joueur indique seulement à qui est le tour. Le compteur `coups` indique combien de cases ont été remplies.

#### 15. Comment suivre ce nombre sans parcourir la grille ? Faut-il conserver grille_pleine ?

Partir de zéro et ajouter un juste après chaque placement réussi. Une saisie refusée ne modifie rien. Le compteur rend inutile la fonction `grille_pleine()`.

#### 16. Comment traiter une victoire au dernier coup ?

Vérifier d’abord la victoire. Par exemple, avec `1 2 3 4 5 7 8 6 9`, X gagne sur la diagonale 1-5-9 en remplissant la dernière case.

### 13 · Victoire

#### 17. Combien de lignes dans la première fonction ? Quelles répétitions voyez-vous ?

Elle occupait 12 lignes, définition comprise. Elle répétait huit fois la comparaison de trois cases avec le symbole.

#### 18. Combien d’alignements gagnants existent ? Listez-les avec les numéros des cases.

Les lignes sont 1-2-3, 4-5-6 et 7-8-9. Les colonnes sont 1-4-7, 2-5-8 et 3-6-9. Les diagonales sont 1-5-9 et 3-5-7.

#### 19. Quels alignements peuvent changer après un coup en 5, en 1 ou en 2 ?

Seuls les alignements qui passent par la dernière case peuvent changer.

| Case jouée | Alignements à vérifier | Nombre |
|---|---|---:|
| 5 (centre) | 4-5-6, 2-5-8, 1-5-9, 3-5-7 | 4 |
| 1 (coin) | 1-2-3, 1-4-7, 1-5-9 | 3 |
| 2 (bord) | 1-2-3, 2-5-8 | 2 |

#### 20. Quel joueur faut-il vérifier ? Combien d’alignements au maximum ?

Seul le joueur qui vient de poser son symbole peut créer une nouvelle ligne gagnante. Au centre, quatre alignements sont possibles, le maximum.

#### 21. Quelle simplification avez-vous choisie et pourquoi ?

La fonction parcourt les huit triplets de cases et ignore ceux qui ne contiennent pas la dernière case jouée. Une seule comparaison avec `all()` remplace les huit comparaisons répétées. La fonction renvoie `True` dès qu’elle trouve un alignement gagnant.
