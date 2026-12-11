# Module de gestion des dépenses.
# Une dépense est un dictionnaire avec :
# numero, montant, categorie, date et description.

from datetime import datetime


def _saisir_categorie(message="Catégorie : "):
    # redemande tant que la catégorie est vide
    while True:
        categorie_saisie = input(message).strip()
        if categorie_saisie:
            return categorie_saisie
        print("Erreur : la catégorie ne peut pas être vide. Réessayez.")


def _saisir_montant(message="Montant : "):
    # redemande tant que le montant n'est pas un nombre positif
    while True:
        montant_texte = input(message).strip().replace(",", ".")
        try:
            montant = float(montant_texte)
        except ValueError:
            print("Erreur : le montant doit être un nombre. Réessayez.")
            continue
        if montant <= 0:
            print("Erreur : le montant doit être positif. Réessayez.")
            continue
        return montant


def _saisir_date(message="Date (AAAA-MM-JJ) : "):
    # redemande tant que la date n'est pas sous la forme AAAA-MM-JJ
    while True:
        date_texte = input(message).strip()
        try:
            date_convertie = datetime.strptime(date_texte, "%Y-%m-%d")
        except ValueError:
            print("Erreur : la date doit être sous la forme AAAA-MM-JJ. Réessayez.")
            continue
        return date_convertie.strftime("%Y-%m-%d")


def _saisir_numero(message="Numéro de la dépense : "):
    # redemande tant que le numéro n'est pas un entier
    while True:
        numero_texte = input(message).strip()
        try:
            numero_saisi = int(numero_texte)
        except ValueError:
            print("Erreur : le numéro doit être un nombre entier. Réessayez.")
            continue
        return numero_saisi


def _prochain_numero(depenses):
    # le prochain numéro est le plus grand numéro + 1
    plus_grand_numero = 0
    for depense in depenses:
        if depense["numero"] > plus_grand_numero:
            plus_grand_numero = depense["numero"]
    return plus_grand_numero + 1


def rechercher_depense(depenses, numero):
    # retourne l'indice de la dépense, ou -1 si le numéro n'existe pas
    for indice_depense, depense in enumerate(depenses):
        if depense["numero"] == numero:
            return indice_depense
    return -1


def ajouter_depense(depenses):
    print("--- Ajout d'une dépense ---")
    montant_saisi = _saisir_montant()
    categorie_saisie = _saisir_categorie()
    date_saisie = _saisir_date()
    description_saisie = input("Description : ").strip()

    nouvelle_depense = {
        "numero": _prochain_numero(depenses),
        "montant": montant_saisi,
        "categorie": categorie_saisie,
        "date": date_saisie,
        "description": description_saisie,
    }
    depenses.append(nouvelle_depense)
    print(f"Dépense ajoutée avec le numéro {nouvelle_depense['numero']}.")
    return nouvelle_depense


def afficher_depenses(depenses):
    if not depenses:
        print("Aucune dépense à afficher.")
        return

    print("--- Liste des dépenses ---")
    for depense in depenses:
        print(
            f"N° {depense['numero']} | {depense['date']} | "
            f"{depense['categorie']} | {depense['montant']:.2f} $ | "
            f"{depense['description']}"
        )


def supprimer_depense(depenses):
    numero_saisi = _saisir_numero()
    indice_depense = rechercher_depense(depenses, numero_saisi)

    if indice_depense == -1:
        print("Aucune dépense avec ce numéro.")
        return None

    depense_supprimee = depenses.pop(indice_depense)
    print(f"Dépense {numero_saisi} supprimée.")
    return depense_supprimee


def modifier_depense(depenses):
    numero_saisi = _saisir_numero()
    indice_depense = rechercher_depense(depenses, numero_saisi)

    if indice_depense == -1:
        print("Aucune dépense avec ce numéro.")
        return None

    # Entrée = on garde l'ancienne valeur, sinon on remplace
    depense_a_modifier = depenses[indice_depense]
    print("--- Modification de la dépense ---")
    print("(Appuyez sur Entrée pour conserver la valeur actuelle.)")

    montant_texte = input(f"Montant [{depense_a_modifier['montant']:.2f}] : ").strip()
    while montant_texte:
        montant_texte = montant_texte.replace(",", ".")
        try:
            montant = float(montant_texte)
        except ValueError:
            print("Erreur : le montant doit être un nombre. Réessayez.")
            montant_texte = input(
                f"Montant [{depense_a_modifier['montant']:.2f}] : "
            ).strip()
            continue
        if montant <= 0:
            print("Erreur : le montant doit être positif. Réessayez.")
            montant_texte = input(
                f"Montant [{depense_a_modifier['montant']:.2f}] : "
            ).strip()
            continue
        depense_a_modifier["montant"] = montant
        break

    categorie_saisie = input(
        f"Catégorie [{depense_a_modifier['categorie']}] : "
    ).strip()
    if categorie_saisie:
        depense_a_modifier["categorie"] = categorie_saisie

    date_saisie = input(f"Date [{depense_a_modifier['date']}] : ").strip()
    while date_saisie:
        try:
            date_convertie = datetime.strptime(date_saisie, "%Y-%m-%d")
        except ValueError:
            print("Erreur : la date doit être sous la forme AAAA-MM-JJ. Réessayez.")
            date_saisie = input(
                f"Date [{depense_a_modifier['date']}] : "
            ).strip()
            continue
        depense_a_modifier["date"] = date_convertie.strftime("%Y-%m-%d")
        break

    description_saisie = input(
        f"Description [{depense_a_modifier['description']}] : "
    ).strip()
    if description_saisie:
        depense_a_modifier["description"] = description_saisie

    print("Dépense modifiée.")
    return depense_a_modifier


def filtrer_par_categorie(depenses, categorie):
    # retourne les dépenses de cette catégorie, sans tenir compte
    # des majuscules (transport trouve Transport)
    categorie_voulue = categorie.strip().lower()
    depenses_trouvees = []
    for depense in depenses:
        if depense["categorie"].strip().lower() == categorie_voulue:
            depenses_trouvees.append(depense)
    return depenses_trouvees


def filtrer_par_montant(depenses, montant_minimum, montant_maximum):
    # retourne les dépenses entre le montant minimum et maximum, inclus
    if montant_minimum > montant_maximum:
        return []
    depenses_trouvees = []
    for depense in depenses:
        if montant_minimum <= depense["montant"] <= montant_maximum:
            depenses_trouvees.append(depense)
    return depenses_trouvees


def filtrer_par_periode(depenses, date_debut, date_fin):
    # les dates sont en format AAAA-MM-JJ, on peut les comparer directement
    if date_debut > date_fin:
        return []
    depenses_trouvees = []
    for depense in depenses:
        if date_debut <= depense["date"] <= date_fin:
            depenses_trouvees.append(depense)
    return depenses_trouvees


def calculer_total_depenses(depenses):
    # additionne le montant de toutes les dépenses
    montant_total = 0.0
    for depense in depenses:
        montant_total += depense["montant"]
    return round(montant_total, 2)


def calculer_depense_moyenne(depenses):
    if not depenses:
        return 0.0
    montant_total = calculer_total_depenses(depenses)
    return round(montant_total / len(depenses), 2)


def trouver_depense_plus_elevee(depenses):
    # retourne la dépense qui a le plus gros montant, ou None si vide
    if not depenses:
        return None
    depense_plus_elevee = depenses[0]
    for depense in depenses:
        if depense["montant"] > depense_plus_elevee["montant"]:
            depense_plus_elevee = depense
    return depense_plus_elevee


def calculer_total_par_categorie(depenses):
    # retourne un dictionnaire : catégorie -> montant total
    totaux_par_categorie = {}
    for depense in depenses:
        categorie_depense = depense["categorie"]
        if categorie_depense not in totaux_par_categorie:
            totaux_par_categorie[categorie_depense] = 0.0
        totaux_par_categorie[categorie_depense] += depense["montant"]
    for categorie_depense in totaux_par_categorie:
        totaux_par_categorie[categorie_depense] = round(
            totaux_par_categorie[categorie_depense], 2
        )
    return totaux_par_categorie


def afficher_statistiques(depenses):
    if not depenses:
        print("Aucune dépense à analyser.")
        return

    print("--- Statistiques des dépenses ---")
    print(f"Montant total : {calculer_total_depenses(depenses):.2f} $")
    print(f"Dépense moyenne : {calculer_depense_moyenne(depenses):.2f} $")

    depense_plus_elevee = trouver_depense_plus_elevee(depenses)
    print(
        f"Dépense la plus élevée : {depense_plus_elevee['montant']:.2f} $ "
        f"({depense_plus_elevee['description']}, "
        f"n° {depense_plus_elevee['numero']})"
    )

    print("Total par catégorie :")
    totaux_par_categorie = calculer_total_par_categorie(depenses)
    for categorie_depense in totaux_par_categorie:
        montant_categorie = totaux_par_categorie[categorie_depense]
        print(f"  {categorie_depense} : {montant_categorie:.2f} $")
