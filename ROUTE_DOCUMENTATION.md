# API Route Documentation

## Overview
This document details all API routes, their inputs, outputs, data changes, and CLI triggers.

---

## Inventory Management Routes

### 1. GET /api/inventory
**Purpose:** Retrieve all inventory items

**Route Inputs:**
- None (no query parameters or request body)

**Route Output:**
- **Success (200):** Array of inventory item objects
  ```json
  [
    {
      "id": 1,
      "name": "Product Name",
      "barcode": "1234567890123",
      "quantity": 50,
      "price": 9.99,
      "category": "Electronics",
      "description": "Product description",
      "brand": "Brand Name",
      "image_url": "https://example.com/image.jpg",
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00"
    }
  ]
  ```
- **Error (500):** `{"error": "Internal server error"}`

**Data Changes:**
- **No changes** - Read-only operation

**CLI Trigger:**
- Command: `python cli.py list`
- Method: Calls `list_items()` which makes GET request to `/api/inventory`

---

### 2. GET /api/inventory/<item_id>
**Purpose:** Retrieve a specific inventory item by ID

**Route Inputs:**
- **URL Parameter:** `item_id` (integer) - The ID of the item to retrieve

**Route Output:**
- **Success (200):** Single inventory item object
  ```json
  {
    "id": 1,
    "name": "Product Name",
    "barcode": "1234567890123",
    "quantity": 50,
    "price": 9.99,
    "category": "Electronics",
    "description": "Product description",
    "brand": "Brand Name",
    "image_url": "https://example.com/image.jpg",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
  ```
- **Error (404):** `{"error": "Resource not found"}`

**Data Changes:**
- **No changes** - Read-only operation

**CLI Trigger:**
- Command: `python cli.py get <id>`
- Method: Calls `get_item(item_id)` which makes GET request to `/api/inventory/<item_id>`

---

### 3. POST /api/inventory
**Purpose:** Create a new inventory item

**Route Inputs:**
- **Request Body (JSON):**
  - `name` (string, **required**) - Product name
  - `barcode` (string, optional) - Product barcode (must be unique)
  - `quantity` (integer, optional, default: 0) - Stock quantity
  - `price` (float, optional, default: 0.0) - Product price
  - `category` (string, optional) - Product category
  - `description` (string, optional) - Product description
  - `brand` (string, optional) - Product brand
  - `image_url` (string, optional) - Product image URL

**Route Output:**
- **Success (201):** Created inventory item object with auto-generated ID and timestamps
  ```json
  {
    "id": 1,
    "name": "New Product",
    "barcode": "1234567890123",
    "quantity": 50,
    "price": 9.99,
    "category": "Electronics",
    "description": "Product description",
    "brand": "Brand Name",
    "image_url": "https://example.com/image.jpg",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
  ```
- **Error (400):** 
  - `{"error": "Name is required"}` - If name is missing
  - `{"error": "Barcode already exists"}` - If barcode already exists

**Data Changes:**
- **Creates new record** in inventory database
- Auto-generates: `id` (primary key), `created_at`, `updated_at` timestamps
- Sets default values: `quantity = 0`, `price = 0.0` if not provided

**CLI Trigger:**
- Command: `python cli.py create "Product Name" [options]`
- Options: `--barcode`, `--quantity`, `--price`, `--category`, `--description`, `--brand`, `--image-url`
- Method: Calls `create_item(name, **kwargs)` which makes POST request to `/api/inventory`

---

### 4. PUT /api/inventory/<item_id>
**Purpose:** Update an existing inventory item

**Route Inputs:**
- **URL Parameter:** `item_id` (integer) - The ID of the item to update
- **Request Body (JSON):** Any combination of updatable fields:
  - `name` (string, optional)
  - `barcode` (string, optional, must be unique if changed)
  - `quantity` (integer, optional)
  - `price` (float, optional)
  - `category` (string, optional)
  - `description` (string, optional)
  - `brand` (string, optional)
  - `image_url` (string, optional)

**Route Output:**
- **Success (200):** Updated inventory item object
  ```json
  {
    "id": 1,
    "name": "Updated Product Name",
    "barcode": "1234567890123",
    "quantity": 100,
    "price": 19.99,
    "category": "Updated Category",
    "description": "Updated description",
    "brand": "Updated Brand",
    "image_url": "https://example.com/new-image.jpg",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-02T00:00:00"
  }
  ```
- **Error (400):** 
  - `{"error": "No data provided"}` - If request body is empty
  - `{"error": "Barcode already exists"}` - If new barcode conflicts with existing item
- **Error (404):** `{"error": "Resource not found"}` - If item ID doesn't exist

**Data Changes:**
- **Updates existing record** in inventory database
- Only updates fields provided in request body
- Automatically updates `updated_at` timestamp
- Validates barcode uniqueness if barcode is being changed

**CLI Trigger:**
- Command: `python cli.py update <id> [options]`
- Options: Any field name with `--` prefix (e.g., `--quantity 100`, `--price 19.99`)
- Method: Calls `update_item(item_id, **kwargs)` which makes PUT request to `/api/inventory/<item_id>`

---

### 5. DELETE /api/inventory/<item_id>
**Purpose:** Delete an inventory item

**Route Inputs:**
- **URL Parameter:** `item_id` (integer) - The ID of the item to delete

**Route Output:**
- **Success (200):** `{"message": "Item deleted successfully"}`
- **Error (404):** `{"error": "Resource not found"}` - If item ID doesn't exist

**Data Changes:**
- **Permanently removes record** from inventory database
- Cannot be undone

**CLI Trigger:**
- Command: `python cli.py delete <id>`
- Method: Calls `delete_item(item_id)` which makes DELETE request to `/api/inventory/<item_id>`

---

### 6. GET /api/inventory/search
**Purpose:** Search inventory items by name or barcode

**Route Inputs:**
- **Query Parameter:** `q` (string, **required**) - Search query string

**Route Output:**
- **Success (200):** Array of matching inventory item objects
  ```json
  [
    {
      "id": 1,
      "name": "Matching Product",
      "barcode": "1234567890123",
      "quantity": 50,
      "price": 9.99,
      "category": "Electronics",
      "description": "Product description",
      "brand": "Brand Name",
      "image_url": "https://example.com/image.jpg",
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00"
    }
  ]
  ```
- **Error (400):** `{"error": "Search query is required"}` - If query parameter is missing

**Data Changes:**
- **No changes** - Read-only operation
- Searches both `name` and `barcode` fields using case-insensitive partial matching

**CLI Trigger:**
- Command: `python cli.py search <query>`
- Method: Calls `search_items(query)` which makes GET request to `/api/inventory/search?q=<query>`

---

## External API Integration Routes

### 7. GET /api/products/lookup
**Purpose:** Lookup product information from OpenFoodFacts API

**Route Inputs:**
- **Query Parameters (one required):**
  - `barcode` (string, optional) - Product barcode to lookup
  - `name` (string, optional) - Product name to search for
  - Note: At least one of `barcode` or `name` must be provided

**Route Output:**
- **Success (200):** Product data from OpenFoodFacts (normalized format)
  ```json
  {
    "name": "Coca-Cola",
    "barcode": "5449000000996",
    "brand": "Coca-Cola",
    "category": "Beverages",
    "description": "Carbonated water, sugar, caffeine",
    "image_url": "https://example.com/image.jpg",
    "price": null,
    "quantity": null
  }
  ```
- **Error (400):** `{"error": "Either barcode or name parameter is required"}`
- **Error (404):** `{"error": "Product not found"}` - If product not found in OpenFoodFacts

**Data Changes:**
- **No changes to inventory database** - Read-only external API lookup
- Fetches data from OpenFoodFacts API and returns normalized format

**CLI Trigger:**
- Command: `python cli.py lookup --barcode <barcode>` or `python cli.py lookup --name <name>`
- Method: Calls `lookup_product(barcode=barcode, name=name)` which makes GET request to `/api/products/lookup`

---

### 8. POST /api/products/lookup-and-add
**Purpose:** Lookup product from OpenFoodFacts and automatically add to inventory

**Route Inputs:**
- **Request Body (JSON):**
  - `barcode` (string, optional) - Product barcode to lookup
  - `name` (string, optional) - Product name to search for
  - `quantity` (integer, optional, default: 0) - Initial stock quantity
  - `price` (float, optional, default: 0.0) - Product price
  - Note: At least one of `barcode` or `name` must be provided

**Route Output:**
- **Success (201):** Created inventory item object with data from OpenFoodFacts
  ```json
  {
    "id": 1,
    "name": "Coca-Cola",
    "barcode": "5449000000996",
    "quantity": 50,
    "price": 1.50,
    "category": "Beverages",
    "description": "Carbonated water, sugar, caffeine",
    "brand": "Coca-Cola",
    "image_url": "https://example.com/image.jpg",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
  ```
- **Error (400):** 
  - `{"error": "Either barcode or name is required"}`
  - `{"error": "Product already exists in inventory", "item": {...}}` - If product with same barcode already exists
- **Error (404):** `{"error": "Product not found in OpenFoodFacts"}` - If product not found

**Data Changes:**
- **Creates new record** in inventory database
- Fetches product data from OpenFoodFacts API
- Merges OpenFoodFacts data with provided `quantity` and `price`
- Auto-generates: `id`, `created_at`, `updated_at` timestamps
- Populates: `name`, `barcode`, `brand`, `category`, `description`, `image_url` from OpenFoodFacts

**CLI Trigger:**
- Command: `python cli.py lookup-and-add --barcode <barcode> [--quantity <qty>] [--price <price>]`
- Or: `python cli.py lookup-and-add --name <name> [--quantity <qty>] [--price <price>]`
- Method: Calls `lookup_and_add(barcode=barcode, name=name, quantity=quantity, price=price)` which makes POST request to `/api/products/lookup-and-add`

---

## Error Handling Routes

### 9. Error Handler: 404
**Purpose:** Handle resource not found errors

**Route Inputs:**
- Automatically triggered when route doesn't exist or resource not found

**Route Output:**
- **Error (404):** `{"error": "Resource not found"}`

**Data Changes:**
- **No changes**

**CLI Trigger:**
- Automatically handled by Flask when accessing non-existent routes

---

### 10. Error Handler: 500
**Purpose:** Handle internal server errors

**Route Inputs:**
- Automatically triggered on server errors

**Route Output:**
- **Error (500):** `{"error": "Internal server error"}`

**Data Changes:**
- **Rolls back database transaction** to prevent partial data corruption

**CLI Trigger:**
- Automatically handled by Flask when server errors occur

---

## Summary Table

| Route | Method | Input | Output | Data Change | CLI Command |
|-------|--------|-------|--------|-------------|-------------|
| `/api/inventory` | GET | None | Array of items | None | `list` |
| `/api/inventory/<id>` | GET | item_id | Single item | None | `get <id>` |
| `/api/inventory` | POST | JSON body | Created item | **Creates** | `create` |
| `/api/inventory/<id>` | PUT | item_id + JSON body | Updated item | **Updates** | `update <id>` |
| `/api/inventory/<id>` | DELETE | item_id | Success message | **Deletes** | `delete <id>` |
| `/api/inventory/search` | GET | q (query param) | Array of items | None | `search <query>` |
| `/api/products/lookup` | GET | barcode/name (query) | Product data | None | `lookup` |
| `/api/products/lookup-and-add` | POST | JSON body | Created item | **Creates** | `lookup-and-add` |

