import { useState } from 'react'
import './SearchForm.css'

const categories = [
  { value: 'commerces', label: 'Tous les commerces' },
  { value: 'restaurants', label: 'Restaurants' },
  { value: 'boulangeries', label: 'Boulangeries' },
  { value: 'coiffeurs', label: 'Coiffeurs' },
  { value: 'garages auto', label: 'Garages auto' },
  { value: 'plombiers', label: 'Plombiers' },
  { value: 'électriciens', label: 'Électriciens' },
  { value: 'fleuristes', label: 'Fleuristes' },
  { value: 'boutiques vêtements', label: 'Boutiques de vêtements' },
  { value: 'salons de beauté', label: 'Salons de beauté' },
  { value: 'agences immobilières', label: 'Agences immobilières' },
  { value: 'avocats', label: 'Avocats' },
  { value: 'comptables', label: 'Comptables' },
  { value: 'médecins', label: 'Médecins' },
  { value: 'dentistes', label: 'Dentistes' },
]

function SearchForm({ onSearch, loading }) {
  const [ville, setVille] = useState('')
  const [categorie, setCategorie] = useState('commerces')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (ville.trim()) {
      onSearch(ville.trim(), categorie)
    }
  }

  return (
    <form className="search-form" onSubmit={handleSubmit}>
      <div className="form-row">
        <div className="input-group">
          <label htmlFor="ville">📍 Ville</label>
          <input
            type="text"
            id="ville"
            value={ville}
            onChange={(e) => setVille(e.target.value)}
            placeholder="Ex: Lyon, Paris, Marseille..."
            disabled={loading}
            autoComplete="off"
          />
        </div>

        <div className="input-group">
          <label htmlFor="categorie">🏷️ Catégorie</label>
          <select
            id="categorie"
            value={categorie}
            onChange={(e) => setCategorie(e.target.value)}
            disabled={loading}
          >
            {categories.map((cat) => (
              <option key={cat.value} value={cat.value}>
                {cat.label}
              </option>
            ))}
          </select>
        </div>

        <button 
          type="submit" 
          className="search-btn"
          disabled={loading || !ville.trim()}
        >
          {loading ? (
            <>
              <span className="btn-spinner"></span>
              Recherche...
            </>
          ) : (
            <>
              🔍 Rechercher
            </>
          )}
        </button>
      </div>
    </form>
  )
}

export default SearchForm
