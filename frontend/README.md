# Frontend React + Vite - Business Finder

## Installation

1. Installer les dépendances :
```bash
npm install
```

2. Lancer le serveur de développement :
```bash
npm run dev
```

Le frontend sera accessible sur http://localhost:3000

## Build pour production

```bash
npm run build
```

Les fichiers de production seront générés dans le dossier `dist/`.

## Configuration

Le proxy vers le backend est configuré dans `vite.config.js`. 
Les requêtes vers `/api/*` sont automatiquement redirigées vers `http://localhost:5000`.
