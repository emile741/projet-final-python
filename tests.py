"""Scénarios de tests du projet.

Exécution : python3 -m unittest tests -v

Les tests couvrent chaque étape au fur et à mesure de son
développement. Les saisies clavier sont simulées avec
``unittest.mock.patch`` afin de rendre les tests automatisables.
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from utilisateur import (
    afficher_utilisateur,
    modifier_utilisateur,
    saisir_utilisateur,
)


def simuler_saisies(*valeurs):
    """Retourne un patch de builtins.input rejouant les valeurs données."""
    return patch("builtins.input", side_effect=list(valeurs))


class TestUtilisateur(unittest.TestCase):
    """Étape 1 — Gestion de l'utilisateur."""

    def test_saisir_utilisateur_remplit_le_dictionnaire(self):
        utilisateur = {}
        with simuler_saisies("Nadine", "Nadou", "20", "nadine.nadou@email.com"):
            resultat = saisir_utilisateur(utilisateur)
        self.assertIs(resultat, utilisateur)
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
        sortie = io.StringIO()
        with redirect_stdout(sortie):
            afficher_utilisateur(utilisateur)
        texte = sortie.getvalue()
        self.assertIn("Nadine", texte)
        self.assertIn("Nadou", texte)
        self.assertIn("20", texte)
        self.assertIn("nadine.nadou@email.com", texte)

    def test_afficher_utilisateur_vide(self):
        sortie = io.StringIO()
        with redirect_stdout(sortie):
            afficher_utilisateur({})
        self.assertIn("Aucune information", sortie.getvalue())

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
