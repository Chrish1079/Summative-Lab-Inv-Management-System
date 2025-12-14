"""
Pytest tests for external API interactions (OpenFoodFacts)
Uses unittest.mock to simulate API responses
"""
import pytest
from unittest.mock import patch, Mock, MagicMock
from api_client import OpenFoodFactsClient
import requests


class TestOpenFoodFactsClient:
    """Test OpenFoodFacts API client"""
    
    @pytest.fixture
    def client(self):
        """Create OpenFoodFacts client"""
        return OpenFoodFactsClient()
    
    @patch('api_client.requests.Session.get')
    def test_get_product_by_barcode_success(self, mock_get, client):
        """Test successful product lookup by barcode"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'status': 1,
            'product': {
                'code': '5449000000996',
                'product_name': 'Coca-Cola',
                'product_name_en': 'Coca-Cola',
                'brands': 'Coca-Cola',
                'categories': 'Beverages, Carbonated drinks',
                'ingredients_text': 'Carbonated water, sugar, caffeine',
                'image_url': 'https://example.com/image.jpg',
                'nutriments': {
                    'energy-kcal_100g': 42,
                    'sugars_100g': 10.6
                },
                'nutriscore_grade': 'e',
                'ecoscore_grade': 'c'
            }
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = client.get_product_by_barcode('5449000000996')
        
        assert result is not None
        assert result['name'] == 'Coca-Cola'
        assert result['barcode'] == '5449000000996'
        assert result['brand'] == 'Coca-Cola'
        assert result['category'] == 'Beverages'
        assert 'nutrition_info' in result
        assert 'quality_scores' in result
    
    @patch('api_client.requests.Session.get')
    def test_get_product_by_barcode_not_found(self, mock_get, client):
        """Test product lookup by barcode - not found"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'status': 0
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = client.get_product_by_barcode('0000000000000')
        
        assert result is None
    
    @patch('api_client.requests.Session.get')
    def test_get_product_by_barcode_network_error(self, mock_get, client):
        """Test product lookup with network error"""
        mock_get.side_effect = requests.exceptions.ConnectionError("Network error")
        
        result = client.get_product_by_barcode('5449000000996')
        
        assert result is None
    
    @patch('api_client.requests.Session.get')
    def test_get_product_by_barcode_timeout(self, mock_get, client):
        """Test product lookup with timeout"""
        mock_get.side_effect = requests.exceptions.Timeout("Request timeout")
        
        result = client.get_product_by_barcode('5449000000996')
        
        assert result is None
    
    @patch('api_client.requests.Session.get')
    def test_get_product_by_barcode_http_error(self, mock_get, client):
        """Test product lookup with HTTP error"""
        mock_response = Mock()
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("404 Not Found")
        mock_get.return_value = mock_response
        
        result = client.get_product_by_barcode('5449000000996')
        
        assert result is None
    
    @patch('api_client.requests.Session.get')
    def test_search_product_by_name_success(self, mock_get, client):
        """Test successful product search by name"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'products': [{
                'code': '5449000000996',
                'product_name': 'Coca-Cola',
                'brands': 'Coca-Cola',
                'categories': 'Beverages',
                'ingredients_text': 'Carbonated water, sugar'
            }]
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = client.search_product_by_name('Coca-Cola')
        
        assert result is not None
        assert result['name'] == 'Coca-Cola'
        assert result['barcode'] == '5449000000996'
    
    @patch('api_client.requests.Session.get')
    def test_search_product_by_name_not_found(self, mock_get, client):
        """Test product search by name - not found"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'products': []
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = client.search_product_by_name('NonExistentProduct')
        
        assert result is None
    
    @patch('api_client.requests.Session.get')
    def test_search_product_by_name_empty_list(self, mock_get, client):
        """Test product search with empty products list"""
        mock_response = Mock()
        mock_response.json.return_value = {}
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = client.search_product_by_name('Product')
        
        assert result is None
    
    @patch('api_client.requests.Session.get')
    def test_parse_product_data_comprehensive(self, mock_get, client):
        """Test parsing comprehensive product data"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'status': 1,
            'product': {
                'code': '1234567890123',
                'product_name': 'Test Product',
                'brands': 'Test Brand',
                'categories': 'Category1, Category2',
                'ingredients_text': 'Ingredient1, Ingredient2',
                'image_url': 'https://example.com/image.jpg',
                'nutriments': {
                    'energy-kcal_100g': 100,
                    'sugars_100g': 20,
                    'fat_100g': 10,
                    'proteins_100g': 5,
                    'carbohydrates_100g': 30
                },
                'nutriscore_grade': 'b',
                'ecoscore_grade': 'a',
                'packaging': 'Plastic bottle',
                'origins': 'United States',
                'labels': 'Organic, Fair Trade',
                'allergens': 'Milk, Nuts',
                'ingredients_n': 5
            }
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = client.get_product_by_barcode('1234567890123')
        
        assert result is not None
        assert result['name'] == 'Test Product'
        assert result['brand'] == 'Test Brand'
        assert result['category'] == 'Category1'
        assert 'nutrition_info' in result
        assert result['nutrition_info']['energy_kcal_100g'] == 100
        assert 'quality_scores' in result
        assert result['quality_scores']['nutriscore_grade'] == 'b'
        assert result['packaging'] == 'Plastic bottle'
        assert result['origin'] == 'United States'
    
    @patch('api_client.requests.Session.get')
    def test_parse_product_data_minimal(self, mock_get, client):
        """Test parsing minimal product data"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'status': 1,
            'product': {
                'code': '1234567890123',
                'product_name': 'Minimal Product'
            }
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = client.get_product_by_barcode('1234567890123')
        
        assert result is not None
        assert result['name'] == 'Minimal Product'
        assert result['barcode'] == '1234567890123'
    
    @patch('api_client.requests.Session.get')
    def test_get_description_fallback(self, mock_get, client):
        """Test description extraction with fallback fields"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'status': 1,
            'product': {
                'code': '123',
                'product_name': 'Product',
                'generic_name_en': 'Generic description'
            }
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = client.get_product_by_barcode('123')
        
        assert result is not None
        assert result['description'] == 'Generic description'
    
    def test_user_agent_header(self, client):
        """Test that User-Agent header is set correctly"""
        assert hasattr(client.session, 'headers')
        assert 'User-Agent' in client.session.headers
        assert 'Inventory-Management-System' in client.session.headers['User-Agent']


class TestExternalAPIRoutes:
    """Test external API routes in Flask app"""
    
    @pytest.fixture
    def client(self):
        """Create test client"""
        from app import app, inventory_storage
        app.config['TESTING'] = True
        inventory_storage.clear()
        import app as app_module
        app_module.next_id = 1
        return app.test_client()
    
    @patch('api_client.OpenFoodFactsClient.get_product_by_barcode')
    def test_lookup_product_by_barcode(self, mock_lookup, client):
        """Test GET /products/lookup with barcode"""
        mock_lookup.return_value = {
            'name': 'Coca-Cola',
            'barcode': '5449000000996',
            'brand': 'Coca-Cola'
        }
        
        response = client.get('/products/lookup?barcode=5449000000996')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['name'] == 'Coca-Cola'
        mock_lookup.assert_called_once_with('5449000000996')
    
    @patch('api_client.OpenFoodFactsClient.search_product_by_name')
    def test_lookup_product_by_name(self, mock_search, client):
        """Test GET /products/lookup with name"""
        mock_search.return_value = {
            'name': 'Coca-Cola',
            'barcode': '5449000000996'
        }
        
        response = client.get('/products/lookup?name=Coca-Cola')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['name'] == 'Coca-Cola'
        mock_search.assert_called_once_with('Coca-Cola')
    
    def test_lookup_product_missing_params(self, client):
        """Test GET /products/lookup without parameters"""
        response = client.get('/products/lookup')
        
        assert response.status_code == 400
        data = response.get_json()
        assert 'error' in data
    
    @patch('api_client.OpenFoodFactsClient.get_product_by_barcode')
    def test_lookup_product_not_found(self, mock_lookup, client):
        """Test GET /products/lookup when product not found"""
        mock_lookup.return_value = None
        
        response = client.get('/products/lookup?barcode=0000000000000')
        
        assert response.status_code == 404
        data = response.get_json()
        assert 'error' in data
    
    @patch('api_client.OpenFoodFactsClient.get_product_by_barcode')
    def test_lookup_and_add_success(self, mock_lookup, client):
        """Test POST /products/lookup-and-add successful"""
        mock_lookup.return_value = {
            'name': 'Coca-Cola',
            'barcode': '5449000000996',
            'brand': 'Coca-Cola',
            'category': 'Beverages'
        }
        
        response = client.post('/products/lookup-and-add',
                              json={
                                  'barcode': '5449000000996',
                                  'quantity': 50,
                                  'price': 1.50
                              })
        
        assert response.status_code == 201
        data = response.get_json()
        assert data['name'] == 'Coca-Cola'
        assert data['quantity'] == 50
        assert data['price'] == 1.50
    
    @patch('api_client.OpenFoodFactsClient.get_product_by_barcode')
    def test_lookup_and_add_duplicate(self, mock_lookup, client):
        """Test POST /products/lookup-and-add with duplicate barcode"""
        from app import inventory_storage, generate_id
        from datetime import datetime
        
        # Create existing item
        existing_item = {
            'id': generate_id(),
            'name': 'Existing Product',
            'barcode': '5449000000996',
            'quantity': 10,
            'created_at': datetime.utcnow().isoformat(),
            'updated_at': datetime.utcnow().isoformat()
        }
        inventory_storage.append(existing_item)
        
        mock_lookup.return_value = {
            'name': 'Coca-Cola',
            'barcode': '5449000000996'
        }
        
        response = client.post('/products/lookup-and-add',
                              json={
                                  'barcode': '5449000000996',
                                  'quantity': 50
                              })
        
        assert response.status_code == 400
        data = response.get_json()
        assert 'error' in data
        assert 'already exists' in data['error'].lower()
    
    @patch('api_client.OpenFoodFactsClient.get_product_by_barcode')
    def test_enhance_item_success(self, mock_lookup, client):
        """Test POST /inventory/<id>/enhance successful"""
        from app import inventory_storage, generate_id
        from datetime import datetime
        
        # Create item
        item = {
            'id': generate_id(),
            'name': 'Product',
            'barcode': '5449000000996',
            'quantity': 10,
            'price': 1.0,
            'created_at': datetime.utcnow().isoformat(),
            'updated_at': datetime.utcnow().isoformat()
        }
        inventory_storage.append(item)
        
        mock_lookup.return_value = {
            'name': 'Enhanced Product',
            'barcode': '5449000000996',
            'brand': 'Brand',
            'category': 'Category',
            'nutrition_info': {'energy_kcal_100g': 100}
        }
        
        response = client.post(f'/inventory/{item["id"]}/enhance')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['brand'] == 'Brand'
        assert data['category'] == 'Category'
        assert 'nutrition_info' in data
        # Verify quantity and price preserved
        assert data['quantity'] == 10
        assert data['price'] == 1.0

