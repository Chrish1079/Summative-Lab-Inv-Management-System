# Inventory Management System

A comprehensive inventory management system with Flask REST API, external API integration (OpenFoodFacts), CLI interface, and comprehensive unit tests.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [API Endpoints](#api-endpoints)
- [CLI Usage](#cli-usage)
- [Testing](#testing)
- [Code Comments and Maintainability](#code-comments-and-maintainability)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## ✨ Features

- **RESTful API**: Full CRUD operations following REST conventions
- **In-Memory Storage**: Array-based storage for development and testing
- **External API Integration**: Fetch product details from OpenFoodFacts API by barcode or name
- **CLI Interface**: User-friendly command-line tool with comprehensive error handling
- **Unit Tests**: Complete test coverage using pytest and unittest.mock
- **Input Validation**: Robust validation for all inputs
- **Error Handling**: Comprehensive error handling with helpful messages

## 📁 Project Structure

```
.
├── app.py                      # Flask REST API application
├── api_client.py               # OpenFoodFacts API integration
├── cli.py                      # Command-line interface
├── test_api_endpoints.py       # API endpoint tests
├── test_cli_commands.py        # CLI command tests
├── test_external_api.py        # External API integration tests
├── requirements.txt            # Python dependencies
├── pytest.ini                  # Pytest configuration
├── README.md                   # This file
├── CLI_USER_GUIDE.md          # Detailed CLI documentation
├── TESTING_GUIDE.md            # Testing documentation
└── OPENFOODFACTS_INTEGRATION.md # OpenFoodFacts integration guide
```

## 🚀 Installation and Setup

### Prerequisites

- **Python 3.7 or higher**
- **pip** (Python package manager)
- **Internet connection** (for OpenFoodFacts API integration)

### Step-by-Step Installation

#### 1. Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd Summative-Lab-Inv-Management-System

# Or download and extract the project files
```

#### 2. Create a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask 3.0.0
- requests 2.31.0
- Werkzeug 3.0.1
- pytest 7.4.3
- pytest-cov 4.1.0

#### 4. Verify Installation

```bash
# Check Python version
python --version  # Should be 3.7+

# Verify Flask installation
python -c "import flask; print(flask.__version__)"
```

### Starting the Application

#### Start the Flask Server

```bash
python app.py
```

The server will start on `http://localhost:5000` with debug mode enabled.

**Expected Output:**
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

#### Verify Server is Running

Open a new terminal and test the API:

```bash
# Test the API
curl http://localhost:5000/inventory

# Or use the CLI
python cli.py list
```

## 📡 API Endpoints

All endpoints follow RESTful conventions and return JSON responses.

### Base URL
```
http://localhost:5000
```

### Inventory Management Endpoints

#### 1. GET /inventory
**Fetch all inventory items**

**Request:**
```bash
GET /inventory
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Coca Cola",
    "barcode": "5449000000996",
    "quantity": 50,
    "price": 1.50,
    "category": "Beverages",
    "brand": "Coca-Cola",
    "description": "Carbonated soft drink",
    "image_url": "https://example.com/image.jpg",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

**Example:**
```bash
curl http://localhost:5000/inventory
```

---

#### 2. GET /inventory/<id>
**Fetch a single item by ID**

**Request:**
```bash
GET /inventory/1
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "Coca Cola",
  "barcode": "5449000000996",
  "quantity": 50,
  "price": 1.50,
  "category": "Beverages",
  "brand": "Coca-Cola",
  "description": "Carbonated soft drink",
  "image_url": "https://example.com/image.jpg",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "Resource not found"
}
```

**Example:**
```bash
curl http://localhost:5000/inventory/1
```

---

#### 3. POST /inventory
**Create a new inventory item**

**Request:**
```bash
POST /inventory
Content-Type: application/json
```

**Request Body:**
```json
{
  "name": "Coca Cola",
  "barcode": "5449000000996",
  "quantity": 50,
  "price": 1.50,
  "category": "Beverages",
  "brand": "Coca-Cola",
  "description": "Carbonated soft drink",
  "image_url": "https://example.com/image.jpg"
}
```

**Required Fields:**
- `name` (string) - Product name

**Optional Fields:**
- `barcode` (string) - Product barcode (must be unique)
- `quantity` (integer) - Stock quantity (default: 0)
- `price` (float) - Product price (default: 0.0)
- `category` (string) - Product category
- `description` (string) - Product description
- `brand` (string) - Product brand
- `image_url` (string) - Product image URL

**Response (201 Created):**
```json
{
  "id": 1,
  "name": "Coca Cola",
  "barcode": "5449000000996",
  "quantity": 50,
  "price": 1.50,
  "category": "Beverages",
  "brand": "Coca-Cola",
  "description": "Carbonated soft drink",
  "image_url": "https://example.com/image.jpg",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Name is required"
}
```

**Example:**
```bash
curl -X POST http://localhost:5000/inventory \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Coca Cola",
    "barcode": "5449000000996",
    "quantity": 50,
    "price": 1.50
  }'
```

---

#### 4. PATCH /inventory/<id>
**Update an existing item (partial update)**

**Request:**
```bash
PATCH /inventory/1
Content-Type: application/json
```

**Request Body (any combination of fields):**
```json
{
  "quantity": 100,
  "price": 1.75,
  "name": "Updated Name"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "Updated Name",
  "barcode": "5449000000996",
  "quantity": 100,
  "price": 1.75,
  "category": "Beverages",
  "brand": "Coca-Cola",
  "description": "Carbonated soft drink",
  "image_url": "https://example.com/image.jpg",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

**Error Responses:**
- **400 Bad Request**: No data provided or duplicate barcode
- **404 Not Found**: Item not found

**Example:**
```bash
curl -X PATCH http://localhost:5000/inventory/1 \
  -H "Content-Type: application/json" \
  -d '{
    "quantity": 100,
    "price": 1.75
  }'
```

---

#### 5. DELETE /inventory/<id>
**Remove an item from inventory**

**Request:**
```bash
DELETE /inventory/1
```

**Response (200 OK):**
```json
{
  "message": "Item deleted successfully"
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "Resource not found"
}
```

**Example:**
```bash
curl -X DELETE http://localhost:5000/inventory/1
```

---

#### 6. GET /inventory/search
**Search items by name or barcode**

**Request:**
```bash
GET /inventory/search?q=query
```

**Query Parameters:**
- `q` (required) - Search query string

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Coca Cola",
    "barcode": "5449000000996",
    "quantity": 50,
    "price": 1.50
  }
]
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Search query is required"
}
```

**Example:**
```bash
curl "http://localhost:5000/inventory/search?q=Coca"
```

---

### External API Integration Endpoints

#### 7. GET /products/lookup
**Lookup product information from OpenFoodFacts API**

**Request:**
```bash
GET /products/lookup?barcode=5449000000996
# OR
GET /products/lookup?name=Coca Cola
```

**Query Parameters:**
- `barcode` (optional) - Product barcode
- `name` (optional) - Product name

**Note:** At least one parameter is required.

**Response (200 OK):**
```json
{
  "name": "Coca-Cola",
  "barcode": "5449000000996",
  "brand": "Coca-Cola",
  "category": "Beverages",
  "description": "Carbonated water, sugar, caffeine",
  "image_url": "https://example.com/image.jpg",
  "nutrition_info": {
    "energy_kcal_100g": 42,
    "sugars_100g": 10.6
  },
  "quality_scores": {
    "nutriscore_grade": "e",
    "ecoscore_grade": "c"
  }
}
```

**Error Responses:**
- **400 Bad Request**: Missing parameters
- **404 Not Found**: Product not found in OpenFoodFacts

**Example:**
```bash
curl "http://localhost:5000/products/lookup?barcode=5449000000996"
```

---

#### 8. POST /products/lookup-and-add
**Lookup product from OpenFoodFacts and add to inventory**

**Request:**
```bash
POST /products/lookup-and-add
Content-Type: application/json
```

**Request Body:**
```json
{
  "barcode": "5449000000996",
  "quantity": 50,
  "price": 1.50
}
```

**OR:**
```json
{
  "name": "Coca Cola",
  "quantity": 50,
  "price": 1.50
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "name": "Coca-Cola",
  "barcode": "5449000000996",
  "quantity": 50,
  "price": 1.50,
  "category": "Beverages",
  "brand": "Coca-Cola",
  "description": "Carbonated water, sugar, caffeine",
  "image_url": "https://example.com/image.jpg",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

**Error Responses:**
- **400 Bad Request**: Missing parameters or duplicate barcode
- **404 Not Found**: Product not found in OpenFoodFacts

**Example:**
```bash
curl -X POST http://localhost:5000/products/lookup-and-add \
  -H "Content-Type: application/json" \
  -d '{
    "barcode": "5449000000996",
    "quantity": 50,
    "price": 1.50
  }'
```

---

#### 9. POST /inventory/<id>/enhance
**Enhance existing item with OpenFoodFacts data**

**Request:**
```bash
POST /inventory/1/enhance
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "Coca-Cola",
  "barcode": "5449000000996",
  "quantity": 50,
  "price": 1.50,
  "category": "Beverages",
  "brand": "Coca-Cola",
  "description": "Carbonated water, sugar, caffeine",
  "nutrition_info": {
    "energy_kcal_100g": 42
  },
  "quality_scores": {
    "nutriscore_grade": "e"
  }
}
```

**Example:**
```bash
curl -X POST http://localhost:5000/inventory/1/enhance
```

---

## 💻 CLI Usage

The CLI provides a user-friendly interface to interact with the API. All commands include comprehensive error handling and input validation.

### Basic Commands

#### List All Items
```bash
python cli.py list
```

**Output:**
```
================================================================================
ID    Name                           Quantity   Price      Barcode        
================================================================================
1     Coca Cola                     50         $1.50      5449000000996  
2     Organic Milk                  100        $3.99      1234567890123  
================================================================================
Total items: 2
```

---

#### Get Item Details
```bash
python cli.py get <id>
```

**Example:**
```bash
python cli.py get 1
```

**Output:**
```
============================================================
Item ID: 1
Name: Coca Cola
Barcode: 5449000000996
Quantity: 50
Price: $1.50
Brand: Coca-Cola
Category: Beverages
Description: Carbonated soft drink
============================================================
```

---

#### Create New Item
```bash
python cli.py create "<name>" [options]
```

**Options:**
- `--barcode <barcode>` - Product barcode
- `--quantity <quantity>` - Stock quantity
- `--price <price>` - Product price
- `--category <category>` - Product category
- `--description <description>` - Product description
- `--brand <brand>` - Product brand
- `--image-url <url>` - Product image URL

**Examples:**
```bash
# Basic item
python cli.py create "Coca Cola" --quantity 50 --price 1.50

# Complete item
python cli.py create "Organic Milk" \
  --barcode "1234567890123" \
  --quantity 100 \
  --price 3.99 \
  --category "Dairy" \
  --brand "Organic Farms" \
  --description "Fresh organic whole milk"
```

---

#### Update Item
```bash
python cli.py update <id> [options]
```

**Examples:**
```bash
# Update stock level
python cli.py update 1 --quantity 100

# Update price
python cli.py update 1 --price 1.75

# Update multiple fields
python cli.py update 1 --quantity 100 --price 1.75 --category "Beverages"
```

---

#### Delete Item
```bash
python cli.py delete <id>
```

**Example:**
```bash
python cli.py delete 1
```

**Confirmation Prompt:**
```
⚠️  You are about to delete:
   Name: Coca Cola
   ID: 1
   Barcode: 5449000000996

   This action cannot be undone!
   Are you sure? (yes/no):
```

---

#### Search Items
```bash
python cli.py search "<query>"
```

**Example:**
```bash
python cli.py search "Coca"
```

**Output:**
```
🔍 Found 1 item(s) matching 'Coca':

============================================================
Item ID: 1
Name: Coca Cola
...
============================================================
```

---

### OpenFoodFacts Integration Commands

#### Lookup Product
```bash
python cli.py lookup --barcode "<barcode>"
# OR
python cli.py lookup --name "<name>"
```

**Examples:**
```bash
# Lookup by barcode
python cli.py lookup --barcode "5449000000996"

# Lookup by name
python cli.py lookup --name "Coca Cola"
```

**Output:**
```
🔍 Searching OpenFoodFacts API...

✅ Product found in OpenFoodFacts:

============================================================
Name: Coca-Cola
Barcode: 5449000000996
Brand: Coca-Cola
Category: Beverages
Description: Carbonated water, sugar, caffeine

--- Nutrition Information (per 100g) ---
  Energy: 42 kcal
  Sugars: 10.6g

--- Quality Scores ---
  Nutri-Score: E
  Eco-Score: C
============================================================
```

---

#### Lookup and Add to Inventory
```bash
python cli.py lookup-and-add [options]
```

**Options:**
- `--barcode <barcode>` OR `--name <name>` (required)
- `--quantity <quantity>` (default: 0)
- `--price <price>` (default: 0.0)

**Examples:**
```bash
# Add by barcode
python cli.py lookup-and-add --barcode "5449000000996" --quantity 50 --price 1.50

# Add by name
python cli.py lookup-and-add --name "Coca Cola" --quantity 50 --price 1.50
```

---

#### Enhance Existing Item
```bash
python cli.py enhance <id>
```

**Example:**
```bash
python cli.py enhance 1
```

This command:
1. Uses the item's barcode or name to lookup in OpenFoodFacts
2. Merges additional details (nutrition, quality scores, etc.)
3. Preserves existing quantity and price
4. Updates the item with enhanced information

---

### Help Command

```bash
python cli.py help
```

Displays comprehensive help with all commands and examples.

---

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest test_api_endpoints.py

# Run with coverage report
pytest --cov=app --cov=api_client --cov=cli --cov-report=html
```

### Test Coverage

The test suite includes:
- **API Endpoint Tests**: All CRUD operations
- **CLI Command Tests**: All commands with validation
- **External API Tests**: OpenFoodFacts integration with mocking
- **Error Handling Tests**: All error scenarios

See [TESTING_GUIDE.md](TESTING_GUIDE.md) for detailed testing documentation.

---

## 📝 Code Comments and Maintainability

### Code Structure

The codebase follows these maintainability principles:

1. **Clear Function Documentation**: All functions include docstrings explaining purpose, parameters, and return values
2. **Type Hints**: Type annotations for better IDE support and code clarity
3. **Modular Design**: Separation of concerns (API, CLI, external API)
4. **Error Handling**: Comprehensive error handling with helpful messages
5. **Input Validation**: All inputs are validated before processing

### Code Comments

#### Example from `app.py`:
```python
def find_item_by_id(item_id: int) -> Optional[Dict]:
    """
    Find item by ID in storage array
    
    Args:
        item_id: The ID of the item to find
        
    Returns:
        Dictionary containing item data if found, None otherwise
    """
    for item in inventory_storage:
        if item.get('id') == item_id:
            return item
    return None
```

#### Example from `cli.py`:
```python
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
```

### Best Practices for Maintenance

1. **Keep Functions Small**: Each function has a single responsibility
2. **Use Descriptive Names**: Function and variable names clearly indicate purpose
3. **Document Complex Logic**: Comments explain why, not what
4. **Consistent Formatting**: Follow PEP 8 style guide
5. **Error Messages**: Clear, actionable error messages

---

## 🔧 Troubleshooting

### Common Issues

#### Server Won't Start
**Problem:** Port 5000 already in use

**Solution:**
```bash
# Find process using port 5000
# Windows:
netstat -ano | findstr :5000

# macOS/Linux:
lsof -i :5000

# Kill the process or change port in app.py
```

#### Connection Error in CLI
**Problem:** `Could not connect to API at http://localhost:5000`

**Solution:**
1. Ensure Flask server is running: `python app.py`
2. Check server is accessible: `curl http://localhost:5000/inventory`
3. Verify firewall settings

#### Import Errors
**Problem:** `ModuleNotFoundError`

**Solution:**
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
```

#### Test Failures
**Problem:** Tests failing unexpectedly

**Solution:**
1. Clear test storage: Tests use isolated storage
2. Check server is not running during tests
3. Run tests with verbose output: `pytest -v`

---

## 🤝 Contributing

### Development Setup

1. Fork the repository
2. Create a feature branch
3. Make changes with clear commit messages
4. Add tests for new features
5. Ensure all tests pass
6. Submit a pull request

### Code Style

- Follow PEP 8 style guide
- Use type hints
- Add docstrings to all functions
- Write tests for new features
- Update documentation as needed

---

## 📚 Additional Documentation

- [CLI_USER_GUIDE.md](CLI_USER_GUIDE.md) - Detailed CLI documentation
- [TESTING_GUIDE.md](TESTING_GUIDE.md) - Testing documentation
- [OPENFOODFACTS_INTEGRATION.md](OPENFOODFACTS_INTEGRATION.md) - OpenFoodFacts API integration guide
- [ROUTE_DOCUMENTATION.md](ROUTE_DOCUMENTATION.md) - Complete API route documentation

---

## 📄 License

This project is created for educational purposes.

---

## 👤 Author

Developed for a small retail company's inventory management needs.

---

## 🙏 Acknowledgments

- [OpenFoodFacts](https://world.openfoodfacts.org/) for providing the product database API
- Flask community for excellent documentation
- pytest team for the testing framework

---

**Last Updated:** 2024
