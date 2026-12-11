# Programme principal : menu interactif de l'application.
# Les données sont sauvegardées dans donnees.json (étape 4).

from datetime import datetime

from depenses import (
    afficher_depenses,
    afficher_statistiques,
    ajouter_depense,
    filtrer_par_categorie,
    filtrer_par_montant,
    filtrer_par_periode,
    modifier_depense,
    rechercher_depense,
    supprimer_depense,
)
from persistance import charger_donnees, sauvegarder_donnees
from utilisateur import (
    afficher_utilisateur,
    modifier_utilisateur,
    saisir_utilisateur,
)


def _demander_nombre_entier(message):
    # redemande tant que ce n'est pas un nombre entier
    while True:
        nombre_texte = input(message).strip()
        try:
            nombre_entier = int(nombre_texte)
        except ValueError:
            print("Erreur : entrez un nombre entier. Réessayez.")
            continue
        return nombre_entier


def _demander_montant(message):
    # redemande tant que ce n'est pas un montant positif ou nul
    while True:
        montant_texte = input(message).strip().replace(",", ".")
        try:
            montant = float(montant_texte)
        except ValueError:
            print("Erreur : le montant doit être un nombre. Réessayez.")
            continue
        if montant < 0:
            print("Erreur : le montant ne peut pas être négatif. Réessayez.")
            continue
        return montant


def _demander_date(message):
    # redemande tant que la date n'est pas sous la forme AAAA-MM-JJ
    while True:
        date_texte = input(message).strip()
        try:
            date_convertie = datetime.strptime(date_texte, "%Y-%m-%d")
        except ValueError:
            print("Erreur : la date doit être sous la forme AAAA-MM-JJ. Réessayez.")
            continue
        return date_convertie.strftime("%Y-%m-%d")


def afficher_menu_principal():
    print()
    print("===== Gestion des dépenses personnelles =====")
    print("1. Gérer le profil utilisateur")
    print("2. Ajouter une dépense")
    print("3. Modifier une dépense")
    print("4. Supprimer une dépense")
    print("5. Afficher toutes les dépenses")
    print("6. Rechercher une dépense")
    print("7. Filtrer les dépenses")
    print("8. Afficher les statistiques")
    print("9. Sauvegarder les données")
    print("0. Quitter")


def gerer_profil_utilisateur(utilisateur):
    # sous-menu pour le profil utilisateur
    while True:
        print()
        print("--- Profil utilisateur ---")
        print("1. Saisir les informations de l'utilisateur")
        print("2. Afficher les informations de l'utilisateur")
        print("3. Modifier les informations de l'utilisateur")
        print("0. Retour au menu principal")

        choix_profil = _demander_nombre_entier("Votre choix : ")
        if choix_profil == 1:
            saisir_utilisateur(utilisateur)
        elif choix_profil == 2:
            afficher_utilisateur(utilisateur)
        elif choix_profil == 3:
            modifier_utilisateur(utilisateur)
        elif choix_profil == 0:
            break
        else:
            print("Choix invalide. Réessayez.")


def menu_filtres(depenses):
    # sous-menu pour filtrer les dépenses
    while True:
        print()
        print("--- Filtrer les dépenses ---")
        print("1. Par catégorie")
        print("2. Par montant")
        print("3. Par période")
        print("0. Retour au menu principal")

        choix_filtre = _demander_nombre_entier("Votre choix : ")
        if choix_filtre == 1:
            categorie_demandee = input("Catégorie : ").strip()
            depenses_trouvees = filtrer_par_categorie(depenses, categorie_demandee)
            afficher_depenses(depenses_trouvees)
        elif choix_filtre == 2:
            montant_minimum = _demander_montant("Montant minimum : ")
            montant_maximum = _demander_montant("Montant maximum : ")
            depenses_trouvees = filtrer_par_montant(
                depenses, montant_minimum, montant_maximum
            )
            afficher_depenses(depenses_trouvees)
        elif choix_filtre == 3:
            date_debut = _demander_date("Date de début (AAAA-MM-JJ) : ")
            date_fin = _demander_date("Date de fin (AAAA-MM-JJ) : ")
            depenses_trouvees = filtrer_par_periode(depenses, date_debut, date_fin)
            afficher_depenses(depenses_trouvees)
        elif choix_filtre == 0:
            break
        else:
            print("Choix invalide. Réessayez.")


def main():
    # au démarrage, on recharge les données sauvegardées s'il y en a
    utilisateur, depenses = charger_donnees()

    while True:
        afficher_menu_principal()
        choix = _demander_nombre_entier("Votre choix : ")

        if choix == 1:
            gerer_profil_utilisateur(utilisateur)
        elif choix == 2:
            ajouter_depense(depenses)
        elif choix == 3:
            modifier_depense(depenses)
        elif choix == 4:
            supprimer_depense(depenses)
        elif choix == 5:
            afficher_depenses(depenses)
        elif choix == 6:
            numero_demande = _demander_nombre_entier(
                "Numéro de la dépense à rechercher : "
            )
            indice_depense = rechercher_depense(depenses, numero_demande)
            if indice_depense == -1:
                print("Aucune dépense avec ce numéro.")
            else:
                depense_trouvee = depenses[indice_depense]
                print(
                    f"N° {depense_trouvee['numero']} | {depense_trouvee['date']} | "
                    f"{depense_trouvee['categorie']} | "
                    f"{depense_trouvee['montant']:.2f} $ | "
                    f"{depense_trouvee['description']}"
                )
        elif choix == 7:
            menu_filtres(depenses)
        elif choix == 8:
            afficher_statistiques(depenses)
        elif choix == 9:
            sauvegarder_donnees(utilisateur, depenses)
            print("Données sauvegardées dans donnees.json.")
        elif choix == 0:
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    main()
