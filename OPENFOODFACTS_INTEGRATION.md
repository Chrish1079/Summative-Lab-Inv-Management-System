# OpenFoodFacts API Integration

## Overview
The inventory management system integrates with the OpenFoodFacts API to fetch comprehensive product details and enhance inventory items with additional information.

## Features

### 1. Product Lookup
Query the OpenFoodFacts API using either:
- **Barcode** (EAN-13, UPC, etc.)
- **Product Name** (searches and returns best match)

### 2. Enhanced Product Data
The integration extracts and stores the following information from OpenFoodFacts:

#### Basic Information
- Product name (with fallbacks for different languages)
- Barcode
- Brand
- Category
- Description (from ingredients or generic name)
- Image URL

#### Enhanced Details
- **Nutrition Information** (per 100g):
  - Energy (kcal)
  - Proteins
  - Carbohydrates
  - Sugars
  - Fat
  - Saturated Fat
  - Fiber
  - Sodium

- **Quality Scores**:
  - Nutri-Score (nutritional quality grade A-E)
  - Eco-Score (environmental impact grade A-E)

- **Additional Information**:
  - Generic name
  - Packaging information
  - Origin/Country
  - Labels/Certifications (organic, fair trade, etc.)
  - Allergens
  - Traces (potential allergen contamination)
  - Ingredients count
  - Additives
  - Stores where product is available
  - Countries where product is sold

## API Endpoints

### 1. GET /products/lookup
Lookup product information from OpenFoodFacts without adding to inventory.

**Query Parameters:**
- `barcode` (optional): Product barcode
- `name` (optional): Product name to search

**Example:**
```bash
curl "http://localhost:5000/products/lookup?barcode=5449000000996"
curl "http://localhost:5000/products/lookup?name=Coca%20Cola"
```

**Response:**
```json
{
  "name": "Coca-Cola",
  "barcode": "5449000000996",
  "brand": "Coca-Cola",
  "category": "Beverages",
  "description": "Carbonated water, sugar, caramel color...",
  "image_url": "https://...",
  "nutrition_info": {
    "energy_kcal_100g": 42,
    "sugars_100g": 10.6,
    "sodium_100g": 0.01
  },
  "quality_scores": {
    "nutriscore_grade": "e",
    "ecoscore_grade": "c"
  },
  "packaging": "Plastic bottle",
  "origin": "United States",
  "labels": ["Organic", "Fair Trade"],
  "allergens": null,
  "ingredients_count": 6
}
```

### 2. POST /products/lookup-and-add
Lookup product from OpenFoodFacts and add it to inventory.

**Request Body:**
```json
{
  "barcode": "5449000000996",
  "quantity": 50,
  "price": 1.50
}
```
OR
```json
{
  "name": "Coca Cola",
  "quantity": 50,
  "price": 1.50
}
```

**Response:**
Returns the created inventory item with all OpenFoodFacts data merged.

### 3. POST /inventory/<id>/enhance
Enhance an existing inventory item with additional details from OpenFoodFacts.

**Example:**
```bash
curl -X POST http://localhost:5000/inventory/1/enhance
```

**How it works:**
1. Uses the item's barcode (if available) to lookup in OpenFoodFacts
2. If barcode not available, uses the item's name to search
3. Merges additional details into the existing item
4. Preserves existing quantity and price
5. Updates the `updated_at` timestamp

**Response:**
Returns the enhanced inventory item with all additional OpenFoodFacts data.

## CLI Commands

### Lookup Product
```bash
python cli.py lookup --barcode "5449000000996"
python cli.py lookup --name "Coca Cola"
```

### Lookup and Add to Inventory
```bash
python cli.py lookup-and-add --barcode "5449000000996" --quantity 50 --price 1.50
python cli.py lookup-and-add --name "Coca Cola" --quantity 50 --price 1.50
```

### Enhance Existing Item
```bash
python cli.py enhance 1
```

This command will:
- Find item with ID 1
- Lookup additional details from OpenFoodFacts
- Merge the data into the existing item
- Display the enhanced item with all new information

## Implementation Details

### OpenFoodFactsClient Class

The `OpenFoodFactsClient` class handles all interactions with the OpenFoodFacts API:

```python
client = OpenFoodFactsClient()

# Fetch by barcode
product = client.get_product_by_barcode("5449000000996")

# Search by name
product = client.search_product_by_name("Coca Cola")
```

### Data Parsing

The `_parse_product_data()` method:
- Handles multiple language variants of product names
- Extracts comprehensive nutritional information
- Parses quality scores
- Extracts labels, allergens, and other metadata
- Normalizes data format for consistent storage

### Error Handling

- Network errors are caught and return `None`
- Missing products return 404 status
- Invalid requests return 400 status
- All errors include descriptive messages

## Example Workflow

1. **Create a basic item:**
   ```bash
   python cli.py create "Coca Cola" --barcode "5449000000996" --quantity 50 --price 1.50
   ```

2. **Enhance with OpenFoodFacts data:**
   ```bash
   python cli.py enhance 1
   ```

3. **View enhanced item:**
   ```bash
   python cli.py get 1
   ```

The item will now display:
- Basic inventory information (quantity, price)
- Enhanced product details (brand, category, description)
- Nutrition information
- Quality scores
- Labels and certifications
- Allergen information
- And more!

## Benefits

1. **Rich Product Data**: Automatically populate inventory with comprehensive product information
2. **Nutritional Information**: Access detailed nutrition facts for health-conscious customers
3. **Quality Scores**: Display Nutri-Score and Eco-Score for informed purchasing decisions
4. **Allergen Information**: Important safety information for customers with allergies
5. **Labels/Certifications**: Display organic, fair trade, and other certifications
6. **Time Saving**: No need to manually enter all product details

## Notes

- OpenFoodFacts API is free and open-source
- Data is community-contributed and may vary in completeness
- Some products may not be available in the database
- The API has rate limits; be respectful with requests
- Product images are hosted by OpenFoodFacts
- Nutritional data is per 100g/ml for consistency

