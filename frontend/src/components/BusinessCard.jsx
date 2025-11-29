import './BusinessCard.css'

function BusinessCard({ business, index }) {
  const renderStars = (rating) => {
    if (!rating) return null
    const stars = []
    const fullStars = Math.floor(rating)
    const hasHalfStar = rating % 1 >= 0.5

    for (let i = 0; i < fullStars; i++) {
      stars.push(<span key={i} className="star full">★</span>)
    }
    if (hasHalfStar) {
      stars.push(<span key="half" className="star half">★</span>)
    }
    const emptyStars = 5 - Math.ceil(rating)
    for (let i = 0; i < emptyStars; i++) {
      stars.push(<span key={`empty-${i}`} className="star empty">★</span>)
    }

    return stars
  }

  return (
    <div 
      className={`business-card ${business.aSiteWeb ? 'has-website' : 'no-website'}`}
      style={{ animationDelay: `${index * 0.05}s` }}
    >
      <div className="card-header">
        <div className="card-title-row">
          <h3 className="business-name">{business.nom}</h3>
          <span className={`website-badge ${business.aSiteWeb ? 'badge-info' : 'badge-success'}`}>
            {business.aSiteWeb ? '🌐 Site web' : '🎯 Sans site'}
          </span>
        </div>
        <span className="business-type">{business.type}</span>
      </div>

      <div className="card-body">
        <div className="info-row">
          <span className="info-icon">📍</span>
          <span className="info-text">{business.adresse}</span>
        </div>

        {business.telephone && (
          <div className="info-row">
            <span className="info-icon">📞</span>
            <a href={`tel:${business.telephone}`} className="info-link">
              {business.telephone}
            </a>
          </div>
        )}

        {business.siteWeb && (
          <div className="info-row">
            <span className="info-icon">🔗</span>
            <a 
              href={business.siteWeb} 
              target="_blank" 
              rel="noopener noreferrer"
              className="info-link website-link"
            >
              {new URL(business.siteWeb).hostname}
            </a>
          </div>
        )}

        {business.note && (
          <div className="rating-row">
            <div className="stars">
              {renderStars(business.note)}
            </div>
            <span className="rating-text">
              {business.note.toFixed(1)} ({business.nombreAvis} avis)
            </span>
          </div>
        )}

        {business.types && business.types.length > 0 && (
          <div className="tags">
            {business.types.slice(0, 3).map((type, idx) => (
              <span key={idx} className="tag">{type}</span>
            ))}
          </div>
        )}
      </div>

      {!business.aSiteWeb && (
        <div className="card-footer">
          <div className="opportunity-badge">
            💼 Opportunité commerciale
          </div>
        </div>
      )}
    </div>
  )
}

export default BusinessCard
