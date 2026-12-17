import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import tictactoe as jeu


class TestPartie(unittest.TestCase):
    def jouer(self, coups, resultat):
        sortie = io.StringIO()
        with patch("builtins.input", side_effect=coups) as saisie:
            with redirect_stdout(sortie):
                jeu.main()
        self.assertEqual(saisie.call_count, len(coups))
        self.assertEqual(sortie.getvalue().splitlines()[-1], resultat)
        return sortie.getvalue()

    def test_huit_alignements(self):
        for combinaison in ("123", "456", "789", "147", "258", "369", "159", "357"):
            for symbole in ("X", "O"):
                with self.subTest(combinaison=combinaison, symbole=symbole):
                    grille = [" "] * 9
                    with patch.object(jeu, "grille", grille):
                        for case in combinaison:
                            grille[int(case) - 1] = symbole
                        for case in combinaison:
                            self.assertTrue(jeu.verifie_victoire(symbole, int(case)))
                        grille[int(combinaison[0]) - 1] = " "
                        self.assertFalse(jeu.verifie_victoire(symbole))

    def test_ligne(self):
        self.jouer("14253", "Le joueur 1 a gagné !")

    def test_colonne(self):
        self.jouer("12457", "Le joueur 1 a gagné !")

    def test_diagonales(self):
        self.jouer("213549", "Le joueur 2 a gagné !")
        self.jouer("31527", "Le joueur 1 a gagné !")

    def test_nul_apres_case_occupee(self):
        self.jouer("1123546879", "Match nul")

    def test_nul(self):
        self.jouer("123546879", "Match nul")

    def test_victoire_au_neuvieme_coup(self):
        self.jouer("123457869", "Le joueur 1 a gagné !")

    def test_erreurs_sans_perdre_le_tour(self):
        texte = self.jouer(["", "0", "10", "Q", " 1 ", "1", "4", "2", "5", "3"],
                           "Le joueur 1 a gagné !")
        self.assertEqual(texte.count("Entrez un chiffre"), 4)
        self.assertEqual(texte.count("déjà occupée"), 1)
        self.assertEqual(texte.count("Vous avez sélectionné"), 5)
        self.assertIn("| X | X | X |", texte)


if __name__ == "__main__":
    unittest.main()
