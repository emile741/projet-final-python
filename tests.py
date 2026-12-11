# Tests du projet.
# Pour les lancer : python3 -m unittest tests -v
# Les saisies clavier sont simulées avec mock pour ne pas
# avoir à taper au clavier à chaque test.

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from utilisateur import (
    afficher_utilisateur,
    modifier_utilisateur,
    saisir_utilisateur,
)


def simuler_saisies(*saisies):
    # fait semblant que l'utilisateur tape les saisies dans l'ordre
    return patch("builtins.input", side_effect=list(saisies))


class TestUtilisateur(unittest.TestCase):
    # tests de l'étape 1

    def test_saisir_utilisateur_remplit_le_dictionnaire(self):
        utilisateur = {}
        with simuler_saisies("Nadine", "Nadou", "20", "nadine.nadou@email.com"):
            utilisateur_retourne = saisir_utilisateur(utilisateur)
        self.assertIs(utilisateur_retourne, utilisateur)
        self.assertEqual(
            utilisateur,
            {
                "prenom": "Nadine",
                "nom": "Nadou",
                "age": 20,
                "courriel": "nadine.nadou@email.com",
            },
        )

    def test_saisir_utilisateur_refuse_age_invalide_puis_accepte(self):
        utilisateur = {}
        with simuler_saisies(
            "Nadine", "Nadou", "abc", "-5", "25", "nadine@email.com"
        ):
            saisir_utilisateur(utilisateur)
        self.assertEqual(utilisateur["age"], 25)

    def test_saisir_utilisateur_refuse_courriel_invalide_puis_accepte(self):
        utilisateur = {}
        with simuler_saisies(
            "Nadine", "Nadou", "20", "pasUNcourriel", "nadine@email.com"
        ):
            saisir_utilisateur(utilisateur)
        self.assertEqual(utilisateur["courriel"], "nadine@email.com")

    def test_afficher_utilisateur_affiche_les_champs(self):
        utilisateur = {
            "prenom": "Nadine",
            "nom": "Nadou",
            "age": 20,
            "courriel": "nadine.nadou@email.com",
        }
        affichage = io.StringIO()
        with redirect_stdout(affichage):
            afficher_utilisateur(utilisateur)
        texte_affiche = affichage.getvalue()
        self.assertIn("Nadine", texte_affiche)
        self.assertIn("Nadou", texte_affiche)
        self.assertIn("20", texte_affiche)
        self.assertIn("nadine.nadou@email.com", texte_affiche)

    def test_afficher_utilisateur_vide(self):
        affichage = io.StringIO()
        with redirect_stdout(affichage):
            afficher_utilisateur({})
        self.assertIn("Aucune information", affichage.getvalue())

    def test_modifier_utilisateur_conserve_valeurs_si_entree(self):
        utilisateur = {
            "prenom": "Nadine",
            "nom": "Nadou",
            "age": 20,
            "courriel": "nadine.nadou@email.com",
        }
        with simuler_saisies("", "", "", ""):
            modifier_utilisateur(utilisateur)
        self.assertEqual(utilisateur["prenom"], "Nadine")
        self.assertEqual(utilisateur["age"], 20)

    def test_modifier_utilisateur_change_les_valeurs(self):
        utilisateur = {
            "prenom": "Nadine",
            "nom": "Nadou",
            "age": 20,
            "courriel": "nadine.nadou@email.com",
        }
        with simuler_saisies("Karim", "Tremblay", "30", "karim@email.com"):
            modifier_utilisateur(utilisateur)
        self.assertEqual(
            utilisateur,
            {
                "prenom": "Karim",
                "nom": "Tremblay",
                "age": 30,
                "courriel": "karim@email.com",
            },
        )

    def test_modifier_utilisateur_vide_propose_la_saisie(self):
        utilisateur = {}
        with simuler_saisies("Nadine", "Nadou", "20", "nadine@email.com"):
            modifier_utilisateur(utilisateur)
        self.assertEqual(utilisateur["prenom"], "Nadine")


if __name__ == "__main__":
    unittest.main(verbosity=2)
