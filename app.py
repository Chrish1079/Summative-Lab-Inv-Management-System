"""
Flask REST API for Inventory Management System
Uses in-memory array storage following RESTful conventions
"""
from flask import Flask, request, jsonify
from datetime import datetime
from typing import List, Dict, Optional
import copy

app = Flask(__name__)

# In-memory storage array to simulate database
inventory_storage: List[Dict] = []
next_id = 1


def find_item_by_id(item_id: int) -> Optional[Dict]:
    """Find item by ID in storage array"""
    for item in inventory_storage:
        if item.get('id') == item_id:
            return item
    return None


def find_item_by_barcode(barcode: str) -> Optional[Dict]:
    """Find item by barcode in storage array"""
    for item in inventory_storage:
        if item.get('barcode') == barcode:
            return item
    return None


def generate_id() -> int:
    """Generate next available ID"""
    global next_id
    current_id = next_id
    next_id += 1
    return current_id


@app.route('/inventory', methods=['GET'])
def get_all_items():
    """GET /inventory → Fetch all items"""
    # Return a deep copy to prevent external modifications
    return jsonify(copy.deepcopy(inventory_storage)), 200


@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    """GET /inventory/<id> → Fetch a single item"""
    item = find_item_by_id(item_id)
    if not item:
        return jsonify({'error': 'Resource not found'}), 404
    
    # Return a deep copy to prevent external modifications
    return jsonify(copy.deepcopy(item)), 200


@app.route('/inventory', methods=['POST'])
def create_item():
    """
    POST /inventory → Add a new item
    
    Creates a new inventory item with the provided data.
    Validates required fields and ensures barcode uniqueness.
    
    Request Body (JSON):
        - name (required): Product name
        - barcode (optional): Unique product barcode
        - quantity (optional): Stock quantity (default: 0)
        - price (optional): Product price (default: 0.0)
        - category, description, brand, image_url (optional)
    
    Returns:
        201 Created: New item with auto-generated ID and timestamps
        400 Bad Request: Missing name or duplicate barcode
    """
    data = request.get_json()
    
    # Validate required fields - name is mandatory
    if not data or 'name' not in data:
        return jsonify({'error': 'Name is required'}), 400
    
    # Check barcode uniqueness if provided
    # Barcodes must be unique across all inventory items
    if 'barcode' in data and data['barcode']:
        existing = find_item_by_barcode(data['barcode'])
        if existing:
            return jsonify({'error': 'Barcode already exists'}), 400
    
    # Create new item dictionary with all fields
    # Use defaults for optional fields (quantity=0, price=0.0)
    new_item = {
        'id': generate_id(),  # Auto-generate unique ID
        'name': data['name'],
        'barcode': data.get('barcode'),  # Optional field
        'quantity': data.get('quantity', 0),  # Default to 0 if not provided
        'price': data.get('price', 0.0),  # Default to 0.0 if not provided
        'category': data.get('category'),
        'description': data.get('description'),
        'brand': data.get('brand'),
        'image_url': data.get('image_url'),
        'created_at': datetime.utcnow().isoformat(),  # ISO format timestamp
        'updated_at': datetime.utcnow().isoformat()   # Initially same as created_at
    }
    
    # Add to in-memory storage array
    inventory_storage.append(new_item)
    
    # Return deep copy to prevent external modifications to stored data
    return jsonify(copy.deepcopy(new_item)), 201


@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    """
    PATCH /inventory/<id> → Update an item (partial update)
    
    Updates only the fields provided in the request body.
    Validates barcode uniqueness if barcode is being changed.
    
    Args:
        item_id: ID of the item to update
    
    Request Body (JSON):
        Any combination of updatable fields:
        - name, barcode, quantity, price, category, description, brand, image_url
    
    Returns:
        200 OK: Updated item with new updated_at timestamp
        400 Bad Request: No data provided or duplicate barcode
        404 Not Found: Item not found
    """
    # Find item in storage - return 404 if not found
    item = find_item_by_id(item_id)
    if not item:
        return jsonify({'error': 'Resource not found'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    # Validate barcode uniqueness if barcode is being changed
    # Only check if new barcode is different from current one
    if 'barcode' in data and data['barcode'] != item.get('barcode'):
        existing = find_item_by_barcode(data['barcode'])
        if existing:
            return jsonify({'error': 'Barcode already exists'}), 400
    
    # Partial update: only update fields that are provided
    # This allows updating just quantity, or just price, etc.
    if 'name' in data:
        item['name'] = data['name']
    if 'barcode' in data:
        item['barcode'] = data['barcode']
    if 'quantity' in data:
        item['quantity'] = data['quantity']
    if 'price' in data:
        item['price'] = data['price']
    if 'category' in data:
        item['category'] = data['category']
    if 'description' in data:
        item['description'] = data['description']
    if 'brand' in data:
        item['brand'] = data['brand']
    if 'image_url' in data:
        item['image_url'] = data['image_url']
    
    # Always update the updated_at timestamp when item is modified
    item['updated_at'] = datetime.utcnow().isoformat()
    
    # Return deep copy to prevent external modifications
    return jsonify(copy.deepcopy(item)), 200


@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    """DELETE /inventory/<id> → Remove an item"""
    item = find_item_by_id(item_id)
    if not item:
        return jsonify({'error': 'Resource not found'}), 404
    
    # Remove from storage array
    inventory_storage.remove(item)
    
    return jsonify({'message': 'Item deleted successfully'}), 200


@app.route('/inventory/search', methods=['GET'])
def search_items():
    """
    Search inventory items by name or barcode
    
    Performs case-insensitive partial matching on both name and barcode fields.
    
    Query Parameters:
        q (required): Search query string
    
    Returns:
        200 OK: Array of matching items
        400 Bad Request: Missing search query
    """
    query = request.args.get('q', '')
    if not query:
        return jsonify({'error': 'Search query is required'}), 400
    
    # Case-insensitive search: convert query to lowercase
    query_lower = query.lower()
    results = []
    
    # Search through all items in storage
    for item in inventory_storage:
        # Get name and barcode, default to empty string if None
        # Convert to lowercase for case-insensitive matching
        name = (item.get('name') or '').lower()
        barcode = (item.get('barcode') or '').lower()
        
        # Check if query appears in either name or barcode
        if query_lower in name or query_lower in barcode:
            results.append(copy.deepcopy(item))  # Deep copy to prevent modifications
    
    return jsonify(results), 200


@app.route('/', methods=['GET'])
def root():
    """Root endpoint - API information"""
    return jsonify({
        'message': 'Inventory Management System API',
        'version': '1.0',
        'endpoints': {
            'inventory': {
                'GET /inventory': 'List all inventory items',
                'GET /inventory/<id>': 'Get item by ID',
                'POST /inventory': 'Create new item',
                'PATCH /inventory/<id>': 'Update item',
                'DELETE /inventory/<id>': 'Delete item',
                'GET /inventory/search?q=<query>': 'Search items'
            },
            'products': {
                'GET /products/lookup?barcode=<code>': 'Lookup product by barcode',
                'GET /products/lookup?name=<name>': 'Lookup product by name',
                'POST /products/lookup-and-add': 'Lookup and add to inventory',
                'POST /inventory/<id>/enhance': 'Enhance item with OpenFoodFacts data'
            }
        },
        'documentation': 'See README.md for full API documentation',
        'try': '/inventory'
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Resource not found',
        'message': 'The requested endpoint does not exist',
        'available_endpoints': [
            'GET /inventory',
            'GET /inventory/<id>',
            'POST /inventory',
            'PATCH /inventory/<id>',
            'DELETE /inventory/<id>',
            'GET /inventory/search?q=<query>',
            'GET /products/lookup?barcode=<code>',
            'GET /products/lookup?name=<name>',
            'POST /products/lookup-and-add',
            'POST /inventory/<id>/enhance'
        ],
        'try': '/inventory'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


# Register external API routes
from api_client import register_api_routes
register_api_routes(app, inventory_storage, find_item_by_id, find_item_by_barcode, generate_id)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
