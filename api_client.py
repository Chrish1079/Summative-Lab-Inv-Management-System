"""
External API Integration - OpenFoodFacts API
"""
import requests
from typing import Dict, Optional
from flask import request, jsonify


class OpenFoodFactsClient:
    """Client for interacting with OpenFoodFacts API"""
    
    BASE_URL = "https://world.openfoodfacts.org/api/v0"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Inventory-Management-System/1.0'
        })
    
    def get_product_by_barcode(self, barcode: str) -> Optional[Dict]:
        """
        Fetch product details by barcode
        
        Args:
            barcode: Product barcode (EAN-13, UPC, etc.)
            
        Returns:
            Dictionary with product details or None if not found
        """
        try:
            url = f"{self.BASE_URL}/product/{barcode}.json"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('status') == 1 and data.get('product'):
                product = data['product']
                return self._parse_product_data(product)
            
            return None
        except requests.exceptions.RequestException as e:
            print(f"Error fetching product by barcode: {e}")
            return None
    
    def search_product_by_name(self, name: str, limit: int = 1) -> Optional[Dict]:
        """
        Search for products by name
        
        Args:
            name: Product name to search for
            limit: Maximum number of results to return
            
        Returns:
            Dictionary with product details of the first result or None
        """
        try:
            url = f"{self.BASE_URL}/cgi/search.pl"
            params = {
                'search_terms': name,
                'search_simple': 1,
                'action': 'process',
                'json': 1,
                'page_size': limit
            }
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('products') and len(data['products']) > 0:
                product = data['products'][0]
                return self._parse_product_data(product)
            
            return None
        except requests.exceptions.RequestException as e:
            print(f"Error searching product by name: {e}")
            return None
    
    def _parse_product_data(self, product: Dict) -> Dict:
        """
        Parse and normalize product data from OpenFoodFacts API
        
        Args:
            product: Raw product data from API
            
        Returns:
            Normalized product dictionary with enhanced details
        """
        # Handle different possible field names from OpenFoodFacts API
        # OpenFoodFacts may return product names in different languages/fields
        # Try multiple field names in order of preference
        name = (
            product.get('product_name') or           # Primary name field
            product.get('product_name_en') or        # English name
            product.get('product_name_fr') or        # French name
            product.get('abbreviated_product_name') or  # Abbreviated name
            'Unknown Product'                       # Fallback if none found
        )
        
        # Barcode may be in different fields depending on API response format
        barcode = (
            product.get('code') or      # Most common field name
            product.get('barcode') or    # Alternative field name
            product.get('id')           # Fallback to ID if available
        )
        
        # Clean up name: remove extra whitespace and newlines
        # OpenFoodFacts data may contain formatting issues
        if isinstance(name, str):
            name = ' '.join(name.split())  # Normalize whitespace
        
        # Extract brand: OpenFoodFacts may return comma-separated list
        # Take the first brand from the list
        brands = product.get('brands', '')
        brand = brands.split(',')[0].strip() if brands else None
        
        # Extract category: OpenFoodFacts uses hierarchical categories
        # Take the first (most specific) category from the list
        categories = product.get('categories', '')
        category = categories.split(',')[0].strip() if categories else None
        
        # Extract nutritional information
        nutriments = product.get('nutriments', {})
        nutrition_info = {}
        if nutriments:
            nutrition_info = {
                'energy_kcal_100g': nutriments.get('energy-kcal_100g'),
                'sugars_100g': nutriments.get('sugars_100g'),
                'fat_100g': nutriments.get('fat_100g'),
                'saturated_fat_100g': nutriments.get('saturated-fat_100g'),
                'sodium_100g': nutriments.get('sodium_100g'),
                'proteins_100g': nutriments.get('proteins_100g'),
                'carbohydrates_100g': nutriments.get('carbohydrates_100g'),
                'fiber_100g': nutriments.get('fiber_100g')
            }
            # Remove None values
            nutrition_info = {k: v for k, v in nutrition_info.items() if v is not None}
        
        # Extract quality scores
        quality_scores = {}
        if product.get('nutriscore_grade'):
            quality_scores['nutriscore_grade'] = product.get('nutriscore_grade')
        if product.get('ecoscore_grade'):
            quality_scores['ecoscore_grade'] = product.get('ecoscore_grade')
        
        # Extract packaging information
        packaging = None
        if product.get('packaging'):
            packaging = product.get('packaging')
        elif product.get('packaging_tags'):
            packaging = ', '.join(product.get('packaging_tags', [])[:3])
        
        # Extract origin information
        origins = product.get('origins', '')
        origin = origins.split(',')[0].strip() if origins else None
        
        # Extract labels/certifications
        labels = []
        if product.get('labels'):
            labels = product.get('labels').split(',')[:5] if isinstance(product.get('labels'), str) else product.get('labels', [])[:5]
        elif product.get('labels_tags'):
            labels = product.get('labels_tags', [])[:5]
        
        return {
            'name': name,
            'barcode': str(barcode) if barcode else None,
            'brand': brand,
            'category': category,
            'description': self._get_description(product),
            'image_url': product.get('image_url') or product.get('image_front_url') or product.get('image_small_url'),
            'price': None,  # OpenFoodFacts doesn't provide price
            'quantity': None,  # Quantity is inventory-specific
            # Enhanced details
            'nutrition_info': nutrition_info if nutrition_info else None,
            'quality_scores': quality_scores if quality_scores else None,
            'packaging': packaging,
            'origin': origin,
            'labels': labels if labels else None,
            'generic_name': product.get('generic_name') or product.get('generic_name_en') or product.get('generic_name_fr'),
            'allergens': product.get('allergens') or product.get('allergens_tags'),
            'traces': product.get('traces') or product.get('traces_tags'),
            'ingredients_count': product.get('ingredients_n'),
            'additives': product.get('additives_tags') or product.get('additives'),
            'stores': product.get('stores'),
            'countries': product.get('countries') or product.get('countries_tags')
        }
    
    def _get_description(self, product: Dict) -> Optional[str]:
        """Extract description from product data"""
        # Try multiple possible description fields
        description_fields = [
            'ingredients_text',
            'ingredients_text_en',
            'ingredients_text_fr',
            'generic_name',
            'generic_name_en',
            'generic_name_fr'
        ]
        
        for field in description_fields:
            if product.get(field):
                desc = product[field]
                if isinstance(desc, str) and len(desc) > 0:
                    return desc[:500]  # Limit description length
        
        return None


# Add API endpoint to Flask app
def register_api_routes(app, inventory_storage, find_item_by_id, find_item_by_barcode, generate_id):
    """Register API routes for external product lookup"""
    from datetime import datetime
    import copy
    
    @app.route('/products/lookup', methods=['GET'])
    def lookup_product():
        """
        Lookup product details from OpenFoodFacts API
        Query parameters: barcode or name
        """
        barcode = request.args.get('barcode')
        name = request.args.get('name')
        
        if not barcode and not name:
            return jsonify({'error': 'Either barcode or name parameter is required'}), 400
        
        client = OpenFoodFactsClient()
        
        if barcode:
            product_data = client.get_product_by_barcode(barcode)
        else:
            product_data = client.search_product_by_name(name)
        
        if not product_data:
            return jsonify({'error': 'Product not found'}), 404
        
        return jsonify(product_data), 200
    
    @app.route('/products/lookup-and-add', methods=['POST'])
    def lookup_and_add():
        """
        Lookup product from OpenFoodFacts and add to inventory
        Request body: { "barcode": "...", "name": "...", "quantity": 0, "price": 0.0 }
        """
        data = request.get_json()
        barcode = data.get('barcode') if data else None
        name = data.get('name') if data else None
        
        if not barcode and not name:
            return jsonify({'error': 'Either barcode or name is required'}), 400
        
        client = OpenFoodFactsClient()
        
        # Lookup product
        if barcode:
            product_data = client.get_product_by_barcode(barcode)
        else:
            product_data = client.search_product_by_name(name)
        
        if not product_data:
            return jsonify({'error': 'Product not found in OpenFoodFacts'}), 404
        
        # Check if item already exists
        if product_data.get('barcode'):
            existing = find_item_by_barcode(product_data['barcode'])
            if existing:
                return jsonify({
                    'error': 'Product already exists in inventory',
                    'item': copy.deepcopy(existing)
                }), 400
        
        # Create new inventory item
        new_item = {
            'id': generate_id(),
            'name': product_data['name'],
            'barcode': product_data.get('barcode'),
            'quantity': data.get('quantity', 0) if data else 0,
            'price': data.get('price', 0.0) if data else 0.0,
            'category': product_data.get('category'),
            'description': product_data.get('description'),
            'brand': product_data.get('brand'),
            'image_url': product_data.get('image_url'),
            'created_at': datetime.utcnow().isoformat(),
            'updated_at': datetime.utcnow().isoformat()
        }
        
        # Add to storage array
        inventory_storage.append(new_item)
        
        return jsonify(copy.deepcopy(new_item)), 201
    
    @app.route('/inventory/<int:item_id>/enhance', methods=['POST'])
    def enhance_item(item_id):
        """
        Enhance an existing inventory item with data from OpenFoodFacts API
        Uses barcode or name from existing item to fetch additional details
        """
        item = find_item_by_id(item_id)
        if not item:
            return jsonify({'error': 'Item not found'}), 404
        
        client = OpenFoodFactsClient()
        product_data = None
        
        # Try to fetch by barcode first, then by name
        if item.get('barcode'):
            product_data = client.get_product_by_barcode(item['barcode'])
        
        if not product_data and item.get('name'):
            product_data = client.search_product_by_name(item['name'])
        
        if not product_data:
            return jsonify({'error': 'Product not found in OpenFoodFacts'}), 404
        
        # Enhance item with additional details (preserve existing quantity and price)
        enhanced_fields = {
            'name': product_data.get('name') or item.get('name'),
            'barcode': product_data.get('barcode') or item.get('barcode'),
            'brand': product_data.get('brand') or item.get('brand'),
            'category': product_data.get('category') or item.get('category'),
            'description': product_data.get('description') or item.get('description'),
            'image_url': product_data.get('image_url') or item.get('image_url'),
            'generic_name': product_data.get('generic_name'),
            'nutrition_info': product_data.get('nutrition_info'),
            'quality_scores': product_data.get('quality_scores'),
            'packaging': product_data.get('packaging'),
            'origin': product_data.get('origin'),
            'labels': product_data.get('labels'),
            'allergens': product_data.get('allergens'),
            'traces': product_data.get('traces'),
            'ingredients_count': product_data.get('ingredients_count'),
            'additives': product_data.get('additives'),
            'stores': product_data.get('stores'),
            'countries': product_data.get('countries')
        }
        
        # Update item with enhanced data (preserve quantity and price)
        for key, value in enhanced_fields.items():
            if value is not None:
                item[key] = value
        
        # Update timestamp
        item['updated_at'] = datetime.utcnow().isoformat()
        
        return jsonify(copy.deepcopy(item)), 200

