# 🔍 Business Finder

Application pour trouver des commerces sans site web afin de leur proposer des services de création de sites.

## 📁 Structure du projet

```
Recuperation/
├── backend/           # API Flask
│   ├── app.py         # Application principale
│   ├── requirements.txt
│   ├── .env           # Configuration (clé API Google)
│   └── README.md
│
├── frontend/          # Interface React + Vite
│   ├── src/
│   │   ├── components/
│   │   │   ├── SearchForm.jsx
│   │   │   ├── BusinessList.jsx
│   │   │   └── BusinessCard.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   └── README.md
│
└── README.md          # Ce fichier
```

## 🚀 Installation rapide

### 1. Configuration de l'API Google Places

1. Allez sur [Google Cloud Console](https://console.cloud.google.com/)
2. Créez un nouveau projet ou sélectionnez un projet existant
3. Activez l'API **"Places API (New)"**
4. Créez une clé API dans "Identifiants"
5. Copiez la clé dans `backend/.env`

### 2. Lancer le Backend

```powershell
cd backend

# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement
.\venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Lancer le serveur
python app.py
```

Le backend sera accessible sur http://localhost:5000

### 3. Lancer le Frontend

```powershell
cd frontend

# Installer les dépendances
npm install

# Lancer le serveur de développement
npm run dev
```

Le frontend sera accessible sur http://localhost:3000

## 🎯 Fonctionnalités

- **Recherche par ville** : Entrez le nom d'une ville pour trouver les commerces
- **Filtrage par catégorie** : Restaurants, coiffeurs, garages, etc.
- **Filtrage par site web** : Affichez uniquement les commerces sans site web
- **Informations détaillées** : Nom, adresse, téléphone, note, avis
- **Interface moderne** : Design épuré et responsive

## 💼 Utilisation commerciale

Cette application est conçue pour identifier les commerces qui n'ont pas de site web, 
vous permettant de les contacter pour leur proposer vos services de création de sites.

Les commerces sans site web sont mis en évidence avec :
- Un badge vert "🎯 Sans site"
- Un bandeau "💼 Opportunité commerciale"
- Un filtre dédié pour les afficher exclusivement

## 🔧 API Endpoints

### POST /api/search
Recherche tous les commerces d'une ville.

```json
{
  "ville": "Lyon"
}
```

### POST /api/search-category
Recherche par catégorie spécifique.

```json
{
  "ville": "Lyon",
  "categorie": "restaurants"
}
```

### GET /api/health
Vérifie l'état du serveur et la configuration de l'API.

## 📝 Notes

- L'API Google Places a des quotas et des coûts associés
- Les résultats sont limités à 20 commerces par recherche
- Assurez-vous de sécuriser votre clé API en production
