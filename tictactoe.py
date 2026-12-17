#!/usr/bin/env python3
"""
Description   : Morpion en console pour deux joueurs
Auteurs       : Noah Willenegger
                Loann Schiffer
Date          : 2026-12-17
Version       : 0.1.0
"""

grille = [" "] * 9


def affiche_grille():
    print("+---+---+---+")
    for debut in (0, 3, 6):
        ligne = []
        for i in range(debut, debut + 3):
            case = grille[i] if grille[i] != " " else str(i + 1)
            ligne.append(case)
        print("| " + " | ".join(ligne) + " |")
        print("+---+---+---+")


def demande_position(joueur):
    while True:
        saisie = input(f"Joueur {joueur} entrez un numéro de case de 1 à 9: ").strip()
        if len(saisie) != 1 or saisie not in "123456789":
            print("Entrez un chiffre de 1 à 9.")
            continue
        position = int(saisie)
        if grille[position - 1] != " ":
            print("Cette case est déjà occupée.")
            continue
        return position


def verifie_victoire(symbole, position=None):
    # Les numéros correspondent aux cases affichées, de 1 à 9.
    alignements = (
        (1, 2, 3), (4, 5, 6), (7, 8, 9),
        (1, 4, 7), (2, 5, 8), (3, 6, 9),
        (1, 5, 9), (3, 5, 7),
    )
    for trio in alignements:
        if position is not None and position not in trio:
            continue
        if all(grille[case - 1] == symbole for case in trio):
            return True
    return False


def main():
    grille[:] = [" "] * 9
    print("Git-Tac-Toe | Joueur 1 (X) et joueur 2 (O)")
    print("Alignez trois symboles en ligne, en colonne ou en diagonale.")
    print("Choisissez une case libre à tour de rôle.")
    coups = 0
    joueur = 1
    while True:
        affiche_grille()
        position = demande_position(joueur)
        print(f"Vous avez sélectionné {position}")
        symbole = "X" if joueur == 1 else "O"
        grille[position - 1] = symbole
        coups += 1
        if verifie_victoire(symbole, position):
            affiche_grille()
            print(f"Le joueur {joueur} a gagné !")
            return
        if coups == 9:
            affiche_grille()
            print("Match nul")
            return
        joueur = 3 - joueur


if __name__ == "__main__":
    main()
