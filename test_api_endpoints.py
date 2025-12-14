"""
Pytest tests for API endpoints (GET, POST, PATCH, DELETE)
Tests use array-based storage
"""
import pytest
import json
from app import app, inventory_storage, find_item_by_id, find_item_by_barcode
import app as app_module


@pytest.fixture
def client():
    """Create test client and clean storage"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        # Clear storage before each test
        inventory_storage.clear()
        # Reset next_id
        app_module.next_id = 1
        yield client
        # Clean up after test
        inventory_storage.clear()
        app_module.next_id = 1


@pytest.fixture
def sample_item():
    """Create a sample item for testing"""
    return {
        'name': 'Test Product',
        'barcode': '1234567890123',
        'quantity': 10,
        'price': 9.99,
        'category': 'Test Category',
        'brand': 'Test Brand'
    }


class TestGETEndpoints:
    """Test GET endpoints"""
    
    def test_get_all_items_empty(self, client):
        """Test GET /inventory with empty storage"""
        response = client.get('/inventory')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_get_all_items(self, client, sample_item):
        """Test GET /inventory returns all items"""
        # Add test items
        response = client.post('/inventory', 
                              data=json.dumps(sample_item),
                              content_type='application/json')
        assert response.status_code == 201
        
        # Get all items
        response = client.get('/inventory')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]['name'] == 'Test Product'
    
    def test_get_item_by_id(self, client, sample_item):
        """Test GET /inventory/<id> returns specific item"""
        # Create item
        response = client.post('/inventory',
                              data=json.dumps(sample_item),
                              content_type='application/json')
        assert response.status_code == 201
        item_data = json.loads(response.data)
        item_id = item_data['id']
        
        # Get item by ID
        response = client.get(f'/inventory/{item_id}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['name'] == 'Test Product'
        assert data['barcode'] == '1234567890123'
        assert data['id'] == item_id
    
    def test_get_item_not_found(self, client):
        """Test GET /inventory/<id> with non-existent ID"""
        response = client.get('/inventory/99999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_search_items(self, client, sample_item):
        """Test GET /inventory/search finds items"""
        # Create item
        client.post('/inventory',
                   data=json.dumps(sample_item),
                   content_type='application/json')
        
        # Search
        response = client.get('/inventory/search?q=Test')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 1
    
    def test_search_items_no_query(self, client):
        """Test GET /inventory/search without query parameter"""
        response = client.get('/inventory/search')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data


class TestPOSTEndpoints:
    """Test POST endpoints"""
    
    def test_create_item(self, client, sample_item):
        """Test POST /inventory creates new item"""
        response = client.post('/inventory',
                              data=json.dumps(sample_item),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['name'] == 'Test Product'
        assert data['barcode'] == '1234567890123'
        assert data['quantity'] == 10
        assert data['price'] == 9.99
        assert 'id' in data
        assert 'created_at' in data
        assert 'updated_at' in data
    
    def test_create_item_missing_name(self, client):
        """Test POST /inventory without name fails"""
        item = {'barcode': '1234567890123'}
        response = client.post('/inventory',
                              data=json.dumps(item),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_item_duplicate_barcode(self, client, sample_item):
        """Test POST /inventory with duplicate barcode fails"""
        # Create first item
        client.post('/inventory',
                   data=json.dumps(sample_item),
                   content_type='application/json')
        
        # Try to create duplicate
        response = client.post('/inventory',
                              data=json.dumps(sample_item),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_item_defaults(self, client):
        """Test POST /inventory with minimal data uses defaults"""
        item = {'name': 'Minimal Product'}
        response = client.post('/inventory',
                              data=json.dumps(item),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['quantity'] == 0
        assert data['price'] == 0.0


class TestPATCHEndpoints:
    """Test PATCH endpoints"""
    
    def test_update_item(self, client, sample_item):
        """Test PATCH /inventory/<id> updates item"""
        # Create item
        response = client.post('/inventory',
                              data=json.dumps(sample_item),
                              content_type='application/json')
        item_data = json.loads(response.data)
        item_id = item_data['id']
        
        # Update item
        update_data = {'quantity': 20, 'price': 15.99}
        response = client.patch(f'/inventory/{item_id}',
                               data=json.dumps(update_data),
                               content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['quantity'] == 20
        assert data['price'] == 15.99
        assert data['name'] == 'Test Product'  # Name unchanged
    
    def test_update_item_not_found(self, client):
        """Test PATCH /inventory/<id> with non-existent ID"""
        update_data = {'quantity': 20}
        response = client.patch('/inventory/99999',
                               data=json.dumps(update_data),
                               content_type='application/json')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_item_no_data(self, client, sample_item):
        """Test PATCH /inventory/<id> without data fails"""
        # Create item
        response = client.post('/inventory',
                              data=json.dumps(sample_item),
                              content_type='application/json')
        item_data = json.loads(response.data)
        item_id = item_data['id']
        
        # Update without data
        response = client.patch(f'/inventory/{item_id}',
                               data=json.dumps({}),
                               content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_item_partial(self, client, sample_item):
        """Test PATCH /inventory/<id> updates only provided fields"""
        # Create item
        response = client.post('/inventory',
                              data=json.dumps(sample_item),
                              content_type='application/json')
        item_data = json.loads(response.data)
        item_id = item_data['id']
        
        # Update only quantity
        response = client.patch(f'/inventory/{item_id}',
                               data=json.dumps({'quantity': 50}),
                               content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['quantity'] == 50
        assert data['price'] == 9.99  # Price unchanged
        assert data['name'] == 'Test Product'  # Name unchanged


class TestDELETEEndpoints:
    """Test DELETE endpoints"""
    
    def test_delete_item(self, client, sample_item):
        """Test DELETE /inventory/<id> removes item"""
        # Create item
        response = client.post('/inventory',
                              data=json.dumps(sample_item),
                              content_type='application/json')
        item_data = json.loads(response.data)
        item_id = item_data['id']
        
        # Delete item
        response = client.delete(f'/inventory/{item_id}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        
        # Verify item is deleted
        response = client.get(f'/inventory/{item_id}')
        assert response.status_code == 404
    
    def test_delete_item_not_found(self, client):
        """Test DELETE /inventory/<id> with non-existent ID"""
        response = client.delete('/inventory/99999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data


class TestErrorHandling:
    """Test error handling"""
    
    def test_404_handler(self, client):
        """Test 404 error handler"""
        response = client.get('/nonexistent')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_invalid_json(self, client):
        """Test handling of invalid JSON"""
        response = client.post('/inventory',
                              data='invalid json',
                              content_type='application/json')
        assert response.status_code in [400, 500]

