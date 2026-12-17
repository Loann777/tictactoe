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
        if len(saisie) != 1 or saisie not in "123456789":
            print("Entrez un chiffre de 1 à 9.")
            continue
        position = int(saisie)
        if grille[position - 1] != " ":
            print("Cette case est déjà occupée.")
            continue
        return position


def verifie_victoire(symbole):
    g = grille
    return (
        g[0] == g[1] == g[2] == symbole
        or g[3] == g[4] == g[5] == symbole
        or g[6] == g[7] == g[8] == symbole
        or g[0] == g[3] == g[6] == symbole
        or g[1] == g[4] == g[7] == symbole
        or g[2] == g[5] == g[8] == symbole
        or g[0] == g[4] == g[8] == symbole
        or g[2] == g[4] == g[6] == symbole
    )


def grille_pleine():
    return " " not in grille


def main():
    grille[:] = [" "] * 9
    print("Git-Tac-Toe | Joueur 1 (X) et joueur 2 (O)")
    print("Alignez trois symboles en ligne, en colonne ou en diagonale.")
    print("Choisissez une case libre à tour de rôle.")
    joueur = 1
    while True:
        affiche_grille()
        position = demande_position(joueur)
        print(f"Vous avez sélectionné {position}")
        symbole = "X" if joueur == 1 else "O"
        grille[position - 1] = symbole
        if verifie_victoire(symbole):
            affiche_grille()
            print(f"Le joueur {joueur} a gagné !")
            return
        if grille_pleine():
            affiche_grille()
            print("Match nul")
            return
        joueur = 3 - joueur


if __name__ == "__main__":
    main()
