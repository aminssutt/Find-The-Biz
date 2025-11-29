from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Clé API Google Places (à configurer dans .env)
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')

def search_places_in_city(city_name, page_token=None):
    """
    Recherche les commerces dans une ville via Google Places API (New)
    """
    if not GOOGLE_API_KEY:
        return {"error": "Clé API Google non configurée"}, 500
    
    # Utilisation de l'API Text Search (New)
    url = "https://places.googleapis.com/v1/places:searchText"
    
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": GOOGLE_API_KEY,
        "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.types,places.websiteUri,places.primaryType,places.nationalPhoneNumber,places.rating,places.userRatingCount"
    }
    
    payload = {
        "textQuery": f"commerces à {city_name}",
        "languageCode": "fr",
        "maxResultCount": 20
    }
    
    if page_token:
        payload["pageToken"] = page_token
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json(), 200
    except requests.exceptions.RequestException as e:
        return {"error": f"Erreur API Google: {str(e)}"}, 500


def get_place_details(place_id):
    """
    Récupère les détails d'un lieu via Google Places API (New)
    """
    url = f"https://places.googleapis.com/v1/places/{place_id}"
    
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": GOOGLE_API_KEY,
        "X-Goog-FieldMask": "id,displayName,formattedAddress,types,websiteUri,primaryType,nationalPhoneNumber,rating,userRatingCount"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return None


@app.route('/api/search', methods=['POST'])
def search_businesses():
    """
    Endpoint principal pour rechercher les commerces d'une ville
    """
    data = request.get_json()
    
    if not data or 'ville' not in data:
        return jsonify({"error": "Le paramètre 'ville' est requis"}), 400
    
    ville = data['ville'].strip()
    if not ville:
        return jsonify({"error": "Le nom de la ville ne peut pas être vide"}), 400
    
    # Rechercher les commerces
    result, status_code = search_places_in_city(ville)
    
    if status_code != 200:
        return jsonify(result), status_code
    
    places = result.get('places', [])
    
    # Formater les résultats
    businesses = []
    for place in places:
        business = {
            "id": place.get('id', ''),
            "nom": place.get('displayName', {}).get('text', 'Non disponible'),
            "adresse": place.get('formattedAddress', 'Adresse non disponible'),
            "type": format_place_type(place.get('primaryType', '')),
            "types": [format_place_type(t) for t in place.get('types', [])[:3]],
            "telephone": place.get('nationalPhoneNumber', ''),
            "siteWeb": place.get('websiteUri', None),
            "aSiteWeb": bool(place.get('websiteUri')),
            "note": place.get('rating'),
            "nombreAvis": place.get('userRatingCount', 0)
        }
        businesses.append(business)
    
    return jsonify({
        "ville": ville,
        "total": len(businesses),
        "commerces": businesses
    })


@app.route('/api/search-category', methods=['POST'])
def search_by_category():
    """
    Recherche par catégorie spécifique dans une ville
    """
    data = request.get_json()
    
    if not data or 'ville' not in data:
        return jsonify({"error": "Le paramètre 'ville' est requis"}), 400
    
    ville = data['ville'].strip()
    categorie = data.get('categorie', 'commerces')
    
    if not ville:
        return jsonify({"error": "Le nom de la ville ne peut pas être vide"}), 400
    
    if not GOOGLE_API_KEY:
        return jsonify({"error": "Clé API Google non configurée"}), 500
    
    url = "https://places.googleapis.com/v1/places:searchText"
    
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": GOOGLE_API_KEY,
        "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.types,places.websiteUri,places.primaryType,places.nationalPhoneNumber,places.rating,places.userRatingCount"
    }
    
    payload = {
        "textQuery": f"{categorie} à {ville}",
        "languageCode": "fr",
        "maxResultCount": 20
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        result = response.json()
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Erreur API Google: {str(e)}"}), 500
    
    places = result.get('places', [])
    
    businesses = []
    for place in places:
        business = {
            "id": place.get('id', ''),
            "nom": place.get('displayName', {}).get('text', 'Non disponible'),
            "adresse": place.get('formattedAddress', 'Adresse non disponible'),
            "type": format_place_type(place.get('primaryType', '')),
            "types": [format_place_type(t) for t in place.get('types', [])[:3]],
            "telephone": place.get('nationalPhoneNumber', ''),
            "siteWeb": place.get('websiteUri', None),
            "aSiteWeb": bool(place.get('websiteUri')),
            "note": place.get('rating'),
            "nombreAvis": place.get('userRatingCount', 0)
        }
        businesses.append(business)
    
    return jsonify({
        "ville": ville,
        "categorie": categorie,
        "total": len(businesses),
        "commerces": businesses
    })


def format_place_type(type_string):
    """
    Formate le type de lieu pour l'affichage
    """
    if not type_string:
        return "Commerce"
    
    # Dictionnaire de traduction des types courants
    type_translations = {
        "restaurant": "Restaurant",
        "bakery": "Boulangerie",
        "cafe": "Café",
        "bar": "Bar",
        "store": "Magasin",
        "clothing_store": "Magasin de vêtements",
        "shoe_store": "Magasin de chaussures",
        "jewelry_store": "Bijouterie",
        "furniture_store": "Magasin de meubles",
        "electronics_store": "Magasin d'électronique",
        "book_store": "Librairie",
        "florist": "Fleuriste",
        "hair_care": "Coiffeur",
        "beauty_salon": "Salon de beauté",
        "spa": "Spa",
        "gym": "Salle de sport",
        "pharmacy": "Pharmacie",
        "supermarket": "Supermarché",
        "grocery_store": "Épicerie",
        "convenience_store": "Supérette",
        "hardware_store": "Quincaillerie",
        "home_goods_store": "Magasin de décoration",
        "pet_store": "Animalerie",
        "car_dealer": "Concessionnaire auto",
        "car_repair": "Garage auto",
        "gas_station": "Station-service",
        "bank": "Banque",
        "insurance_agency": "Assurance",
        "real_estate_agency": "Agence immobilière",
        "lawyer": "Avocat",
        "accountant": "Comptable",
        "dentist": "Dentiste",
        "doctor": "Médecin",
        "hospital": "Hôpital",
        "veterinary_care": "Vétérinaire",
        "school": "École",
        "university": "Université",
        "library": "Bibliothèque",
        "movie_theater": "Cinéma",
        "night_club": "Boîte de nuit",
        "lodging": "Hébergement",
        "hotel": "Hôtel",
        "travel_agency": "Agence de voyage",
        "laundry": "Laverie",
        "locksmith": "Serrurier",
        "plumber": "Plombier",
        "electrician": "Électricien",
        "painter": "Peintre",
        "moving_company": "Déménageur",
        "storage": "Stockage",
        "meal_delivery": "Livraison de repas",
        "meal_takeaway": "À emporter",
        "food": "Alimentation",
        "point_of_interest": "Point d'intérêt",
        "establishment": "Établissement"
    }
    
    return type_translations.get(type_string.lower(), type_string.replace('_', ' ').title())


@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Endpoint de vérification de santé
    """
    return jsonify({
        "status": "ok",
        "api_configured": bool(GOOGLE_API_KEY)
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
