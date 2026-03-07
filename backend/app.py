from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import requests
import os
import re
from dotenv import load_dotenv
from io import BytesIO
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

load_dotenv()

app = Flask(__name__)
CORS(app)

# Clé API Google Places (à configurer dans .env)
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')


def sanitize_filename_fragment(value, fallback='export'):
    """
    Nettoie une valeur pour un nom de fichier sûr.
    """
    cleaned_value = re.sub(r'[^a-zA-Z0-9_-]+', '_', str(value).strip())
    cleaned_value = re.sub(r'_+', '_', cleaned_value).strip('_')
    return cleaned_value[:60] or fallback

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
        "status": "ok"
    })


@app.route('/api/export-pdf', methods=['POST'])
def export_pdf():
    """
    Génère un PDF avec la liste des commerces
    """
    data = request.get_json()
    
    if not data or 'commerces' not in data:
        return jsonify({"error": "La liste des commerces est requise"}), 400
    
    commerces = data['commerces']
    if not isinstance(commerces, list):
        return jsonify({"error": "Le paramètre 'commerces' doit être une liste"}), 400

    ville = data.get('ville', 'Ville inconnue')
    categorie = data.get('categorie', '')
    filtre = data.get('filtre', 'all')
    
    # Créer le PDF en mémoire
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=A4,
        rightMargin=1.5*cm,
        leftMargin=1.5*cm,
        topMargin=1.5*cm,
        bottomMargin=1.5*cm
    )
    
    elements = []
    styles = getSampleStyleSheet()
    
    # Style pour le titre
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=12,
        textColor=colors.HexColor('#1a1a2e')
    )
    
    # Style pour le sous-titre
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=12,
        spaceAfter=20,
        textColor=colors.HexColor('#64748b')
    )
    
    # Titre
    filtre_text = ""
    if filtre == 'without-website':
        filtre_text = " - Sans site web"
    elif filtre == 'with-website':
        filtre_text = " - Avec site web"
    
    titre = f"Liste des commerces - {ville}"
    if categorie and categorie != 'commerces':
        titre = f"{categorie.title()} - {ville}"
    
    elements.append(Paragraph(titre + filtre_text, title_style))
    
    # Sous-titre avec date et nombre
    date_str = datetime.now().strftime("%d/%m/%Y à %H:%M")
    sous_titre = f"Exporté le {date_str} • {len(commerces)} résultat(s)"
    elements.append(Paragraph(sous_titre, subtitle_style))
    
    # Préparer les données du tableau
    table_data = [['Nom', 'Adresse', 'Téléphone', 'Site Web']]
    
    for commerce in commerces:
        nom = commerce.get('nom', 'N/A')
        adresse = commerce.get('adresse', 'N/A')
        telephone = commerce.get('telephone', '-')
        site_web = 'Oui' if commerce.get('aSiteWeb') else 'Non'
        
        # Tronquer les textes trop longs
        if len(nom) > 35:
            nom = nom[:32] + '...'
        if len(adresse) > 45:
            adresse = adresse[:42] + '...'
        
        table_data.append([nom, adresse, telephone or '-', site_web])
    
    # Créer le tableau
    col_widths = [5*cm, 7*cm, 3*cm, 2*cm]
    table = Table(table_data, colWidths=col_widths, repeatRows=1)
    
    # Style du tableau
    table_style = TableStyle([
        # En-tête
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        
        # Corps du tableau
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor('#1a1a2e')),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('ALIGN', (2, 1), (2, -1), 'CENTER'),
        ('ALIGN', (3, 1), (3, -1), 'CENTER'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        
        # Bordures
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e2e8f0')),
        
        # Alternance de couleurs
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8fafc')]),
    ])
    
    # Colorer la colonne "Site Web" selon la valeur
    for i, row in enumerate(table_data[1:], start=1):
        if row[3] == 'Non':
            table_style.add('TEXTCOLOR', (3, i), (3, i), colors.HexColor('#16a34a'))
            table_style.add('FONTNAME', (3, i), (3, i), 'Helvetica-Bold')
        else:
            table_style.add('TEXTCOLOR', (3, i), (3, i), colors.HexColor('#0284c7'))
    
    table.setStyle(table_style)
    elements.append(table)
    
    # Ajouter un espace et une note de bas de page
    elements.append(Spacer(1, 1*cm))
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.HexColor('#94a3b8')
    )
    elements.append(Paragraph("Généré par Business Finder - Trouvez vos prochains clients", footer_style))
    
    # Construire le PDF
    doc.build(elements)
    
    # Retourner le PDF
    buffer.seek(0)
    
    # Nom du fichier
    safe_city_fragment = sanitize_filename_fragment(ville, fallback='ville')
    filename = f"commerces_{safe_city_fragment}_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf"
    
    return send_file(
        buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=filename
    )


if __name__ == '__main__':
    app.run(debug=True, port=5000)
