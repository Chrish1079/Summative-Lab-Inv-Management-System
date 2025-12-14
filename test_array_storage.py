"""
Simple test script to demonstrate array-based storage
"""
from app import app, inventory_storage
import json

def test_array_storage():
    """Test the array-based storage system"""
    with app.test_client() as client:
        print("Testing Array-Based Storage System")
        print("=" * 50)
        
        # Test 1: Create an item
        print("\n1. Creating a new item...")
        response = client.post('/inventory', 
            json={
                'name': 'Test Product',
                'barcode': '1234567890123',
                'quantity': 10,
                'price': 9.99
            },
            content_type='application/json'
        )
        assert response.status_code == 201
        item1 = response.get_json()
        print(f"   Created item ID: {item1['id']}")
        print(f"   Storage now has {len(inventory_storage)} item(s)")
        
        # Test 2: Get all items
        print("\n2. Getting all items...")
        response = client.get('/inventory')
        assert response.status_code == 200
        items = response.get_json()
        print(f"   Retrieved {len(items)} item(s)")
        
        # Test 3: Get specific item
        print("\n3. Getting item by ID...")
        item_id = item1['id']
        response = client.get(f'/inventory/{item_id}')
        assert response.status_code == 200
        item = response.get_json()
        print(f"   Item name: {item['name']}")
        
        # Test 4: Update item
        print("\n4. Updating item...")
        response = client.patch(f'/inventory/{item_id}',
            json={'quantity': 20, 'price': 19.99},
            content_type='application/json'
        )
        assert response.status_code == 200
        updated_item = response.get_json()
        print(f"   Updated quantity: {updated_item['quantity']}")
        print(f"   Updated price: {updated_item['price']}")
        
        # Test 5: Create another item
        print("\n5. Creating another item...")
        response = client.post('/inventory',
            json={
                'name': 'Another Product',
                'quantity': 5,
                'price': 5.50
            },
            content_type='application/json'
        )
        assert response.status_code == 201
        item2 = response.get_json()
        print(f"   Created item ID: {item2['id']}")
        print(f"   Storage now has {len(inventory_storage)} item(s)")
        
        # Test 6: Search items
        print("\n6. Searching items...")
        response = client.get('/inventory/search?q=Test')
        assert response.status_code == 200
        results = response.get_json()
        print(f"   Found {len(results)} matching item(s)")
        
        # Test 7: Delete item
        print("\n7. Deleting item...")
        response = client.delete(f'/inventory/{item_id}')
        assert response.status_code == 200
        print(f"   Storage now has {len(inventory_storage)} item(s)")
        
        # Test 8: Verify deletion
        print("\n8. Verifying deletion...")
        response = client.get(f'/inventory/{item_id}')
        assert response.status_code == 404
        print("   Item successfully deleted")
        
        print("\n" + "=" * 50)
        print("All tests passed! Array storage is working correctly.")
        print(f"Final storage count: {len(inventory_storage)} item(s)")

if __name__ == '__main__':
    # Clear storage before testing
    inventory_storage.clear()
    from app import next_id
    import app as app_module
    app_module.next_id = 1
    
    test_array_storage()

