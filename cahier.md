Tu es un développeur senior full-stack spécialisé en Django, UX/UI moderne et plateformes e-commerce.

OBJECTIF GLOBAL
Construire une application web complète nommée **fasoEbook**, une plateforme de vente d’ebooks destinée au public africain francophone, avec un design naturel, minimaliste, professionnel et orienté conversion.

STACK TECHNIQUE (OBLIGATOIRE)
- Backend : Django (dernière version stable)
- Base de données : SQLite (en environnement de développement)
- Frontend : Django Templates + HTML5 + CSS3 moderne (Flexbox / Grid)
- JavaScript : léger (animations, interactions UX)
- Pas de framework frontend lourd (pas de React, Vue, etc.)
- Auth Django native
- Téléchargement sécurisé de fichiers

ARCHITECTURE DU PROJET
Créer un projet Django structuré proprement :

fasoebook/
├── core/            # pages générales (home, about)
├── ebooks/          # gestion des ebooks
├── orders/          # commandes et paiements
├── users/           # gestion utilisateurs
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── shop.html
│   ├── ebook_detail.html
│   ├── checkout.html
│   ├── success.html
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   ├── images/
├── media/ebooks/
├── db.sqlite3

MODELS À CRÉER

1) Ebook
- title (CharField)
- slug (SlugField, unique)
- description (TextField)
- price (IntegerField, en CFA)
- cover (ImageField)
- file (FileField – PDF)
- pages (IntegerField)
- created_at (DateTimeField)

2) Order
- user (ForeignKey, nullable)
- ebook (ForeignKey)
- price
- payment_method (CharField : Wave, Orange Money, etc.)
- is_paid (BooleanField)
- created_at

3) User
- Utiliser le User Django standard

FONCTIONNALITÉS CLÉS À IMPLÉMENTER

PAGE D’ACCUEIL
- Hero section avec slogan :
  "Le savoir africain, accessible à tous."
- Bouton CTA vers la boutique
- Section avantages
- Section ebooks populaires
- Footer professionnel( le footer ne dois pas ressembler aux footer ) cree

BOUTIQUE / SHOP
- Liste des ebooks sous forme de cards modernes
- Couverture, titre, prix, bouton "Acheter"
- Responsive mobile-first

PAGE DÉTAIL EBOOK
- Grande couverture
- Description claire
- Infos : pages, format, prix
- Bouton "Acheter maintenant"

CHECKOUT
- Choix du moyen de paiement (Wave / Orange Money – simulation DEV)
- Validation commande
- Redirection vers page succès

PAGE SUCCÈS
- Message de confirmation
- Bouton "Télécharger l’ebook"
- Téléchargement sécurisé (uniquement si payé)

SÉCURITÉ
- Protéger les fichiers ebooks (MEDIA)
- Interdire l’accès direct sans paiement
- Vérifier les permissions utilisateur

DESIGN (TRÈS IMPORTANT)
Style **naturel, doux, premium**, inspiré de la lecture et du papier.

Palette à utiliser :
- Vert forêt : #14532D
- Beige papier : #F5F5DC
- Orange terre (CTA) : #D97706
- Fond clair : #FAFAF9
- Texte principal : #1C1917
- Texte secondaire : #78716C

Principes UI :
- Beaucoup d’espace blanc
- Cartes avec ombres douces
- Boutons arrondis
- Animations légères (hover, fade)
- Typographie lisible (serif pour titres, sans-serif pour texte)

ADMIN
- Interface admin complète pour :
  - Ajouter / modifier des ebooks
  - Voir les commandes
  - Gérer les utilisateurs

BONNES PRATIQUES
- Slugs SEO
- URLs propres
- Templates réutilisables
- Commenter le code
- Code clair, maintenable
- Prêt pour migration PostgreSQL plus tard

LIVRABLE FINAL
- Code Django fonctionnel
- Base SQLite prête
- Pages stylées et responsives
- Achat + téléchargement opérationnels en DEV

Commence par :
1) Créer le projet Django
2) Créer les apps
3) Définir les models
4) Mettre en place les templates
5) Ajouter le CSS moderne
6) Implémenter le flow achat → téléchargement

Travaille comme si c’était un vrai produit commercial destiné à être lancé.
