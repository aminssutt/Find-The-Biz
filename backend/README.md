# Backend Flask - Recherche de commerces

## Installation

1. Créer un environnement virtuel :
```bash
python -m venv venv
```

2. Activer l'environnement :
- Windows : `venv\Scripts\activate`
- Mac/Linux : `source venv/bin/activate`

3. Installer les dépendances :
```bash
pip install -r requirements.txt
```

4. Configurer la clé API Google :
- Allez sur https://console.cloud.google.com/
- Créez un projet ou sélectionnez un projet existant
- Activez l'API "Places API (New)"
- Créez une clé API
- Copiez la clé dans le fichier `.env`

5. Lancer le serveur :
```bash
python app.py
```

Le serveur sera accessible sur http://localhost:5000

## Endpoints

### POST /api/search
Recherche les commerces dans une ville.

```json
{
  "ville": "Lyon"
}
```

### POST /api/search-category
Recherche par catégorie dans une ville.

```json
{
  "ville": "Lyon",
  "categorie": "restaurants"
}
```

### GET /api/health
Vérifie l'état du serveur.
