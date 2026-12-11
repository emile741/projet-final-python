# Programme principal - pour l'instant on teste juste l'utilisateur.
# Le menu interactif sera ajouté à l'étape 3.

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


if __name__ == "__main__":
    main()
