<div align="center">
  <h1>🔍 Find The Biz</h1>
  <p><strong>Repérez rapidement les commerces locaux sans site web pour identifier des opportunités business.</strong></p>

  <p>
    <span style="display:inline-block;padding:6px 12px;border-radius:999px;background:linear-gradient(135deg,#667eea,#764ba2);color:#fff;font-weight:600;">React + Vite</span>
    <span style="display:inline-block;padding:6px 12px;border-radius:999px;background:#1a1a2e;color:#fff;font-weight:600;">Flask API</span>
    <span style="display:inline-block;padding:6px 12px;border-radius:999px;background:#16a34a;color:#fff;font-weight:600;">Lead Generation</span>
  </p>
</div>

---

## ✨ Pourquoi ce projet ?

**Find The Biz** aide les freelances/agences à :
- trouver des commerces locaux par ville et catégorie,
- filtrer ceux qui **n'ont pas de site web**,
- exporter une liste exploitable en PDF pour la prospection.

> Objectif: transformer des données locales en opportunités commerciales concrètes.

---

## 🧱 Stack technique

- **Frontend**: React 18 + Vite
- **Backend**: Flask + Flask-CORS
- **Data**: Google Places API (New)
- **Export**: ReportLab (PDF)

---

## 🚀 Démarrage rapide

### 1) Configuration Google Places

1. Ouvrir [Google Cloud Console](https://console.cloud.google.com/)
2. Activer **Places API (New)**
3. Créer une clé API
4. Créer `backend/.env` à partir de `backend/.env.example`
5. Renseigner:

```env
GOOGLE_API_KEY=your_api_key_here
```

### 2) Lancer le backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: .\\venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

Backend disponible sur `http://localhost:5000`

### 3) Lancer le frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend disponible sur `http://localhost:3000`

---

## 🎯 Fonctionnalités principales

- 🔎 Recherche de commerces par ville
- 🗂️ Filtrage par catégorie (restaurant, coiffeur, garage...)
- 🎯 Filtre **avec/sans site web**
- 📊 Affichage des informations clés (adresse, téléphone, note)
- 📄 Export PDF prêt pour la prospection

---

## 🔌 API Endpoints

### `POST /api/search`
Recherche des commerces d'une ville.

```json
{
  "ville": "Lyon"
}
```

### `POST /api/search-category`
Recherche des commerces par catégorie.

```json
{
  "ville": "Lyon",
  "categorie": "restaurants"
}
```

### `POST /api/export-pdf`
Exporte les résultats en PDF.

### `GET /api/health`
Vérifie l'état du serveur.

---

## 🔐 Sécurité (check rapide)

- ✅ Les fichiers `.env` sont ignorés par Git (`.gitignore`)
- ✅ Le endpoint de santé ne divulgue plus l'état de configuration API
- ✅ Le nom de fichier export PDF est normalisé pour éviter les caractères dangereux
- ⚠️ À prévoir pour production: limites de requêtes (rate limiting), CORS restrictif, gestion des quotas API

---

## 💼 Cas d'usage prospection

Les commerces sans site web sont mis en avant pour prioriser vos cibles:
- badge visuel dédié,
- filtre direct,
- export PDF pour suivi commercial.

---

<div align="center">
  <sub>Palette visuelle inspirée de l'app : #667eea • #764ba2 • #16a34a • #1a1a2e</sub>
</div>
