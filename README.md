Git-Tac-Toe

Morpion en Python pour deux joueurs sur le même ordinateur. X commence. Chaque joueur choisit une case libre de 1 à 9. Le premier qui aligne trois symboles gagne.

Pour jouer, ouvre le dossier du projet dans Git Bash et tape python tictactoe.py.

Pour lancer les huit tests, tape python -m unittest -v.

Question 1 — Pourquoi le premier envoi de A est-il refusé ? Quel message donne le pull ?

Le serveur possède déjà le commit de B. A doit l’intégrer avant de pousser. Si les deux versions modifient la même ligne, le pull peut afficher CONFLICT (content): Merge conflict in tictactoe.py.

Question 2 — Quelles modifications viennent de A et de B ? Comment les combiner ?

Dans le conflit local, le texte de A (« Jeu pour deux joueurs ») apparaît entre <<<<<<< HEAD et =======. Celui de B (« Morpion en console ») suit le séparateur. La résolution combine les deux descriptions en « Morpion en console pour deux joueurs » et supprime les marqueurs.

Question 3 — Quel état affiche git status après l’édition puis après git add ?

Après l’édition, Git indique encore both modified. Après git add, Git considère le conflit comme résolu. Le commit termine la fusion.

Question 4 — Combien de branches au départ ? Que désigne l’astérisque ?

Dans le scénario du cours, seule main existe au départ. Dans la copie utilisée pour publier le jeu, il y avait aussi une branche de sauvegarde, solution-locale. L’astérisque indique la branche active.

Question 5 — Quelle est la première ligne de git status après le changement de branche ?

La première ligne du statut est On branch victoire avec Git en anglais.

Question 6 — Où sont main, origin/main et victoire avant l’envoi ? Combien de commits d’avance ?

Avant la première publication, main pointait sur f2fcd77 et victoire sur 4e35f39, trois commits plus loin. Le dépôt distant était vide. Après publication, origin/main pointait également sur f2fcd77.

Question 7 — Pourquoi le premier git push de victoire échoue-t-il ?

Si la branche locale ne suit encore aucune branche distante, un simple git push peut échouer avec le message The current branch victoire has no upstream branch. La commande git push -u origin victoire établit le suivi. Dans ce dépôt, les deux branches ont été publiées ensemble avec -u, donc cette erreur ne s’est pas produite.

Question 8 — Sur GitHub, la page principale montre-t-elle les conditions de victoire ? Pourquoi ?

Avant la fusion, GitHub montrait le contenu de main. Il fallait sélectionner victoire pour voir la détection du gagnant.

Question 9 — Combien de commits dans la demande ? Que signifient le vert et le rouge ?

La première PR contient trois commits. Le vert indique les ajouts et le rouge les suppressions.

Question 10 — Quelle différence entre victoire et origin/victoire ?

victoire désigne la branche locale. origin/victoire indique son dernier état distant connu après synchronisation.

Question 11 — Après une correction, que devient la demande ? Faut-il en ouvrir une autre ?

Un nouveau commit poussé sur la même branche met à jour la PR ouverte. Il suffit de demander une nouvelle relecture.

Question 12 — Que contient main après la fusion ?

Le commit de fusion 7e89454 a ajouté à main les conditions de victoire, la détection du match nul et les tests. Les deuxième et troisième demandes ont ensuite simplifié ces vérifications.

Question 13 — Combien de cases grille_pleine examine-t-elle ? Combien d’appels par partie ?

La recherche s’arrête à la première case vide et inspecte donc de 1 à 9 cases. La fonction est appelée après chaque coup valide sans victoire, soit 4 fois pour une victoire au cinquième coup, 8 pour une victoire au neuvième et 9 pour un nul.

Question 14 — Quel est le nombre maximal de coups ? Comment le programme connaît-il le nombre joué ?

Neuf cases donnent neuf coups valides au maximum. Avant la modification, le numéro du joueur indiquait seulement à qui était le tour. Le compteur coups indique maintenant le nombre de cases remplies.

Question 15 — Comment suivre ce nombre sans parcourir la grille ? Faut-il conserver grille_pleine ?

Partir de zéro et ajouter un juste après chaque placement réussi. Une saisie refusée ne modifie rien. Le compteur rend inutile la fonction grille_pleine().

Question 16 — Comment traiter une victoire au dernier coup ?

Vérifier d’abord la victoire. Par exemple, avec 1 2 3 4 5 7 8 6 9, X gagne sur la diagonale 1-5-9 en remplissant la dernière case.

Question 17 — Combien de lignes dans la première fonction ? Quelles répétitions voyez-vous ?

Elle occupait 12 lignes, définition comprise. Elle répétait huit fois la comparaison de trois cases avec le symbole.

Question 18 — Combien d’alignements gagnants existent ? Listez-les avec les numéros des cases.

Les lignes sont 1-2-3, 4-5-6 et 7-8-9. Les colonnes sont 1-4-7, 2-5-8 et 3-6-9. Les diagonales sont 1-5-9 et 3-5-7.

Question 19 — Quels alignements peuvent changer après un coup en 5, en 1 ou en 2 ?

Seuls les alignements qui passent par la dernière case peuvent changer. En 5, on vérifie 4-5-6, 2-5-8, 1-5-9 et 3-5-7. En 1, on vérifie 1-2-3, 1-4-7 et 1-5-9. En 2, on vérifie 1-2-3 et 2-5-8.

Question 20 — Quel joueur faut-il vérifier ? Combien d’alignements au maximum ?

Seul le joueur qui vient de poser son symbole peut créer une nouvelle ligne gagnante. Au centre, quatre alignements sont possibles, le maximum.

Question 21 — Quelle simplification avez-vous choisie et pourquoi ?

La fonction parcourt les huit triplets de cases et ignore ceux qui ne contiennent pas la dernière case jouée. Une seule comparaison avec all() remplace les huit comparaisons répétées. La fonction renvoie True dès qu’elle trouve un alignement gagnant.
