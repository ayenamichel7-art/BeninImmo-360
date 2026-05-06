# BeninImmo 360 🇧🇯

**BeninImmo 360** est une plateforme immobilière moderne et premium dédiée au marché béninois. Elle permet de mettre en relation propriétaires et locataires avec une expérience utilisateur fluide, sécurisée et esthétique.

![BeninImmo 360 Banner](./app/static/assets/hero-banner.png)

## ✨ Fonctionnalités

- **Interface Premium** : Design moderne avec Tailwind CSS, Google Fonts (Outfit) et Glassmorphism.
- **Catalogue de Biens** : Recherche multicritère (prix, localisation) et affichage dynamique des annonces.
- **Détails Immobiliers** : Galerie photo interactive, description détaillée et localisation précise via Leaflet Maps.
- **Espace Propriétaire** : Tableau de bord pour publier des annonces et suivre ses revenus.
- **Espace Locataire** : Suivi des locations et historique des paiements (Simulation Mobile Money).
- **Backend Robuste** : API propulsée par FastAPI et SQLAlchemy (SQLite).
- **SEO Ready** : Structure HTML sémantique pour un meilleur référencement.

## 🚀 Installation Rapide

### 1. Prérequis
- Python 3.9+
- Node.js & npm (pour compiler le CSS)

### 2. Configuration du Backend
```bash
# Créer un environnement virtuel
python3 -m venv .venv
source .venv/bin/activate  # Sur Linux/Mac

# Installer les dépendances
pip install -r requirements.txt

# Initialiser et alimenter la base de données
python init_db.py
python seed.py
```

### 3. Configuration du Frontend (CSS)
```bash
npm install
npm run build:css
```

### 4. Lancement
```bash
uvicorn main:app --reload
```
Le site sera disponible sur [http://127.0.0.1:8000](http://127.0.0.1:8000).

## 📁 Structure du Projet

```text
├── app/
│   ├── api/          # Endpoints FastAPI (auth, listings, payments, etc.)
│   ├── static/       # Fichiers statiques (HTML, CSS, JS, Assets)
│   ├── database.py   # Configuration SQLAlchemy
│   ├── models.py     # Modèles de données
│   └── schemas.py    # Schémas Pydantic
├── uploads/          # Stockage des images téléchargées
├── main.py           # Point d'entrée de l'application
├── requirements.txt  # Dépendances Python
└── package.json      # Scripts Tailwind CSS
```

## 🛠 Technologies utilisées

- **Backend** : FastAPI, SQLAlchemy, Pydantic, SQLite.
- **Frontend** : HTML5, Tailwind CSS, JavaScript (Vanilla), Leaflet.js.
- **Design** : Google Fonts, Unsplash.

## 📝 Licence

Ce projet est sous licence propriétaire. Tous droits réservés à Ayena Michel.

---
Développé avec ❤️ pour le secteur immobilier au Bénin.
