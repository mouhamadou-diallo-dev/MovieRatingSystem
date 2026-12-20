# 🎬 Movie Rating System

**Movie Rating System** est une application en ligne de commande développée en Python et connectée à une base de données Oracle. Elle permet de gérer un catalogue de films, de rechercher des films, d'en ajouter et de consulter leurs évaluations.

## Fonctionnalités

L'application propose les fonctionnalités suivantes :

1. **Afficher tous les films** : consulter le catalogue avec les titres, les années de sortie et les genres.
2. **Rechercher un film** : rechercher un film à partir de son titre ou d'un mot-clé.
3. **Ajouter un film** : enregistrer un nouveau film et lui associer un ou plusieurs genres existants.
4. **Noter un film** : attribuer une note entre 1 et 5 et ajouter éventuellement un commentaire.
5. **Afficher les films les mieux notés** : consulter les films classés selon leur moyenne d'évaluation.

## Technologies utilisées

- **Python** : langage de programmation.
- **Oracle Database** : système de gestion de base de données relationnelle.
- **python-oracledb** : connexion entre Python et Oracle.
- **python-dotenv** : gestion des variables d'environnement.

## Structure du projet

```text
MovieRatingSystem/
│
├── sql/
│   ├── creation_insertion.sql
│   ├── creation_utilisateur.sql
│   └── requetes.sql
│
├── application.py
├── database.py
├── .env.example
├── .gitignore
├── constributions.txt
├── requirements.txt
└── README.md
```

## Modèle de données

La base de données repose sur cinq tables principales :

| Table | Description |
|---|---|
| FILM | Informations sur les films |
| GENRE | Genres disponibles |
| UTILISATEUR | Utilisateurs enregistrés |
| APPARTIENT | Association entre les films et les genres |
| NOTE | Évaluations et commentaires des utilisateurs |

Les relations entre les films et les genres sont gérées par la table intermédiaire `APPARTIENT`.

## Prérequis

Avant d'exécuter le projet, il faut disposer de :

- Python installé.
- Oracle Database installé et opérationnel.
- Un schéma Oracle contenant les tables et les séquences nécessaires au projet.

## Installation

**1. Cloner le projet**

```bash
git clone https://github.com/mouhamadou-diallo-dev/MovieRatingSystem.git
cd MovieRatingSystem
```

**2. Installer les dépendances**

```bash
pip install -r requirements.txt
```

**3. Configurer la connexion à Oracle**

Créer un fichier `.env` à partir du fichier `.env.example`.

Sous Windows :

```powershell
Copy-Item .env.example .env
```

Renseigner ensuite les paramètres de connexion :

```env
DB_USER=MOVIE_APP
DB_PASSWORD=votre_mot_de_passe
DB_HOST=localhost
DB_PORT=1521
DB_SERVICE=FREEPDB1
```

Remplacer `votre_mot_de_passe` par le mot de passe de votre utilisateur Oracle.

**4. Préparer la base de données**

Exécuter le script SQL de création et d'initialisation de la base de données avec SQL Developer ou SQL*Plus, en utilisant le schéma approprié.

Les tables et les séquences nécessaires doivent être créées avant le lancement de l'application.

## Exécution

Lancer l'application avec la commande :

```bash
python application.py
```

Le menu principal s'affiche :

```text
========== MOVIE RATING SYSTEM ==========
1. Afficher tous les films
2. Rechercher un film
3. Ajouter un film
4. Noter un film
5. Afficher les films les mieux notés
0. Quitter
=========================================
```

Saisir le numéro correspondant à la fonctionnalité souhaitée.

## Gestion des utilisateurs et des genres

Les utilisateurs et les genres sont préalablement enregistrés dans la base de données Oracle.

L'ajout d'un film consiste à sélectionner les genres déjà disponibles. De même, pour noter un film, l'utilisateur sélectionne un identifiant parmi les utilisateurs enregistrés.

Cette version ne comprend pas encore de système d'inscription ou d'authentification.

## Sécurité

- Les paramètres de connexion sont stockés dans un fichier `.env`.
- Les requêtes SQL utilisent des variables de liaison afin de transmettre les valeurs séparément des instructions SQL.
- Le fichier `.env` est exclu du dépôt Git grâce au `.gitignore`.

**Important :** ne jamais publier le fichier `.env` ou son contenu sur GitHub.

## Auteur

**Mouhamadou Diallo**

Projet universitaire réalisé dans le cadre des travaux pratiques en bases de données.

**Année universitaire : 2026–2027**