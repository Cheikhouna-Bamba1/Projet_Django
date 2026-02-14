# Application de Gestion de Produits avec Django

Cette application permet de gérer un catalogue de produits organisés par catégories, avec un système complet de CRUD, une recherche ciblée et une pagination fluide.

## Fonctionnalités

- **Gestion des Catégories** : Lister, ajouter, modifier et supprimer des catégories.
- **Gestion des Produits** : Lister, ajouter, modifier et supprimer des produits avec support d'image (Pillow).
- **Recherche Avancée** : Recherche par nom de produit, par catégorie, ou recherche globale sur les deux champs.
- **Pagination Intelligente** : Affichage paginé (5 produits par page) tout en conservant les critères de recherche.
- **Interface UI/UX Premium** : Design moderne, intuitif et responsive basé sur **Bootstrap 5**, avec des cartes, des tables épurées et des retours visuels (animations, boutons d'action stylisés).
- **Notifications** : Utilisation des messages Django pour confirmer les actions de l'utilisateur.

## Installation et Exécution

### 1. Prérequis
- Python 3.10+
- Pip (gestionnaire de paquets Python)

### 2. Clonage et Configuration
```bash
# S'assurer d'être à la racine du projet
pip install -r requirements.txt
```

### 3. Base de données
Appliquer les migrations pour initialiser la base de données SQLite :
```bash
python manage.py migrate
```

### 4. Lancer l'Application
```bash
python manage.py runserver
```
Accédez ensuite à l'adresse suivante : [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Structure des URLs

- `/produits/` : Liste principale des produits avec recherche et pagination.
- `/categories/` : Gestion des catégories.
- `/admin/` : Console d'administration Django.

---
*Développé avec Django 6.0 et Bootstrap 5.*
