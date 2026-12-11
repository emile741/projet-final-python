# Module de persistance des données.
# Les données sont gardées dans un fichier JSON qui contient
# l'utilisateur et la liste des dépenses.

import json


def sauvegarder_donnees(utilisateur, depenses, nom_fichier="donnees.json"):
    # écrit l'utilisateur et les dépenses dans le fichier JSON
    donnees_a_ecrire = {
        "utilisateur": utilisateur,
        "depenses": depenses,
    }
    with open(nom_fichier, "w", encoding="utf-8") as fichier_donnees:
        json.dump(donnees_a_ecrire, fichier_donnees, ensure_ascii=False, indent=4)


def charger_donnees(nom_fichier="donnees.json"):
    # lit le fichier JSON et retourne (utilisateur, dépenses)
    # si le fichier n'existe pas encore, retourne deux valeurs vides
    try:
        with open(nom_fichier, encoding="utf-8") as fichier_donnees:
            donnees_lues = json.load(fichier_donnees)
    except FileNotFoundError:
        return {}, []
    except json.JSONDecodeError:
        print("Erreur : le fichier de données est illisible.")
        return {}, []

    utilisateur_charge = donnees_lues.get("utilisateur", {})
    depenses_chargees = donnees_lues.get("depenses", [])
    return utilisateur_charge, depenses_chargees


def sauvegarder_utilisateur(utilisateur, nom_fichier="donnees.json"):
    # sauvegarde seulement l'utilisateur, sans effacer les dépenses
    depenses_existantes = charger_depenses(nom_fichier)
    sauvegarder_donnees(utilisateur, depenses_existantes, nom_fichier)


def charger_utilisateur(nom_fichier="donnees.json"):
    utilisateur_charge, depenses_chargees = charger_donnees(nom_fichier)
    return utilisateur_charge


def sauvegarder_depenses(depenses, nom_fichier="donnees.json"):
    # sauvegarde seulement les dépenses, sans effacer l'utilisateur
    utilisateur_existant = charger_utilisateur(nom_fichier)
    sauvegarder_donnees(utilisateur_existant, depenses, nom_fichier)


def charger_depenses(nom_fichier="donnees.json"):
    # sert surtout au démarrage : recharge les dépenses sauvegardées
    utilisateur_charge, depenses_chargees = charger_donnees(nom_fichier)
    return depenses_chargees
