"""
CLI Interface for Inventory Management System
Enhanced with comprehensive error handling and input validation
"""
import requests
import json
import sys
from typing import Optional, Dict, List
import re


class InventoryCLI:
    """Command-line interface for interacting with the inventory API"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url.rstrip('/')
        self.api_base = f"{self.base_url}"
    
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict:
        """
        Make HTTP request to API with comprehensive error handling
        
        Args:
            method: HTTP method (GET, POST, PATCH, DELETE)
            endpoint: API endpoint
            data: Request data (query params for GET, JSON body for others)
            
        Returns:
            Dictionary with response data or error information
        """
        url = f"{self.api_base}/{endpoint}"
        try:
            if method == 'GET':
                response = requests.get(url, params=data, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, timeout=10)
            elif method == 'PATCH':
                response = requests.patch(url, json=data, timeout=10)
            elif method == 'PUT':
                response = requests.put(url, json=data, timeout=10)
            elif method == 'DELETE':
                response = requests.delete(url, timeout=10)
            else:
                return {'error': f'Unsupported HTTP method: {method}'}
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            return {
                'error': f'Connection failed: Could not connect to API at {self.base_url}',
                'suggestion': 'Please ensure the Flask server is running. Start it with: python app.py'
            }
        except requests.exceptions.Timeout:
            return {
                'error': 'Request timeout: The API did not respond in time',
                'suggestion': 'Please check your network connection and try again'
            }
        except requests.exceptions.HTTPError as e:
            try:
                error_data = response.json()
                # Enhance error message with API response
                error_msg = error_data.get('error', f'HTTP {response.status_code}')
                return {
                    'error': error_msg,
                    'status_code': response.status_code,
                    'suggestion': self._get_error_suggestion(response.status_code)
                }
            except:
                return {
                    'error': f'HTTP {response.status_code}: {str(e)}',
                    'status_code': response.status_code,
                    'suggestion': self._get_error_suggestion(response.status_code)
                }
        except requests.exceptions.RequestException as e:
            return {
                'error': f'Request failed: {str(e)}',
                'suggestion': 'Please check your network connection and API server status'
            }
        except Exception as e:
            return {
                'error': f'Unexpected error: {str(e)}',
                'suggestion': 'Please check the input and try again'
            }
    
    def _get_error_suggestion(self, status_code: int) -> str:
        """Get helpful suggestion based on HTTP status code"""
        suggestions = {
            400: 'Please check your input data and ensure all required fields are provided',
            404: 'The requested resource was not found. Please verify the ID or search query',
            409: 'A conflict occurred (e.g., duplicate barcode). Please check your data',
            500: 'Server error occurred. Please try again later or contact support'
        }
        return suggestions.get(status_code, 'Please check your request and try again')
    
    def list_items(self) -> None:
        """List all inventory items with error handling"""
        result = self._make_request('GET', 'inventory')
        if 'error' in result:
            self._print_error(result)
            return
        
        items = result if isinstance(result, list) else []
        if not items:
            print("\n📦 No items in inventory.")
            print("   Use 'python cli.py create' to add your first item.\n")
            return
        
        print(f"\n{'='*80}")
        print(f"{'ID':<5} {'Name':<30} {'Quantity':<10} {'Price':<10} {'Barcode':<15}")
        print(f"{'='*80}")
        for item in items:
            print(f"{item.get('id', 'N/A'):<5} "
                  f"{item.get('name', 'N/A')[:28]:<30} "
                  f"{item.get('quantity', 0):<10} "
                  f"${item.get('price', 0.0):<9.2f} "
                  f"{item.get('barcode', 'N/A')[:13]:<15}")
        print(f"{'='*80}")
        print(f"Total items: {len(items)}\n")
    
    def get_item(self, item_id: int) -> None:
        """Get a specific inventory item by ID with validation"""
        # Validate item_id
        if not isinstance(item_id, int) or item_id <= 0:
            print("❌ Error: Item ID must be a positive integer")
            return
        
        result = self._make_request('GET', f'inventory/{item_id}')
        if 'error' in result:
            self._print_error(result)
            return
        
        self._print_item_details(result)
    
    def create_item(self, name: str, **kwargs) -> None:
        """Create a new inventory item with input validation"""
        # Validate name
        if not name or not name.strip():
            print("❌ Error: Item name is required and cannot be empty")
            return
        
        # Validate and clean input data
        data = {'name': name.strip()}
        
        # Validate quantity
        if 'quantity' in kwargs:
            try:
                quantity = int(kwargs['quantity'])
                if quantity < 0:
                    print("❌ Error: Quantity cannot be negative")
                    return
                data['quantity'] = quantity
            except (ValueError, TypeError):
                print("❌ Error: Quantity must be a valid integer")
                return
        
        # Validate price
        if 'price' in kwargs:
            try:
                price = float(kwargs['price'])
                if price < 0:
                    print("❌ Error: Price cannot be negative")
                    return
                data['price'] = round(price, 2)
            except (ValueError, TypeError):
                print("❌ Error: Price must be a valid number")
                return
        
        # Validate barcode format (optional)
        if 'barcode' in kwargs and kwargs['barcode']:
            barcode = str(kwargs['barcode']).strip()
            if barcode and not re.match(r'^[0-9]+$', barcode):
                print("⚠️  Warning: Barcode should contain only digits")
            data['barcode'] = barcode
        
        # Add other optional fields
        optional_fields = ['category', 'description', 'brand', 'image_url']
        for field in optional_fields:
            if field in kwargs and kwargs[field]:
                data[field] = str(kwargs[field]).strip()
        
        result = self._make_request('POST', 'inventory', data)
        
        if 'error' in result:
            self._print_error(result)
            return
        
        print("✅ Item created successfully!")
        self._print_item_details(result)
    
    def update_item(self, item_id: int, **kwargs) -> None:
        """Update an existing inventory item with validation"""
        # Validate item_id
        if not isinstance(item_id, int) or item_id <= 0:
            print("❌ Error: Item ID must be a positive integer")
            return
        
        if not kwargs:
            print("❌ Error: No fields to update. Provide at least one field.")
            print("   Example: python cli.py update 1 --quantity 100 --price 19.99")
            return
        
        # Validate and clean update data
        data = {}
        
        # Validate quantity
        if 'quantity' in kwargs:
            try:
                quantity = int(kwargs['quantity'])
                if quantity < 0:
                    print("❌ Error: Quantity cannot be negative")
                    return
                data['quantity'] = quantity
            except (ValueError, TypeError):
                print("❌ Error: Quantity must be a valid integer")
                return
        
        # Validate price
        if 'price' in kwargs:
            try:
                price = float(kwargs['price'])
                if price < 0:
                    print("❌ Error: Price cannot be negative")
                    return
                data['price'] = round(price, 2)
            except (ValueError, TypeError):
                print("❌ Error: Price must be a valid number")
                return
        
        # Validate barcode if provided
        if 'barcode' in kwargs and kwargs['barcode']:
            barcode = str(kwargs['barcode']).strip()
            if barcode and not re.match(r'^[0-9]+$', barcode):
                print("⚠️  Warning: Barcode should contain only digits")
            data['barcode'] = barcode
        
        # Add other optional fields
        optional_fields = ['name', 'category', 'description', 'brand', 'image_url']
        for field in optional_fields:
            if field in kwargs and kwargs[field]:
                data[field] = str(kwargs[field]).strip()
        
        if not data:
            print("❌ Error: No valid fields to update")
            return
        
        result = self._make_request('PATCH', f'inventory/{item_id}', data)
        
        if 'error' in result:
            self._print_error(result)
            return
        
        print("✅ Item updated successfully!")
        self._print_item_details(result)
    
    def delete_item(self, item_id: int) -> None:
        """Delete an inventory item with validation and confirmation"""
        # Validate item_id
        if not isinstance(item_id, int) or item_id <= 0:
            print("❌ Error: Item ID must be a positive integer")
            return
        
        # Get item details first to show what will be deleted
        item_result = self._make_request('GET', f'inventory/{item_id}')
        if 'error' not in item_result:
            print(f"\n⚠️  You are about to delete:")
            print(f"   Name: {item_result.get('name', 'N/A')}")
            print(f"   ID: {item_result.get('id', 'N/A')}")
            print(f"   Barcode: {item_result.get('barcode', 'N/A')}")
            print("\n   This action cannot be undone!")
            response = input("   Are you sure? (yes/no): ").strip().lower()
            if response not in ['yes', 'y']:
                print("   Deletion cancelled.\n")
                return
        
        result = self._make_request('DELETE', f'inventory/{item_id}')
        
        if 'error' in result:
            self._print_error(result)
            return
        
        print(f"✅ Item {item_id} deleted successfully!\n")
    
    def search_items(self, query: str) -> None:
        """Search inventory items by name or barcode with validation"""
        if not query or not query.strip():
            print("❌ Error: Search query is required and cannot be empty")
            print("   Example: python cli.py search 'Coca Cola'")
            return
        
        query = query.strip()
        result = self._make_request('GET', 'inventory/search', {'q': query})
        
        if 'error' in result:
            self._print_error(result)
            return
        
        items = result if isinstance(result, list) else []
        if not items:
            print(f"\n🔍 No items found matching '{query}'.")
            print("   Try a different search term or check spelling.\n")
            return
        
        print(f"\n🔍 Found {len(items)} item(s) matching '{query}':\n")
        for item in items:
            self._print_item_details(item)
            print()
    
    def lookup_product(self, barcode: Optional[str] = None, name: Optional[str] = None) -> None:
        """Find item on OpenFoodFacts API with validation"""
        if not barcode and not name:
            print("❌ Error: Either barcode or name is required.")
            print("   Example: python cli.py lookup --barcode '5449000000996'")
            print("   Example: python cli.py lookup --name 'Coca Cola'")
            return
        
        params = {}
        if barcode:
            barcode = str(barcode).strip()
            if not re.match(r'^[0-9]+$', barcode):
                print("⚠️  Warning: Barcode should contain only digits")
            params['barcode'] = barcode
        if name:
            name = str(name).strip()
            if not name:
                print("❌ Error: Product name cannot be empty")
                return
            params['name'] = name
        
        print("🔍 Searching OpenFoodFacts API...")
        result = self._make_request('GET', 'products/lookup', params)
        
        if 'error' in result:
            self._print_error(result)
            if 'status_code' in result and result['status_code'] == 404:
                print("\n💡 Tips:")
                print("   - Try searching with a different name or barcode")
                print("   - Check if the product exists in OpenFoodFacts database")
                print("   - Some products may not be available in the database")
            return
        
        print("\n✅ Product found in OpenFoodFacts:")
        self._print_product_details(result)
    
    def lookup_and_add(self, quantity: int = 0, price: float = 0.0, 
                       barcode: Optional[str] = None, name: Optional[str] = None) -> None:
        """Lookup product from OpenFoodFacts and add to inventory with validation"""
        if not barcode and not name:
            print("❌ Error: Either barcode or name is required.")
            print("   Example: python cli.py lookup-and-add --barcode '5449000000996' --quantity 50 --price 1.50")
            return
        
        # Validate quantity
        try:
            quantity = int(quantity)
            if quantity < 0:
                print("❌ Error: Quantity cannot be negative")
                return
        except (ValueError, TypeError):
            print("❌ Error: Quantity must be a valid integer")
            return
        
        # Validate price
        try:
            price = float(price)
            if price < 0:
                print("❌ Error: Price cannot be negative")
                return
            price = round(price, 2)
        except (ValueError, TypeError):
            print("❌ Error: Price must be a valid number")
            return
        
        data = {'quantity': quantity, 'price': price}
        if barcode:
            barcode = str(barcode).strip()
            if not re.match(r'^[0-9]+$', barcode):
                print("⚠️  Warning: Barcode should contain only digits")
            data['barcode'] = barcode
        if name:
            name = str(name).strip()
            if not name:
                print("❌ Error: Product name cannot be empty")
                return
            data['name'] = name
        
        print("🔍 Looking up product in OpenFoodFacts...")
        result = self._make_request('POST', 'products/lookup-and-add', data)
        
        if 'error' in result:
            self._print_error(result)
            if 'item' in result:
                print("\n⚠️  Existing item found:")
                self._print_item_details(result['item'])
            return
        
        print("✅ Product added to inventory successfully!")
        self._print_item_details(result)
    
    def enhance_item(self, item_id: int) -> None:
        """Enhance an existing inventory item with data from OpenFoodFacts"""
        # Validate item_id
        if not isinstance(item_id, int) or item_id <= 0:
            print("❌ Error: Item ID must be a positive integer")
            return
        
        print(f"🔍 Enhancing item {item_id} with OpenFoodFacts data...")
        result = self._make_request('POST', f'inventory/{item_id}/enhance')
        
        if 'error' in result:
            self._print_error(result)
            if 'status_code' in result and result['status_code'] == 404:
                print("\n💡 Tips:")
                print("   - Ensure the item has a valid barcode or name")
                print("   - The product may not exist in OpenFoodFacts database")
            return
        
        print("✅ Item enhanced successfully with OpenFoodFacts data!")
        self._print_item_details(result)
    
    def _print_error(self, error_result: Dict) -> None:
        """Print formatted error message with suggestions"""
        error_msg = error_result.get('error', 'Unknown error')
        suggestion = error_result.get('suggestion', '')
        
        print(f"\n❌ Error: {error_msg}")
        if suggestion:
            print(f"💡 {suggestion}")
        print()
    
    def _print_item_details(self, item: Dict) -> None:
        """Print detailed item information including enhanced details"""
        print(f"\n{'='*60}")
        print(f"Item ID: {item.get('id', 'N/A')}")
        print(f"Name: {item.get('name', 'N/A')}")
        if item.get('generic_name'):
            print(f"Generic Name: {item['generic_name']}")
        print(f"Barcode: {item.get('barcode', 'N/A')}")
        print(f"Quantity: {item.get('quantity', 0)}")
        print(f"Price: ${item.get('price', 0.0):.2f}")
        if item.get('brand'):
            print(f"Brand: {item['brand']}")
        if item.get('category'):
            print(f"Category: {item['category']}")
        if item.get('origin'):
            print(f"Origin: {item['origin']}")
        if item.get('description'):
            desc = item['description'][:100]
            print(f"Description: {desc}{'...' if len(item.get('description', '')) > 100 else ''}")
        if item.get('image_url'):
            print(f"Image URL: {item['image_url']}")
        
        # Enhanced details from OpenFoodFacts
        if item.get('nutrition_info'):
            print(f"\n--- Nutrition Information (per 100g) ---")
            nutrition = item['nutrition_info']
            if nutrition.get('energy_kcal_100g'):
                print(f"  Energy: {nutrition['energy_kcal_100g']} kcal")
            if nutrition.get('proteins_100g'):
                print(f"  Proteins: {nutrition['proteins_100g']}g")
            if nutrition.get('carbohydrates_100g'):
                print(f"  Carbohydrates: {nutrition['carbohydrates_100g']}g")
            if nutrition.get('sugars_100g'):
                print(f"  Sugars: {nutrition['sugars_100g']}g")
            if nutrition.get('fat_100g'):
                print(f"  Fat: {nutrition['fat_100g']}g")
            if nutrition.get('saturated_fat_100g'):
                print(f"  Saturated Fat: {nutrition['saturated_fat_100g']}g")
            if nutrition.get('fiber_100g'):
                print(f"  Fiber: {nutrition['fiber_100g']}g")
            if nutrition.get('sodium_100g'):
                print(f"  Sodium: {nutrition['sodium_100g']}g")
        
        if item.get('quality_scores'):
            print(f"\n--- Quality Scores ---")
            scores = item['quality_scores']
            if scores.get('nutriscore_grade'):
                print(f"  Nutri-Score: {scores['nutriscore_grade'].upper()}")
            if scores.get('ecoscore_grade'):
                print(f"  Eco-Score: {scores['ecoscore_grade'].upper()}")
        
        if item.get('labels'):
            print(f"\n--- Labels/Certifications ---")
            labels = item['labels']
            if isinstance(labels, list):
                print(f"  {', '.join(labels[:5])}")
            elif isinstance(labels, str):
                print(f"  {labels}")
        
        if item.get('allergens'):
            print(f"\n--- Allergens ---")
            allergens = item['allergens']
            if isinstance(allergens, list):
                print(f"  {', '.join(allergens[:5])}")
            elif isinstance(allergens, str):
                print(f"  {allergens}")
        
        if item.get('packaging'):
            print(f"\n--- Packaging ---")
            print(f"  {item['packaging']}")
        
        if item.get('ingredients_count'):
            print(f"\n--- Ingredients ---")
            print(f"  Number of ingredients: {item['ingredients_count']}")
        
        if item.get('stores'):
            print(f"\n--- Stores ---")
            stores = item['stores']
            if isinstance(stores, str):
                print(f"  {stores}")
        
        print(f"{'='*60}\n")
    
    def _print_product_details(self, product: Dict) -> None:
        """Print product details from OpenFoodFacts including enhanced information"""
        print(f"\n{'='*60}")
        print(f"Name: {product.get('name', 'N/A')}")
        if product.get('generic_name'):
            print(f"Generic Name: {product['generic_name']}")
        if product.get('barcode'):
            print(f"Barcode: {product['barcode']}")
        if product.get('brand'):
            print(f"Brand: {product['brand']}")
        if product.get('category'):
            print(f"Category: {product['category']}")
        if product.get('origin'):
            print(f"Origin: {product['origin']}")
        if product.get('description'):
            desc = product['description'][:100]
            print(f"Description: {desc}{'...' if len(product.get('description', '')) > 100 else ''}")
        if product.get('image_url'):
            print(f"Image URL: {product['image_url']}")
        
        # Enhanced details
        if product.get('nutrition_info'):
            print(f"\n--- Nutrition Information (per 100g) ---")
            nutrition = product['nutrition_info']
            if nutrition.get('energy_kcal_100g'):
                print(f"  Energy: {nutrition['energy_kcal_100g']} kcal")
            if nutrition.get('proteins_100g'):
                print(f"  Proteins: {nutrition['proteins_100g']}g")
            if nutrition.get('carbohydrates_100g'):
                print(f"  Carbohydrates: {nutrition['carbohydrates_100g']}g")
            if nutrition.get('sugars_100g'):
                print(f"  Sugars: {nutrition['sugars_100g']}g")
            if nutrition.get('fat_100g'):
                print(f"  Fat: {nutrition['fat_100g']}g")
        
        if product.get('quality_scores'):
            print(f"\n--- Quality Scores ---")
            scores = product['quality_scores']
            if scores.get('nutriscore_grade'):
                print(f"  Nutri-Score: {scores['nutriscore_grade'].upper()}")
            if scores.get('ecoscore_grade'):
                print(f"  Eco-Score: {scores['ecoscore_grade'].upper()}")
        
        if product.get('labels'):
            print(f"\n--- Labels/Certifications ---")
            labels = product['labels']
            if isinstance(labels, list):
                print(f"  {', '.join(labels[:5])}")
            elif isinstance(labels, str):
                print(f"  {labels}")
        
        print(f"{'='*60}\n")


def print_help():
    """Print CLI usage help"""
    help_text = """
╔══════════════════════════════════════════════════════════════════════════════╗
║              Inventory Management System - CLI Tool                         ║
╚══════════════════════════════════════════════════════════════════════════════╝

Usage:
    python cli.py <command> [arguments]

📋 INVENTORY MANAGEMENT COMMANDS:

    list                                    List all inventory items
    get <id>                                View item details by ID
    create <name> [options]                 Add new inventory item
        Options:
            --barcode <barcode>             Product barcode (numbers only)
            --quantity <quantity>           Stock quantity (integer, >= 0)
            --price <price>                 Item price (number, >= 0)
            --category <category>           Product category
            --description <description>      Product description
            --brand <brand>                 Product brand
            --image-url <url>               Product image URL
    
    update <id> [options]                   Update item (price, stock, etc.)
        Options: Same as create
        Example: python cli.py update 1 --quantity 100 --price 19.99
    
    delete <id>                            Delete item (with confirmation)
    search <query>                          Find items by name or barcode

🔍 OPENFOODFACTS INTEGRATION:

    lookup [--barcode <code>|--name <name>] Find product in OpenFoodFacts API
        Example: python cli.py lookup --barcode "5449000000996"
        Example: python cli.py lookup --name "Coca Cola"
    
    lookup-and-add [options]                Find and add product to inventory
        Options:
            --barcode <barcode> OR --name <name>
            --quantity <quantity> (default: 0)
            --price <price> (default: 0.0)
        Example: python cli.py lookup-and-add --barcode "5449000000996" --quantity 50 --price 1.50
    
    enhance <id>                            Enhance existing item with API data
        Example: python cli.py enhance 1

ℹ️  HELP:

    help                                    Show this help message

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 EXAMPLES:

    # List all items
    python cli.py list

    # Create a new item
    python cli.py create "Coca Cola" --barcode "5449000000996" --quantity 50 --price 1.50

    # Update item price and stock
    python cli.py update 1 --quantity 100 --price 1.75

    # Search for items
    python cli.py search "Coca"

    # Find product in OpenFoodFacts
    python cli.py lookup --barcode "5449000000996"

    # Add product from OpenFoodFacts
    python cli.py lookup-and-add --name "Coca Cola" --quantity 50 --price 1.50

    # View item details
    python cli.py get 1

    # Delete an item
    python cli.py delete 1

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️  ERROR HANDLING:
    - All inputs are validated before sending to API
    - Clear error messages with helpful suggestions
    - Connection errors are handled gracefully
    - Invalid IDs, prices, and quantities are caught early

💡 TIPS:
    - Ensure the Flask server is running: python app.py
    - Use quotes for names with spaces: "Coca Cola"
    - Prices are rounded to 2 decimal places
    - Quantities must be non-negative integers
    - Barcodes should contain only digits
"""
    print(help_text)


def parse_args(args: List[str]) -> tuple:
    """Parse command-line arguments"""
    if not args:
        return None, {}
    
    command = args[0]
    kwargs = {}
    i = 1
    
    while i < len(args):
        if args[i].startswith('--'):
            key = args[i][2:].replace('-', '_')
            if i + 1 < len(args) and not args[i + 1].startswith('--'):
                # Handle special cases
                if key == 'image_url':
                    kwargs[key] = args[i + 1]
                else:
                    # Try to convert to appropriate type
                    value = args[i + 1]
                    if key in ['quantity']:
                        try:
                            kwargs[key] = int(value)
                        except ValueError:
                            kwargs[key] = value
                    elif key in ['price']:
                        try:
                            kwargs[key] = float(value)
                        except ValueError:
                            kwargs[key] = value
                    else:
                        kwargs[key] = value
                i += 2
            else:
                kwargs[key] = True
                i += 1
        else:
            # Positional argument
            if 'name' not in kwargs and command in ['create', 'lookup_and_add']:
                kwargs['name'] = args[i]
            elif 'item_id' not in kwargs and command in ['get', 'update', 'delete', 'enhance']:
                try:
                    kwargs['item_id'] = int(args[i])
                except ValueError:
                    kwargs['query'] = args[i]
            elif 'query' not in kwargs and command == 'search':
                kwargs['query'] = args[i]
            i += 1
    
    return command, kwargs


def main():
    """Main CLI entry point"""
    if len(sys.argv) < 2:
        print_help()
        return
    
    command = sys.argv[1]
    
    if command == 'help':
        print_help()
        return
    
    cli = InventoryCLI()
    
    # Parse arguments
    cmd, kwargs = parse_args(sys.argv[1:])
    
    try:
        if cmd == 'list':
            cli.list_items()
        elif cmd == 'get':
            item_id = kwargs.get('item_id')
            if not item_id:
                print("❌ Error: Item ID is required.")
                print("   Example: python cli.py get 1")
                return
            cli.get_item(item_id)
        elif cmd == 'create':
            name = kwargs.get('name')
            if not name:
                print("❌ Error: Item name is required.")
                print("   Example: python cli.py create 'Product Name' --quantity 10 --price 9.99")
                return
            kwargs.pop('name', None)
            cli.create_item(name, **kwargs)
        elif cmd == 'update':
            item_id = kwargs.get('item_id')
            if not item_id:
                print("❌ Error: Item ID is required.")
                print("   Example: python cli.py update 1 --quantity 100")
                return
            kwargs.pop('item_id', None)
            cli.update_item(item_id, **kwargs)
        elif cmd == 'delete':
            item_id = kwargs.get('item_id')
            if not item_id:
                print("❌ Error: Item ID is required.")
                print("   Example: python cli.py delete 1")
                return
            cli.delete_item(item_id)
        elif cmd == 'search':
            query = kwargs.get('query')
            if not query:
                print("❌ Error: Search query is required.")
                print("   Example: python cli.py search 'Coca Cola'")
                return
            cli.search_items(query)
        elif cmd == 'lookup':
            barcode = kwargs.get('barcode')
            name = kwargs.get('name')
            cli.lookup_product(barcode=barcode, name=name)
        elif cmd == 'lookup-and-add':
            barcode = kwargs.get('barcode')
            name = kwargs.get('name')
            quantity = kwargs.get('quantity', 0)
            price = kwargs.get('price', 0.0)
            cli.lookup_and_add(barcode=barcode, name=name, quantity=quantity, price=price)
        elif cmd == 'enhance':
            item_id = kwargs.get('item_id')
            if not item_id:
                print("❌ Error: Item ID is required.")
                print("   Example: python cli.py enhance 1")
                return
            cli.enhance_item(item_id)
        else:
            print(f"❌ Unknown command: {command}")
            print()
            print_help()
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user.\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        print("💡 Please check your input and try again.")
        print("   Use 'python cli.py help' for usage information.\n")
        sys.exit(1)


if __name__ == '__main__':
    main()

