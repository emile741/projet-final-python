# Programme principal - étape 2 en cours : utilisateur + dépenses.
# Le menu interactif sera ajouté à l'étape 3.

from depenses import ajouter_depense, afficher_depenses
from utilisateur import (
    afficher_utilisateur,
    modifier_utilisateur,
    saisir_utilisateur,
)


def main():
    utilisateur = {}

    saisir_utilisateur(utilisateur)
    afficher_utilisateur(utilisateur)

    modifier_utilisateur(utilisateur)
    afficher_utilisateur(utilisateur)

    print()
    depenses = []
    ajouter_depense(depenses)
    afficher_depenses(depenses)


if __name__ == "__main__":
    main()
