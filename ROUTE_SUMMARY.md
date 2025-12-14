# Route Summary - Quick Reference

## Route Input/Output Summary

### Inventory Routes

| Route | Method | Required Input | Optional Input | Success Output | Error Output |
|-------|--------|----------------|----------------|-----------------|---------------|
| `/api/inventory` | GET | None | None | Array of items (200) | 500: Server error |
| `/api/inventory/<id>` | GET | `item_id` (URL) | None | Single item object (200) | 404: Not found |
| `/api/inventory` | POST | `name` (body) | barcode, quantity, price, category, description, brand, image_url | Created item (201) | 400: Missing name or duplicate barcode |
| `/api/inventory/<id>` | PUT | `item_id` (URL) | Any item fields (body) | Updated item (200) | 400: No data or duplicate barcode<br>404: Not found |
| `/api/inventory/<id>` | DELETE | `item_id` (URL) | None | Success message (200) | 404: Not found |
| `/api/inventory/search` | GET | `q` (query param) | None | Array of matching items (200) | 400: Missing query |

### External API Routes

| Route | Method | Required Input | Optional Input | Success Output | Error Output |
|-------|--------|----------------|----------------|-----------------|---------------|
| `/api/products/lookup` | GET | `barcode` OR `name` (query) | None | Product data (200) | 400: Missing params<br>404: Not found |
| `/api/products/lookup-and-add` | POST | `barcode` OR `name` (body) | quantity, price | Created item (201) | 400: Missing params or duplicate<br>404: Not found |

---

## Data Changes Summary

### Read-Only Operations (No Data Changes)
- `GET /api/inventory` - Retrieves all items
- `GET /api/inventory/<id>` - Retrieves single item
- `GET /api/inventory/search` - Searches items
- `GET /api/products/lookup` - Fetches external data only

### Create Operations (Adds New Data)
- `POST /api/inventory` - Creates new inventory item
  - Generates: `id`, `created_at`, `updated_at`
  - Sets defaults: `quantity=0`, `price=0.0` if not provided
  
- `POST /api/products/lookup-and-add` - Creates new item from external API
  - Fetches data from OpenFoodFacts
  - Merges with provided `quantity` and `price`
  - Generates: `id`, `created_at`, `updated_at`
  - Populates: name, barcode, brand, category, description, image_url from API

### Update Operations (Modifies Existing Data)
- `PUT /api/inventory/<id>` - Updates existing item
  - Only updates provided fields
  - Auto-updates `updated_at` timestamp
  - Validates barcode uniqueness if changed

### Delete Operations (Removes Data)
- `DELETE /api/inventory/<id>` - Permanently removes item
  - Cannot be undone

---

## CLI Command to Route Mapping

| CLI Command | Route Called | HTTP Method | When Triggered |
|-------------|--------------|-------------|----------------|
| `python cli.py list` | `/api/inventory` | GET | User wants to see all inventory items |
| `python cli.py get <id>` | `/api/inventory/<id>` | GET | User wants details of specific item |
| `python cli.py create "Name" [options]` | `/api/inventory` | POST | User wants to add new item manually |
| `python cli.py update <id> [options]` | `/api/inventory/<id>` | PUT | User wants to modify existing item |
| `python cli.py delete <id>` | `/api/inventory/<id>` | DELETE | User wants to remove item from inventory |
| `python cli.py search <query>` | `/api/inventory/search?q=<query>` | GET | User wants to find items by name/barcode |
| `python cli.py lookup --barcode <code>` | `/api/products/lookup?barcode=<code>` | GET | User wants to check product info from OpenFoodFacts |
| `python cli.py lookup --name <name>` | `/api/products/lookup?name=<name>` | GET | User wants to search OpenFoodFacts by name |
| `python cli.py lookup-and-add [options]` | `/api/products/lookup-and-add` | POST | User wants to add product from OpenFoodFacts to inventory |

---

## Data Flow Examples

### Example 1: Creating Item Manually
```
CLI: python cli.py create "Coca Cola" --barcode "5449000000996" --quantity 50 --price 1.50
  ↓
POST /api/inventory
  ↓
Request Body: {"name": "Coca Cola", "barcode": "5449000000996", "quantity": 50, "price": 1.50}
  ↓
Database: Creates new record with auto-generated ID and timestamps
  ↓
Response: Returns created item with ID
```

### Example 2: Lookup and Add from OpenFoodFacts
```
CLI: python cli.py lookup-and-add --barcode "5449000000996" --quantity 50 --price 1.50
  ↓
POST /api/products/lookup-and-add
  ↓
Request Body: {"barcode": "5449000000996", "quantity": 50, "price": 1.50}
  ↓
External API: Fetches product data from OpenFoodFacts
  ↓
Database: Creates new record with merged data (API data + quantity/price)
  ↓
Response: Returns created item with all details
```

### Example 3: Updating Item
```
CLI: python cli.py update 1 --quantity 100 --price 1.75
  ↓
PUT /api/inventory/1
  ↓
Request Body: {"quantity": 100, "price": 1.75}
  ↓
Database: Updates only quantity and price fields, updates timestamp
  ↓
Response: Returns updated item
```

---

## Field Mapping: OpenFoodFacts → Inventory

When data comes from OpenFoodFacts API, it's mapped as follows:

| OpenFoodFacts Field | Inventory Field | Notes |
|---------------------|-----------------|-------|
| `product_name` / `product_name_en` | `name` | Uses first available name field |
| `code` | `barcode` | Product barcode |
| `brands` (first) | `brand` | Takes first brand from comma-separated list |
| `categories` (first) | `category` | Takes first category |
| `ingredients_text` | `description` | Limited to 500 characters |
| `image_url` / `image_front_url` | `image_url` | Uses first available image URL |
| N/A | `quantity` | Provided by user (default: 0) |
| N/A | `price` | Provided by user (default: 0.0) |

