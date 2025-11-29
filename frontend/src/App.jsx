import { useState } from 'react'
import SearchForm from './components/SearchForm'
import BusinessList from './components/BusinessList'
import './App.css'

function App() {
  const [businesses, setBusinesses] = useState([])
  const [loading, setLoading] = useState(false)
  const [exporting, setExporting] = useState(false)
  const [error, setError] = useState(null)
  const [searchInfo, setSearchInfo] = useState(null)
  const [filter, setFilter] = useState('all') // 'all', 'without-website', 'with-website'

  const searchBusinesses = async (ville, categorie = 'commerces') => {
    setLoading(true)
    setError(null)
    setBusinesses([])
    setSearchInfo(null)

    try {
      const endpoint = categorie === 'commerces' ? '/api/search' : '/api/search-category'
      const body = categorie === 'commerces' 
        ? { ville } 
        : { ville, categorie }

      const response = await fetch(endpoint, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(body),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.error || 'Erreur lors de la recherche')
      }

      setBusinesses(data.commerces || [])
      setSearchInfo({
        ville: data.ville,
        categorie: data.categorie,
        total: data.total
      })
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const exportToPdf = async () => {
    if (filteredBusinesses.length === 0) return

    setExporting(true)
    try {
      const response = await fetch('/api/export-pdf', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          commerces: filteredBusinesses,
          ville: searchInfo?.ville || 'Ville',
          categorie: searchInfo?.categorie || '',
          filtre: filter
        }),
      })

      if (!response.ok) {
        throw new Error('Erreur lors de l\'export PDF')
      }

      // Télécharger le fichier
      const blob = await response.blob()
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `commerces_${searchInfo?.ville?.replace(/\s+/g, '_') || 'export'}.pdf`
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
    } catch (err) {
      setError(err.message)
    } finally {
      setExporting(false)
    }
  }

  const filteredBusinesses = businesses.filter(business => {
    if (filter === 'without-website') return !business.aSiteWeb
    if (filter === 'with-website') return business.aSiteWeb
    return true
  })

  const stats = {
    total: businesses.length,
    withWebsite: businesses.filter(b => b.aSiteWeb).length,
    withoutWebsite: businesses.filter(b => !b.aSiteWeb).length
  }

  return (
    <div className="app">
      <header className="header">
        <div className="header-content">
          <h1>🔍 Business Finder</h1>
          <p>Trouvez des commerces sans site web et proposez-leur vos services</p>
        </div>
      </header>

      <main className="main">
        <SearchForm onSearch={searchBusinesses} loading={loading} />

        {error && (
          <div className="error-message">
            <span className="error-icon">⚠️</span>
            <span>{error}</span>
          </div>
        )}

        {searchInfo && !loading && (
          <div className="results-header">
            <div className="search-info">
              <h2>
                Résultats pour "{searchInfo.ville}"
                {searchInfo.categorie && searchInfo.categorie !== 'commerces' && (
                  <span className="category-badge">{searchInfo.categorie}</span>
                )}
              </h2>
              <div className="stats">
                <div className="stat">
                  <span className="stat-value">{stats.total}</span>
                  <span className="stat-label">Total</span>
                </div>
                <div className="stat stat-success">
                  <span className="stat-value">{stats.withoutWebsite}</span>
                  <span className="stat-label">Sans site web</span>
                </div>
                <div className="stat stat-info">
                  <span className="stat-value">{stats.withWebsite}</span>
                  <span className="stat-label">Avec site web</span>
                </div>
              </div>
            </div>

            <div className="filter-buttons">
              <button 
                className={`filter-btn ${filter === 'all' ? 'active' : ''}`}
                onClick={() => setFilter('all')}
              >
                Tous ({stats.total})
              </button>
              <button 
                className={`filter-btn filter-btn-success ${filter === 'without-website' ? 'active' : ''}`}
                onClick={() => setFilter('without-website')}
              >
                🎯 Sans site web ({stats.withoutWebsite})
              </button>
              <button 
                className={`filter-btn filter-btn-info ${filter === 'with-website' ? 'active' : ''}`}
                onClick={() => setFilter('with-website')}
              >
                Avec site web ({stats.withWebsite})
              </button>
              
              <button 
                className="export-btn"
                onClick={exportToPdf}
                disabled={exporting || filteredBusinesses.length === 0}
              >
                {exporting ? (
                  <>
                    <span className="btn-spinner"></span>
                    Export...
                  </>
                ) : (
                  <>
                    📄 Exporter PDF
                  </>
                )}
              </button>
            </div>
          </div>
        )}

        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>Recherche des commerces en cours...</p>
          </div>
        )}

        {!loading && filteredBusinesses.length > 0 && (
          <BusinessList businesses={filteredBusinesses} />
        )}

        {!loading && searchInfo && filteredBusinesses.length === 0 && (
          <div className="no-results">
            <span className="no-results-icon">📭</span>
            <p>Aucun commerce trouvé avec ce filtre</p>
          </div>
        )}
      </main>

      <footer className="footer">
        <p>💼 Business Finder - Trouvez vos prochains clients</p>
      </footer>
    </div>
  )
}

export default App
