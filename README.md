# Projet final Python — Gestion des dépenses personnelles

Application console permettant de gérer ses dépenses personnelles :
profil utilisateur, ajout, modification, suppression, recherche,
filtrage et statistiques des dépenses, avec sauvegarde des données
dans un fichier JSON entre les exécutions du programme.

Dépôt GitHub : https://github.com/emile741/projet-final-python

## Comment lancer le programme

Il faut Python 3. Dans un terminal, depuis le dossier du projet :

```bash
cd ~/projet-final-python
python3 main.py
```

(Sur Windows, la commande équivalente est `py main.py`.)

Le menu principal permet de gérer le profil (option 1, avec un
sous-menu), les dépenses (options 2 à 8) et de sauvegarder
(option 9). L'option `0` ferme le programme.

## Sauvegarde des données

Les données sont gardées dans le fichier `donnees.json`, créé
dans le dossier du projet lors de la première sauvegarde.

**Important :** les changements ne sont pas gardés automatiquement.
Il faut choisir l'option `9` (Sauvegarder les données) avant de
quitter avec `0`, sinon les changements de la session sont perdus.

Au démarrage, le programme recharge automatiquement le contenu de
`donnees.json` s'il existe. Le fichier ressemble à ceci :

```json
{
    "utilisateur": {
        "prenom": "Nadine",
        "nom": "Nadou",
        "age": 20,
        "courriel": "nadine.nadou@email.com"
    },
    "depenses": [
        {
            "numero": 1,
            "montant": 45.5,
            "categorie": "Transport",
            "date": "2026-12-01",
            "description": "Essence"
        }
    ]
}
```

Pour repartir avec des données vides, il suffit de supprimer
`donnees.json`. Le fichier n'est pas suivi par Git (voir
`.gitignore`), il est recréé à chaque sauvegarde.

## Structure du projet

```
projet-final-python/
├── main.py            # Menu interactif (point d'entrée)
├── utilisateur.py     # Profil utilisateur : saisir, afficher, modifier
├── depenses.py        # Dépenses : CRUD, recherche, filtres, statistiques
├── persistance.py     # Sauvegarde et chargement JSON
├── tests.py           # Scénarios de tests
├── donnees.json       # Créé à la première sauvegarde (non suivi par Git)
└── README.md
```

## Lancer les tests

```bash
python3 -m unittest tests -v
```

Les tests couvrent les quatre étapes : utilisateur, dépenses
(ajout, suppression, modification, affichage, recherche, filtres
et statistiques), menu interactif et persistance JSON.

## Étapes du projet

- [x] Initialisation Git et dépôt GitHub
- [x] Étape 1 — Gestion de l'utilisateur (`utilisateur.py`)
- [x] Étape 2 — Gestion des dépenses (`depenses.py`)
- [x] Étape 3 — Menu interactif (`main.py`)
- [x] Étape 4 — Persistance des données JSON (`persistance.py`)
- [x] Tests finaux et livraison (ZIP + GitHub)

Chaque fonctionnalité a été développée dans un commit Git distinct,
avec un message descriptif, conformément aux consignes.
