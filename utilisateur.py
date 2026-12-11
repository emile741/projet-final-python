"""Gestion du profil utilisateur.

Ce module contient les fonctions permettant de saisir, d'afficher
et de modifier les informations de l'utilisateur. Ces informations
sont stockées dans un dictionnaire contenant les clés suivantes :
``prenom``, ``nom``, ``age`` et ``courriel``.

Exemple :
    {
        "prenom": "Nadine",
        "nom": "Nadou",
        "age": 20,
        "courriel": "nadine.nadou@email.com"
    }
"""


def _saisir_texte_non_vide(message):
    """Demande une valeur textuelle non vide et la retourne.

    La saisie est répétée tant que l'utilisateur n'entre rien
    (ou seulement des espaces).
    """
    while True:
        valeur = input(message).strip()
        if valeur:
            return valeur
        print("Erreur : la valeur ne peut pas être vide. Réessayez.")


def _valider_courriel(courriel):
    """Return True si le courriel possède un format acceptable.

    Vérifications effectuées : aucun espace, un seul '@' sépare
    une partie locale et un domaine non vides, et le domaine
    contient un point suivi d'au moins un caractère.
    """
    if not courriel or " " in courriel:
        return False
    if courriel.count("@") != 1:
        return False
    partie_locale, domaine = courriel.split("@")
    if not partie_locale or not domaine:
        return False
    if "." not in domaine:
        return False
    avant_point, apres_point = domaine.rsplit(".", 1)
    return bool(avant_point and apres_point)


def _saisir_age(message="Entrez l'âge : "):
    """Demande un âge valide (entier positif ou nul) et le retourne."""
    while True:
        valeur = input(message).strip()
        try:
            age = int(valeur)
        except ValueError:
            print("Erreur : l'âge doit être un nombre entier. Réessayez.")
            continue
        if age < 0:
            print("Erreur : l'âge ne peut pas être négatif. Réessayez.")
            continue
        return age


def _saisir_courriel(message="Entrez le courriel : "):
    """Demande un courriel valide et le retourne."""
    while True:
        courriel = input(message).strip()
        if _valider_courriel(courriel):
            return courriel
        print("Erreur : courriel invalide. Réessayez.")


def saisir_utilisateur(utilisateur):
    """Saisit les informations de l'utilisateur dans le dictionnaire.

    Args:
        utilisateur (dict): Dictionnaire à remplir (modifié sur place).

    Returns:
        dict: Le dictionnaire ``utilisateur`` rempli et retourné.
    """
    print("--- Saisie des informations de l'utilisateur ---")
    utilisateur["prenom"] = _saisir_texte_non_vide("Entrez le prénom : ")
    utilisateur["nom"] = _saisir_texte_non_vide("Entrez le nom : ")
    utilisateur["age"] = _saisir_age()
    utilisateur["courriel"] = _saisir_courriel()
    return utilisateur


def afficher_utilisateur(utilisateur):
    """Affiche les informations contenues dans le dictionnaire utilisateur.

    Args:
        utilisateur (dict): Dictionnaire contenant les informations
            à afficher.
    """
    if not utilisateur or not utilisateur.get("prenom"):
        print("Aucune information d'utilisateur à afficher.")
        return

    print("--- Informations de l'utilisateur ---")
    print(f"Prénom   : {utilisateur.get('prenom', '')}")
    print(f"Nom      : {utilisateur.get('nom', '')}")
    print(f"Âge      : {utilisateur.get('age', '')}")
    print(f"Courriel : {utilisateur.get('courriel', '')}")


def modifier_utilisateur(utilisateur):
    """Modifie les informations de l'utilisateur.

    Pour chaque champ, la valeur actuelle est proposée : appuyer
    sur Entrée conserve la valeur actuelle, sinon la nouvelle
    valeur saisie (validée) remplace l'ancienne.

    Args:
        utilisateur (dict): Dictionnaire à modifier (modifié sur place).

    Returns:
        dict: Le dictionnaire ``utilisateur`` modifié et retourné.
    """
    if not utilisateur or not utilisateur.get("prenom"):
        print("Aucun utilisateur à modifier. Saisissez d'abord ses informations.")
        return saisir_utilisateur(utilisateur)

    print("--- Modification des informations de l'utilisateur ---")
    print("(Appuyez sur Entrée pour conserver la valeur actuelle.)")

    prenom = input(f"Prénom [{utilisateur.get('prenom', '')}] : ").strip()
    if prenom:
        utilisateur["prenom"] = prenom

    nom = input(f"Nom [{utilisateur.get('nom', '')}] : ").strip()
    if nom:
        utilisateur["nom"] = nom

    age_saisi = input(f"Âge [{utilisateur.get('age', '')}] : ").strip()
    if age_saisi:
        while True:
            try:
                age = int(age_saisi)
            except ValueError:
                print("Erreur : l'âge doit être un nombre entier. Réessayez.")
                age_saisi = input(f"Âge [{utilisateur.get('age', '')}] : ").strip()
                if not age_saisi:
                    break
                continue
            if age < 0:
                print("Erreur : l'âge ne peut pas être négatif. Réessayez.")
                age_saisi = input(f"Âge [{utilisateur.get('age', '')}] : ").strip()
                if not age_saisi:
                    break
                continue
            utilisateur["age"] = age
            break

    courriel_saisi = input(f"Courriel [{utilisateur.get('courriel', '')}] : ").strip()
    while courriel_saisi and not _valider_courriel(courriel_saisi):
        print("Erreur : courriel invalide. Réessayez (ou Entrée pour conserver).")
        courriel_saisi = input(
            f"Courriel [{utilisateur.get('courriel', '')}] : "
        ).strip()
    if courriel_saisi:
        utilisateur["courriel"] = courriel_saisi

    return utilisateur
