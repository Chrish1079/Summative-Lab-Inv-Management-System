# Testing Guide

## Overview
This guide covers unit testing for the Inventory Management System using pytest and unittest.mock.

## Test Structure

The test suite is organized into three main test files:

1. **test_api_endpoints.py** - Tests for REST API endpoints (GET, POST, PATCH, DELETE)
2. **test_cli_commands.py** - Tests for CLI commands and interactions
3. **test_external_api.py** - Tests for OpenFoodFacts API integration

## Running Tests

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run All Tests
```bash
pytest
```

### Run with Verbose Output
```bash
pytest -v
```

### Run Specific Test File
```bash
pytest test_api_endpoints.py
pytest test_cli_commands.py
pytest test_external_api.py
```

### Run Specific Test Class
```bash
pytest test_api_endpoints.py::TestGETEndpoints
```

### Run Specific Test
```bash
pytest test_api_endpoints.py::TestGETEndpoints::test_get_all_items
```

### Run with Coverage
```bash
pytest --cov=app --cov=api_client --cov=cli --cov-report=html
```

### Run Tests in Parallel
```bash
pytest -n auto
```

## Test Categories

### API Endpoint Tests

Tests cover all REST endpoints:

- **GET /inventory** - List all items
- **GET /inventory/<id>** - Get specific item
- **POST /inventory** - Create new item
- **PATCH /inventory/<id>** - Update item
- **DELETE /inventory/<id>** - Delete item
- **GET /inventory/search** - Search items

Each endpoint is tested for:
- Success cases
- Error cases (404, 400, etc.)
- Input validation
- Edge cases

### CLI Command Tests

Tests cover all CLI commands:

- `list` - List items
- `get <id>` - Get item details
- `create` - Create item
- `update` - Update item
- `delete` - Delete item
- `search` - Search items
- `lookup` - Find in OpenFoodFacts
- `lookup-and-add` - Add from OpenFoodFacts
- `enhance` - Enhance item

Each command is tested for:
- Successful execution
- Input validation
- Error handling
- Connection errors
- API failures

### External API Tests

Tests cover OpenFoodFacts integration:

- Product lookup by barcode
- Product search by name
- Data parsing and normalization
- Error handling (network errors, timeouts, HTTP errors)
- Comprehensive data extraction

## Mocking External APIs

We use `unittest.mock` to simulate external API responses:

```python
@patch('api_client.requests.Session.get')
def test_get_product_by_barcode_success(self, mock_get, client):
    mock_response = Mock()
    mock_response.json.return_value = {
        'status': 1,
        'product': {...}
    }
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response
    
    result = client.get_product_by_barcode('123')
    assert result is not None
```

## Test Fixtures

### Client Fixture
```python
@pytest.fixture
def client():
    """Create test client and clean storage"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        inventory_storage.clear()
        yield client
        inventory_storage.clear()
```

### Sample Item Fixture
```python
@pytest.fixture
def sample_item():
    """Create a sample item for testing"""
    return {
        'name': 'Test Product',
        'barcode': '1234567890123',
        'quantity': 10,
        'price': 9.99
    }
```

## Debugging Tests

### Flask Debug Mode

Enable Flask debug mode for detailed error messages:

```python
app.config['DEBUG'] = True
app.config['TESTING'] = True
```

### Print Debug Information

Add print statements in tests:

```python
def test_something(client):
    response = client.get('/inventory')
    print(f"Status: {response.status_code}")
    print(f"Data: {response.get_json()}")
```

### Use pytest's --pdb Flag

Drop into debugger on failure:

```bash
pytest --pdb
```

### Use pytest's -s Flag

Show print statements:

```bash
pytest -s
```

## API Validation with Postman

### Setting Up Postman

1. **Import Collection** (create manually):
   - Create a new collection "Inventory Management API"
   - Add requests for each endpoint

2. **Environment Variables**:
   - `base_url`: `http://localhost:5000`
   - `item_id`: `1` (update after creating item)

### Test Endpoints

#### GET /inventory
- Method: GET
- URL: `{{base_url}}/inventory`
- Expected: 200, array of items

#### GET /inventory/:id
- Method: GET
- URL: `{{base_url}}/inventory/{{item_id}}`
- Expected: 200, single item object

#### POST /inventory
- Method: POST
- URL: `{{base_url}}/inventory`
- Headers: `Content-Type: application/json`
- Body:
```json
{
  "name": "Test Product",
  "barcode": "1234567890123",
  "quantity": 10,
  "price": 9.99
}
```
- Expected: 201, created item

#### PATCH /inventory/:id
- Method: PATCH
- URL: `{{base_url}}/inventory/{{item_id}}`
- Headers: `Content-Type: application/json`
- Body:
```json
{
  "quantity": 20,
  "price": 15.99
}
```
- Expected: 200, updated item

#### DELETE /inventory/:id
- Method: DELETE
- URL: `{{base_url}}/inventory/{{item_id}}`
- Expected: 200, success message

#### GET /products/lookup
- Method: GET
- URL: `{{base_url}}/products/lookup?barcode=5449000000996`
- Expected: 200, product data

### Postman Test Scripts

Add test scripts in Postman:

```javascript
// Test for GET /inventory
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response is an array", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.be.an('array');
});

// Test for POST /inventory
pm.test("Status code is 201", function () {
    pm.response.to.have.status(201);
});

pm.test("Item has required fields", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.have.property('id');
    pm.expect(jsonData).to.have.property('name');
});
```

## Common Test Patterns

### Testing Success Cases
```python
def test_create_item(self, client, sample_item):
    response = client.post('/inventory',
                          data=json.dumps(sample_item),
                          content_type='application/json')
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['name'] == sample_item['name']
```

### Testing Error Cases
```python
def test_get_item_not_found(self, client):
    response = client.get('/inventory/99999')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert 'error' in data
```

### Testing with Mocks
```python
@patch('api_client.requests.Session.get')
def test_lookup_product(self, mock_get, client):
    mock_response = Mock()
    mock_response.json.return_value = {...}
    mock_get.return_value = mock_response
    
    result = client.get('/products/lookup?barcode=123')
    assert result.status_code == 200
```

## Test Coverage Goals

- **API Endpoints**: 100% coverage
- **CLI Commands**: 90%+ coverage
- **External API**: 90%+ coverage
- **Error Handling**: 100% coverage

## Continuous Integration

### GitHub Actions Example

```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: pytest --cov --cov-report=xml
```

## Troubleshooting

### Tests Failing Due to Storage State

**Problem**: Tests interfere with each other due to shared storage.

**Solution**: Use fixtures to clear storage before each test:
```python
@pytest.fixture
def client():
    inventory_storage.clear()
    yield client
    inventory_storage.clear()
```

### Mock Not Working

**Problem**: Mock not being applied correctly.

**Solution**: Ensure you're patching the correct import path:
```python
@patch('api_client.requests.Session.get')  # Correct
# Not: @patch('requests.get')  # Wrong
```

### Connection Errors in Tests

**Problem**: Tests trying to connect to real API.

**Solution**: Always mock external API calls:
```python
@patch('api_client.requests.Session.get')
def test_something(self, mock_get):
    # Mock the response
    ...
```

## Best Practices

1. **Isolate Tests**: Each test should be independent
2. **Use Fixtures**: Reuse common setup code
3. **Mock External Dependencies**: Don't make real API calls
4. **Test Edge Cases**: Include boundary conditions
5. **Test Error Handling**: Verify error responses
6. **Keep Tests Fast**: Use mocks instead of real network calls
7. **Clear State**: Reset storage between tests
8. **Use Descriptive Names**: Test names should explain what they test

## Example Test Run

```bash
$ pytest -v

test_api_endpoints.py::TestGETEndpoints::test_get_all_items PASSED
test_api_endpoints.py::TestGETEndpoints::test_get_item_by_id PASSED
test_api_endpoints.py::TestPOSTEndpoints::test_create_item PASSED
test_cli_commands.py::TestInventoryCLI::test_list_items_success PASSED
test_external_api.py::TestOpenFoodFactsClient::test_get_product_by_barcode_success PASSED
...

======================== 45 passed in 2.34s ========================
```

