# Tests du projet.
# Pour les lancer : python3 -m unittest tests -v
# Les saisies clavier sont simulées avec mock pour ne pas
# avoir à taper au clavier à chaque test.

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from main import (
    afficher_menu_principal,
    gerer_profil_utilisateur,
    main,
    menu_filtres,
)
from persistance import (
    charger_depenses,
    charger_donnees,
    charger_utilisateur,
    sauvegarder_depenses,
    sauvegarder_donnees,
    sauvegarder_utilisateur,
)
from depenses import (
    afficher_depenses,
    afficher_statistiques,
    ajouter_depense,
    calculer_depense_moyenne,
    calculer_total_depenses,
    calculer_total_par_categorie,
    filtrer_par_categorie,
    filtrer_par_montant,
    filtrer_par_periode,
    modifier_depense,
    rechercher_depense,
    supprimer_depense,
    trouver_depense_plus_elevee,
)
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


def depenses_exemple():
    # liste de depart pour les tests, nouvelle a chaque appel
    return [
        {
            "numero": 1,
            "montant": 45.50,
            "categorie": "Transport",
            "date": "2026-12-01",
            "description": "Essence",
        },
        {
            "numero": 2,
            "montant": 120.00,
            "categorie": "Alimentation",
            "date": "2026-12-02",
            "description": "Épicerie",
        },
        {
            "numero": 3,
            "montant": 30.00,
            "categorie": "Transport",
            "date": "2026-12-05",
            "description": "Autobus",
        },
    ]


class TestDepenses(unittest.TestCase):
    # tests de l'étape 2

    def test_rechercher_depense_existante_retourne_indice(self):
        depenses = depenses_exemple()
        self.assertEqual(rechercher_depense(depenses, 2), 1)

    def test_rechercher_depense_absente_retourne_moins_un(self):
        depenses = depenses_exemple()
        self.assertEqual(rechercher_depense(depenses, 99), -1)

    def test_ajouter_depense_dans_liste_vide_donne_numero_1(self):
        depenses = []
        with simuler_saisies("60,50", "Loisir", "2026-12-10", "Cinéma"):
            depense_ajoutee = ajouter_depense(depenses)
        self.assertEqual(len(depenses), 1)
        self.assertEqual(depense_ajoutee["numero"], 1)
        self.assertEqual(depense_ajoutee["montant"], 60.50)

    def test_ajouter_depense_numero_apres_le_plus_grand(self):
        depenses = depenses_exemple()
        with simuler_saisies("25", "Alimentation", "2026-12-11", "Restaurant"):
            depense_ajoutee = ajouter_depense(depenses)
        self.assertEqual(depense_ajoutee["numero"], 4)
        self.assertEqual(len(depenses), 4)

    def test_ajouter_depense_refuse_montant_invalide_puis_date_invalide(self):
        depenses = []
        with simuler_saisies(
            "abc", "-10", "33.25", "Transport", "01/12/2026", "2026-12-12", "Taxi"
        ):
            depense_ajoutee = ajouter_depense(depenses)
        self.assertEqual(depense_ajoutee["montant"], 33.25)
        self.assertEqual(depense_ajoutee["date"], "2026-12-12")

    def test_supprimer_depense_existante(self):
        depenses = depenses_exemple()
        with simuler_saisies("2"):
            depense_supprimee = supprimer_depense(depenses)
        self.assertEqual(depense_supprimee["numero"], 2)
        self.assertEqual(len(depenses), 2)
        self.assertEqual(rechercher_depense(depenses, 2), -1)

    def test_supprimer_depense_absente_ne_change_rien(self):
        depenses = depenses_exemple()
        with simuler_saisies("99"):
            depense_supprimee = supprimer_depense(depenses)
        self.assertIsNone(depense_supprimee)
        self.assertEqual(len(depenses), 3)

    def test_modifier_depense_change_seulement_ce_qui_est_tape(self):
        depenses = depenses_exemple()
        # numero 1, puis : montant change, categorie gardee,
        # date gardee, description changee
        with simuler_saisies("1", "50", "", "", "Plein d'essence"):
            modifier_depense(depenses)
        self.assertEqual(depenses[0]["montant"], 50.0)
        self.assertEqual(depenses[0]["categorie"], "Transport")
        self.assertEqual(depenses[0]["description"], "Plein d'essence")

    def test_modifier_depense_absente_ne_change_rien(self):
        depenses = depenses_exemple()
        with simuler_saisies("99"):
            depense_modifiee = modifier_depense(depenses)
        self.assertIsNone(depense_modifiee)
        self.assertEqual(depenses[0]["montant"], 45.50)

    def test_filtrer_par_categorie_trouve_les_bonnes_depenses(self):
        depenses = depenses_exemple()
        trouvees = filtrer_par_categorie(depenses, "Transport")
        self.assertEqual(len(trouvees), 2)
        self.assertEqual(trouvees[0]["description"], "Essence")

    def test_filtrer_par_categorie_sans_tenir_compte_des_majuscules(self):
        depenses = depenses_exemple()
        trouvees = filtrer_par_categorie(depenses, "transport")
        self.assertEqual(len(trouvees), 2)

    def test_filtrer_par_categorie_absente_donne_liste_vide(self):
        depenses = depenses_exemple()
        trouvees = filtrer_par_categorie(depenses, "Inconnue")
        self.assertEqual(trouvees, [])

    def test_filtrer_par_montant_entre_min_et_max(self):
        depenses = depenses_exemple()
        trouvees = filtrer_par_montant(depenses, 40, 100)
        self.assertEqual(len(trouvees), 1)
        self.assertEqual(trouvees[0]["montant"], 45.50)

    def test_filtrer_par_montant_bornes_incluses(self):
        depenses = depenses_exemple()
        trouvees = filtrer_par_montant(depenses, 30, 120)
        self.assertEqual(len(trouvees), 3)

    def test_filtrer_par_montant_min_plus_grand_que_max_donne_vide(self):
        depenses = depenses_exemple()
        trouvees = filtrer_par_montant(depenses, 100, 40)
        self.assertEqual(trouvees, [])

    def test_filtrer_par_periode_entre_debut_et_fin(self):
        depenses = depenses_exemple()
        trouvees = filtrer_par_periode(depenses, "2026-12-02", "2026-12-05")
        self.assertEqual(len(trouvees), 2)
        self.assertEqual(trouvees[0]["description"], "Épicerie")

    def test_filtrer_par_periode_date_debut_apres_fin_donne_vide(self):
        depenses = depenses_exemple()
        trouvees = filtrer_par_periode(depenses, "2026-12-31", "2026-12-01")
        self.assertEqual(trouvees, [])

    def test_afficher_depenses_affiche_chaque_depense(self):
        depenses = depenses_exemple()
        affichage = io.StringIO()
        with redirect_stdout(affichage):
            afficher_depenses(depenses)
        texte_affiche = affichage.getvalue()
        self.assertIn("Essence", texte_affiche)
        self.assertIn("Épicerie", texte_affiche)
        self.assertIn("120.00", texte_affiche)

    def test_afficher_depenses_vide(self):
        affichage = io.StringIO()
        with redirect_stdout(affichage):
            afficher_depenses([])
        self.assertIn("Aucune dépense", affichage.getvalue())


    def test_calculer_total_depenses(self):
        depenses = depenses_exemple()
        self.assertEqual(calculer_total_depenses(depenses), 195.50)

    def test_calculer_total_depenses_vide_donne_zero(self):
        self.assertEqual(calculer_total_depenses([]), 0.0)

    def test_calculer_depense_moyenne(self):
        depenses = depenses_exemple()
        self.assertEqual(calculer_depense_moyenne(depenses), 65.17)

    def test_calculer_depense_moyenne_vide_donne_zero(self):
        self.assertEqual(calculer_depense_moyenne([]), 0.0)

    def test_trouver_depense_plus_elevee(self):
        depenses = depenses_exemple()
        depense_plus_elevee = trouver_depense_plus_elevee(depenses)
        self.assertEqual(depense_plus_elevee["numero"], 2)
        self.assertEqual(depense_plus_elevee["montant"], 120.00)

    def test_trouver_depense_plus_elevee_vide_donne_none(self):
        self.assertIsNone(trouver_depense_plus_elevee([]))

    def test_calculer_total_par_categorie(self):
        depenses = depenses_exemple()
        totaux = calculer_total_par_categorie(depenses)
        self.assertEqual(totaux["Transport"], 75.50)
        self.assertEqual(totaux["Alimentation"], 120.00)

    def test_calculer_total_par_categorie_vide_donne_dictionnaire_vide(self):
        self.assertEqual(calculer_total_par_categorie([]), {})

    def test_afficher_statistiques(self):
        depenses = depenses_exemple()
        affichage = io.StringIO()
        with redirect_stdout(affichage):
            afficher_statistiques(depenses)
        texte_affiche = affichage.getvalue()
        self.assertIn("195.50", texte_affiche)
        self.assertIn("65.17", texte_affiche)
        self.assertIn("Épicerie", texte_affiche)
        self.assertIn("Transport : 75.50", texte_affiche)

    def test_afficher_statistiques_vide(self):
        affichage = io.StringIO()
        with redirect_stdout(affichage):
            afficher_statistiques([])
        self.assertIn("Aucune dépense", affichage.getvalue())


class TestMenu(unittest.TestCase):
    # tests de l'étape 3 (menu interactif)

    def setUp(self):
        # le menu charge donnees.json au démarrage : on remplace
        # le chargement par des données vides pour tester toujours
        # la même situation, peu importe le fichier sauvegardé
        chargeur_simule = patch("main.charger_donnees", return_value=({}, []))
        self.mock_charger_donnees = chargeur_simule.start()
        self.addCleanup(chargeur_simule.stop)

    def test_afficher_menu_principal_affiche_les_choix(self):
        affichage = io.StringIO()
        with redirect_stdout(affichage):
            afficher_menu_principal()
        texte_affiche = affichage.getvalue()
        self.assertIn("1. Gérer le profil utilisateur", texte_affiche)
        self.assertIn("9. Sauvegarder les données", texte_affiche)
        self.assertIn("0. Quitter", texte_affiche)

    def test_main_quitter_immediatement(self):
        affichage = io.StringIO()
        with simuler_saisies("0"):
            with redirect_stdout(affichage):
                main()
        self.assertIn("Au revoir", affichage.getvalue())

    def test_main_choix_invalide_puis_quitter(self):
        affichage = io.StringIO()
        with simuler_saisies("99", "0"):
            with redirect_stdout(affichage):
                main()
        self.assertIn("Choix invalide", affichage.getvalue())

    def test_main_ajouter_afficher_statistiques_puis_quitter(self):
        affichage = io.StringIO()
        # 2 = ajouter (montant, categorie, date, description)
        # 5 = afficher, 8 = statistiques, 0 = quitter
        with simuler_saisies(
            "2", "45.50", "Transport", "2026-12-01", "Essence", "5", "8", "0"
        ):
            with redirect_stdout(affichage):
                main()
        texte_affiche = affichage.getvalue()
        self.assertIn("Essence", texte_affiche)
        self.assertIn("Montant total : 45.50", texte_affiche)

    def test_main_rechercher_depense_absente(self):
        affichage = io.StringIO()
        # 6 = rechercher le numero 99, aucune depense
        with simuler_saisies("6", "99", "0"):
            with redirect_stdout(affichage):
                main()
        self.assertIn("Aucune dépense avec ce numéro", affichage.getvalue())

    def test_gerer_profil_saisir_puis_afficher_puis_retour(self):
        utilisateur = {}
        affichage = io.StringIO()
        # 1 = saisir, 2 = afficher, 0 = retour
        with simuler_saisies(
            "1", "Nadine", "Nadou", "20", "nadine@email.com", "2", "0"
        ):
            with redirect_stdout(affichage):
                gerer_profil_utilisateur(utilisateur)
        self.assertEqual(utilisateur["prenom"], "Nadine")
        self.assertIn("Nadine", affichage.getvalue())

    def test_menu_filtres_par_categorie(self):
        depenses = depenses_exemple()
        affichage = io.StringIO()
        # 1 = par categorie, Transport, 0 = retour
        with simuler_saisies("1", "Transport", "0"):
            with redirect_stdout(affichage):
                menu_filtres(depenses)
        texte_affiche = affichage.getvalue()
        self.assertIn("Essence", texte_affiche)
        self.assertNotIn("Épicerie", texte_affiche)

    def test_main_recharge_les_depenses_au_demarrage(self):
        # on simule un fichier sauvegardé qui contient déjà des dépenses
        utilisateur_exemple = {
            "prenom": "Nadine",
            "nom": "Nadou",
            "age": 20,
            "courriel": "nadine@email.com",
        }
        self.mock_charger_donnees.return_value = (
            utilisateur_exemple,
            depenses_exemple(),
        )
        affichage = io.StringIO()
        # 5 = afficher les dépenses, 0 = quitter
        with simuler_saisies("5", "0"):
            with redirect_stdout(affichage):
                main()
        self.assertIn("Épicerie", affichage.getvalue())

    def test_main_option_9_sauvegarde_les_donnees(self):
        with patch("main.sauvegarder_donnees") as mock_sauvegarde:
            with simuler_saisies("9", "0"):
                main()
        mock_sauvegarde.assert_called_once_with({}, [])


class TestPersistance(unittest.TestCase):
    # tests de l'étape 4 (fichiers JSON temporaires)

    def test_sauvegarder_puis_charger_donnees(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            nom_fichier = os.path.join(dossier_temporaire, "donnees.json")
            utilisateur = {
                "prenom": "Nadine",
                "nom": "Nadou",
                "age": 20,
                "courriel": "nadine.nadou@email.com",
            }
            depenses = depenses_exemple()
            sauvegarder_donnees(utilisateur, depenses, nom_fichier)

            utilisateur_charge, depenses_chargees = charger_donnees(nom_fichier)
            self.assertEqual(utilisateur_charge, utilisateur)
            self.assertEqual(depenses_chargees, depenses)

    def test_charger_fichier_inexistant_donne_des_donnees_vides(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            nom_fichier = os.path.join(dossier_temporaire, "inexistant.json")
            utilisateur_charge, depenses_chargees = charger_donnees(nom_fichier)
            self.assertEqual(utilisateur_charge, {})
            self.assertEqual(depenses_chargees, [])

    def test_fichier_json_a_la_structure_demandee(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            nom_fichier = os.path.join(dossier_temporaire, "donnees.json")
            utilisateur = {
                "prenom": "Nadine",
                "nom": "Nadou",
                "age": 20,
                "courriel": "nadine.nadou@email.com",
            }
            sauvegarder_donnees(utilisateur, depenses_exemple(), nom_fichier)

            with open(nom_fichier, encoding="utf-8") as fichier_donnees:
                donnees_lues = json.load(fichier_donnees)
            self.assertEqual(donnees_lues["utilisateur"]["prenom"], "Nadine")
            self.assertEqual(donnees_lues["depenses"][1]["description"], "Épicerie")

    def test_sauvegarder_utilisateur_ne_perd_pas_les_depenses(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            nom_fichier = os.path.join(dossier_temporaire, "donnees.json")
            sauvegarder_donnees({}, depenses_exemple(), nom_fichier)

            nouvel_utilisateur = {
                "prenom": "Karim",
                "nom": "Tremblay",
                "age": 30,
                "courriel": "karim@email.com",
            }
            sauvegarder_utilisateur(nouvel_utilisateur, nom_fichier)

            self.assertEqual(charger_utilisateur(nom_fichier), nouvel_utilisateur)
            self.assertEqual(charger_depenses(nom_fichier), depenses_exemple())

    def test_sauvegarder_depenses_ne_perd_pas_l_utilisateur(self):
        with tempfile.TemporaryDirectory() as dossier_temporaire:
            nom_fichier = os.path.join(dossier_temporaire, "donnees.json")
            utilisateur = {
                "prenom": "Nadine",
                "nom": "Nadou",
                "age": 20,
                "courriel": "nadine.nadou@email.com",
            }
            sauvegarder_donnees(utilisateur, [], nom_fichier)
            sauvegarder_depenses(depenses_exemple(), nom_fichier)

            self.assertEqual(charger_utilisateur(nom_fichier), utilisateur)
            self.assertEqual(charger_depenses(nom_fichier), depenses_exemple())


if __name__ == "__main__":
    unittest.main(verbosity=2)
