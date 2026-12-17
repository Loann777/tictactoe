#!/usr/bin/env python3
"""
Description   : Morpion en console pour deux joueurs
Auteurs       : [à compléter]
                [à compléter]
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
        if saisie.upper() == "Q":
            return None
        if len(saisie) != 1 or saisie not in "123456789":
            print("Entrez un chiffre de 1 à 9.")
            continue
        position = int(saisie)
        if grille[position - 1] != " ":
            print("Cette case est déjà occupée.")
            continue
        return position


def main():
    grille[:] = [" "] * 9
    print("Git-Tac-Toe | Joueur 1 (X) et joueur 2 (O)")
    print("Alignez trois symboles en ligne, en colonne ou en diagonale.")
    print("Choisissez une case libre à tour de rôle. Tapez Q pour quitter.")
    joueur = 1
    while True:
        affiche_grille()
        position = demande_position(joueur)
        if position is None:
            return
        print(f"Vous avez sélectionné {position}")
        symbole = "X" if joueur == 1 else "O"
        grille[position - 1] = symbole
        joueur = 3 - joueur


if __name__ == "__main__":
    main()
