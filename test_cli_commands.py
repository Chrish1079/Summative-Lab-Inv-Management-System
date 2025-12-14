"""
Pytest tests for CLI commands
Uses unittest.mock to simulate API responses
"""
import pytest
from unittest.mock import patch, Mock, MagicMock
import sys
from io import StringIO
from cli import InventoryCLI, main, parse_args


class TestInventoryCLI:
    """Test CLI class methods"""
    
    @pytest.fixture
    def cli(self):
        """Create CLI instance"""
        return InventoryCLI(base_url="http://localhost:5000")
    
    @patch('cli.requests.get')
    def test_list_items_success(self, mock_get, cli):
        """Test list_items with successful response"""
        mock_response = Mock()
        mock_response.json.return_value = [
            {'id': 1, 'name': 'Product 1', 'quantity': 10, 'price': 9.99, 'barcode': '123'}
        ]
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        # Capture stdout
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.list_items()
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Product 1' in output
        assert '10' in output
    
    @patch('cli.requests.get')
    def test_list_items_empty(self, mock_get, cli):
        """Test list_items with empty inventory"""
        mock_response = Mock()
        mock_response.json.return_value = []
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.list_items()
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'No items' in output
    
    @patch('cli.requests.get')
    def test_list_items_connection_error(self, mock_get, cli):
        """Test list_items with connection error"""
        mock_get.side_effect = Exception("Connection failed")
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.list_items()
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Error' in output
    
    @patch('cli.requests.get')
    def test_get_item_success(self, mock_get, cli):
        """Test get_item with successful response"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': 1,
            'name': 'Test Product',
            'quantity': 10,
            'price': 9.99
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.get_item(1)
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Test Product' in output
    
    @patch('cli.requests.post')
    def test_create_item_success(self, mock_post, cli):
        """Test create_item with successful response"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': 1,
            'name': 'New Product',
            'quantity': 10,
            'price': 9.99
        }
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.create_item('New Product', quantity=10, price=9.99)
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'created successfully' in output.lower()
    
    def test_create_item_validation_empty_name(self, cli):
        """Test create_item validates empty name"""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.create_item('')
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Error' in output or 'required' in output.lower()
    
    def test_create_item_validation_negative_quantity(self, cli):
        """Test create_item validates negative quantity"""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.create_item('Product', quantity=-1)
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Error' in output or 'negative' in output.lower()
    
    @patch('cli.requests.patch')
    def test_update_item_success(self, mock_patch, cli):
        """Test update_item with successful response"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': 1,
            'name': 'Updated Product',
            'quantity': 20,
            'price': 15.99
        }
        mock_response.raise_for_status = Mock()
        mock_patch.return_value = mock_response
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.update_item(1, quantity=20, price=15.99)
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'updated successfully' in output.lower()
    
    def test_update_item_no_fields(self, cli):
        """Test update_item with no fields to update"""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.update_item(1)
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Error' in output or 'No fields' in output
    
    @patch('cli.requests.delete')
    @patch('cli.requests.get')
    def test_delete_item_success(self, mock_get, mock_delete, cli):
        """Test delete_item with successful response"""
        # Mock get for confirmation
        mock_get_response = Mock()
        mock_get_response.json.return_value = {
            'id': 1,
            'name': 'Product to Delete'
        }
        mock_get_response.raise_for_status = Mock()
        mock_get.return_value = mock_get_response
        
        # Mock delete
        mock_delete_response = Mock()
        mock_delete_response.json.return_value = {'message': 'Item deleted successfully'}
        mock_delete_response.raise_for_status = Mock()
        mock_delete.return_value = mock_delete_response
        
        # Mock input for confirmation
        with patch('builtins.input', return_value='yes'):
            old_stdout = sys.stdout
            sys.stdout = StringIO()
            
            cli.delete_item(1)
            
            output = sys.stdout.getvalue()
            sys.stdout = old_stdout
            
            assert 'deleted successfully' in output.lower()
    
    @patch('cli.requests.get')
    def test_search_items_success(self, mock_get, cli):
        """Test search_items with successful response"""
        mock_response = Mock()
        mock_response.json.return_value = [
            {'id': 1, 'name': 'Test Product', 'quantity': 10, 'price': 9.99}
        ]
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.search_items('Test')
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Test Product' in output
    
    def test_search_items_empty_query(self, cli):
        """Test search_items validates empty query"""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.search_items('')
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Error' in output or 'required' in output.lower()
    
    @patch('cli.requests.get')
    def test_lookup_product_success(self, mock_get, cli):
        """Test lookup_product with successful response"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'name': 'Coca-Cola',
            'barcode': '5449000000996',
            'brand': 'Coca-Cola'
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.lookup_product(barcode='5449000000996')
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'Coca-Cola' in output
    
    @patch('cli.requests.post')
    def test_lookup_and_add_success(self, mock_post, cli):
        """Test lookup_and_add with successful response"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': 1,
            'name': 'Coca-Cola',
            'barcode': '5449000000996',
            'quantity': 50,
            'price': 1.50
        }
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.lookup_and_add(barcode='5449000000996', quantity=50, price=1.50)
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'added to inventory' in output.lower()
    
    @patch('cli.requests.post')
    def test_enhance_item_success(self, mock_post, cli):
        """Test enhance_item with successful response"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': 1,
            'name': 'Enhanced Product',
            'nutrition_info': {'energy_kcal_100g': 100}
        }
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        cli.enhance_item(1)
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        assert 'enhanced successfully' in output.lower()


class TestCLIArgumentParsing:
    """Test CLI argument parsing"""
    
    def test_parse_args_list(self):
        """Test parsing list command"""
        cmd, kwargs = parse_args(['list'])
        assert cmd == 'list'
        assert kwargs == {}
    
    def test_parse_args_get(self):
        """Test parsing get command"""
        cmd, kwargs = parse_args(['get', '1'])
        assert cmd == 'get'
        assert kwargs['item_id'] == 1
    
    def test_parse_args_create(self):
        """Test parsing create command"""
        cmd, kwargs = parse_args(['create', 'Product Name', '--quantity', '10', '--price', '9.99'])
        assert cmd == 'create'
        assert kwargs['name'] == 'Product Name'
        assert kwargs['quantity'] == 10
        assert kwargs['price'] == 9.99
    
    def test_parse_args_update(self):
        """Test parsing update command"""
        cmd, kwargs = parse_args(['update', '1', '--quantity', '20'])
        assert cmd == 'update'
        assert kwargs['item_id'] == 1
        assert kwargs['quantity'] == 20
    
    def test_parse_args_search(self):
        """Test parsing search command"""
        cmd, kwargs = parse_args(['search', 'query'])
        assert cmd == 'search'
        assert kwargs['query'] == 'query'
    
    def test_parse_args_lookup(self):
        """Test parsing lookup command"""
        cmd, kwargs = parse_args(['lookup', '--barcode', '123'])
        assert cmd == 'lookup'
        assert kwargs['barcode'] == '123'

