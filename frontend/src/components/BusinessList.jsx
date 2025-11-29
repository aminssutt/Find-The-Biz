import BusinessCard from './BusinessCard'
import './BusinessList.css'

function BusinessList({ businesses }) {
  return (
    <div className="business-list">
      {businesses.map((business, index) => (
        <BusinessCard 
          key={business.id || index} 
          business={business} 
          index={index}
        />
      ))}
    </div>
  )
}

export default BusinessList
