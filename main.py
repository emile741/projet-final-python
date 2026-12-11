"""Point d'entrée de l'application de gestion des dépenses personnelles.

Étape 1 : démonstration de la gestion du profil utilisateur
(module ``utilisateur.py``). Le menu interactif sera ajouté à l'étape 3.
"""

from utilisateur import (
    afficher_utilisateur,
    modifier_utilisateur,
    saisir_utilisateur,
)


def main():
    """Crée le dictionnaire utilisateur et teste ses fonctions."""
    utilisateur = {}

    saisir_utilisateur(utilisateur)
    afficher_utilisateur(utilisateur)

    modifier_utilisateur(utilisateur)
    afficher_utilisateur(utilisateur)


if __name__ == "__main__":
    main()
