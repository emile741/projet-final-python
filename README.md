# Projet final Python — Gestion des dépenses personnelles

Application console permettant de gérer ses dépenses personnelles :
ajout, modification, suppression, recherche, filtrage, statistiques,
et persistance des données entre les exécutions grâce à des fichiers JSON.

## Structure du projet

```
projet-final-python/
├── main.py            # Point d'entrée et menu interactif
├── utilisateur.py     # Gestion du profil utilisateur (Étape 1)
├── depenses.py        # Gestion des dépenses (Étape 2)
├── persistance.py     # Sauvegarde / chargement JSON (Étape 4)
├── tests.py           # Scénarios de tests
├── donnees.json       # Créé automatiquement à l'exécution (non suivi par Git)
└── README.md
```

## Étapes du projet

- [x] Initialisation Git et dépôt GitHub
- [x] Étape 1 — Gestion de l'utilisateur (`utilisateur.py`)
- [ ] Étape 2 — Gestion des dépenses (`depenses.py`) — en cours : ajout, affichage, recherche, modification et suppression sont faits, filtres et statistiques restent à faire
- [ ] Étape 3 — Menu interactif (`main.py`)
- [ ] Étape 4 — Persistance des données JSON (`persistance.py`)
- [ ] Tests finaux et livraison (ZIP + GitHub)

Chaque fonctionnalité est développée dans un commit Git distinct
avec un message descriptif, conformément aux consignes.

## Utilisation

```bash
python3 main.py
```

> La documentation d'utilisation complète sera ajoutée au fur et à mesure
> de l'avancement du projet.
