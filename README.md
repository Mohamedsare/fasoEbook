# fasoEbook

Plateforme de vente d'ebooks destinée au public africain francophone.

## Description

fasoEbook est une application web complète construite avec Django, offrant une expérience d'achat d'ebooks moderne et intuitive. Le design est naturel, minimaliste et orienté conversion, avec une palette de couleurs inspirée de la nature et du papier.

## Stack Technique

- **Backend**: Django 4.2.7
- **Base de données**: SQLite (développement)
- **Frontend**: Django Templates + HTML5 + CSS3 moderne
- **JavaScript**: Léger (animations, interactions UX)
- **Authentification**: Django native

## Installation

1. Cloner le projet ou naviguer vers le répertoire :
```bash
cd fasoebook
```

2. Installer les dépendances (si nécessaire) :
```bash
pip install django
```

3. Appliquer les migrations :
```bash
python manage.py migrate
```

4. Créer un superutilisateur pour accéder à l'admin :
```bash
python manage.py createsuperuser
```

5. Lancer le serveur de développement :
```bash
python manage.py runserver
```

6. Accéder à l'application :
- Site web : http://127.0.0.1:8000/
- Admin : http://127.0.0.1:8000/admin/

## Structure du Projet

```
fasoebook/
├── config/          # Configuration Django
├── core/            # Pages générales (home, about)
├── ebooks/          # Gestion des ebooks
├── orders/          # Commandes et paiements
├── users/           # Gestion utilisateurs
├── templates/       # Templates HTML
├── static/          # Fichiers statiques (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
├── media/           # Fichiers uploadés (ebooks)
│   └── ebooks/
└── db.sqlite3       # Base de données SQLite
```

## Fonctionnalités

### Pages Principales

- **Page d'accueil** : Hero section, avantages, ebooks populaires
- **Boutique** : Liste de tous les ebooks disponibles
- **Détail ebook** : Informations complètes, description, prix
- **Checkout** : Choix du moyen de paiement (Wave, Orange Money, Moov Money)
- **Page succès** : Confirmation de commande et téléchargement
- **Mes commandes** : Historique des commandes de l'utilisateur

### Authentification

- Inscription
- Connexion
- Déconnexion

### Administration

Interface Django Admin complète pour :
- Gérer les ebooks (ajouter, modifier, supprimer)
- Voir et gérer les commandes
- Gérer les utilisateurs

## Modèles

### Ebook
- Titre, slug, description
- Prix (en CFA)
- Couverture (image)
- Fichier PDF
- Nombre de pages
- Date de création

### Order
- Utilisateur (optionnel)
- Ebook
- Prix payé
- Méthode de paiement
- Statut de paiement
- Date de création

## Design

### Palette de Couleurs

- **Vert forêt** : #14532D
- **Beige papier** : #F5F5DC
- **Orange terre (CTA)** : #D97706
- **Fond clair** : #FAFAF9
- **Texte principal** : #1C1917
- **Texte secondaire** : #78716C

### Principes UI

- Beaucoup d'espace blanc
- Cartes avec ombres douces
- Boutons arrondis
- Animations légères (hover, fade)
- Typographie lisible (serif pour titres, sans-serif pour texte)
- Design responsive mobile-first

## Sécurité

- Protection des fichiers ebooks (MEDIA)
- Accès restreint aux fichiers sans paiement
- Vérification des permissions utilisateur
- Téléchargement sécurisé uniquement pour les commandes payées

## Développement

### Ajouter un ebook via l'admin

1. Se connecter à l'admin Django
2. Aller dans "Ebooks" > "Ajouter un ebook"
3. Remplir les champs :
   - Titre (le slug sera généré automatiquement)
   - Description
   - Prix en CFA
   - Couverture (image)
   - Fichier PDF
   - Nombre de pages
4. Enregistrer

### Tester le flow d'achat

1. Créer un compte utilisateur
2. Parcourir la boutique
3. Cliquer sur un ebook pour voir les détails
4. Cliquer sur "Acheter maintenant"
5. Choisir un moyen de paiement
6. Valider la commande (en développement, le paiement est simulé)
7. Télécharger l'ebook depuis la page de succès ou "Mes commandes"

## Notes de Développement

- En mode développement, les paiements sont automatiquement validés (`is_paid=True`)
- Pour la production, il faudra intégrer de vrais systèmes de paiement mobile
- La base de données SQLite peut être migrée vers PostgreSQL pour la production
- Les fichiers média doivent être servis via un serveur web en production

## Licence

Ce projet est développé pour un usage commercial.
