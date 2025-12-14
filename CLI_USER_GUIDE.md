# CLI Tool User Guide

## Overview
The CLI (Command-Line Interface) tool provides a user-friendly way to interact with the Inventory Management System API. It includes comprehensive error handling, input validation, and helpful error messages.

## Features

✅ **Add new inventory items** - Create items with validation  
✅ **View inventory details** - List all items or view specific item details  
✅ **Update item prices or stock levels** - Modify existing items  
✅ **Delete products** - Remove items with confirmation  
✅ **Find item on API** - Search OpenFoodFacts database  
✅ **Error handling** - Comprehensive validation and error messages  

## Getting Started

### Prerequisites
1. Ensure the Flask server is running:
   ```bash
   python app.py
   ```

2. The server should be accessible at `http://localhost:5000`

### Basic Usage

```bash
python cli.py <command> [arguments]
```

## Commands

### 1. List All Items
View all inventory items in a formatted table.

```bash
python cli.py list
```

**Output:**
- Table showing ID, Name, Quantity, Price, and Barcode
- Total item count
- Empty message if no items exist

**Error Handling:**
- Connection errors show server status message
- Network timeouts are handled gracefully

---

### 2. View Item Details
Get detailed information about a specific item.

```bash
python cli.py get <id>
```

**Example:**
```bash
python cli.py get 1
```

**Validation:**
- ✅ ID must be a positive integer
- ❌ Shows error for invalid IDs

**Output:**
- Complete item details including:
  - Basic information (name, barcode, quantity, price)
  - Enhanced details (if available):
    - Nutrition information
    - Quality scores
    - Labels/certifications
    - Allergens
    - Packaging information

---

### 3. Add New Inventory Item
Create a new item with comprehensive validation.

```bash
python cli.py create <name> [options]
```

**Required:**
- `name` - Product name (cannot be empty)

**Optional Options:**
- `--barcode <barcode>` - Product barcode (digits only)
- `--quantity <quantity>` - Stock quantity (integer, >= 0)
- `--price <price>` - Item price (number, >= 0)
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

**Validation:**
- ✅ Name cannot be empty
- ✅ Quantity must be non-negative integer
- ✅ Price must be non-negative number (rounded to 2 decimals)
- ⚠️ Barcode should contain only digits (warning if invalid)
- ❌ Clear error messages for invalid inputs

**Error Messages:**
- "Item name is required and cannot be empty"
- "Quantity must be a valid integer"
- "Price must be a valid number"
- "Quantity cannot be negative"
- "Price cannot be negative"

---

### 4. Update Item (Price, Stock, etc.)
Modify existing inventory items.

```bash
python cli.py update <id> [options]
```

**Required:**
- `id` - Item ID (positive integer)

**Options:** Same as create command

**Examples:**
```bash
# Update stock level
python cli.py update 1 --quantity 100

# Update price
python cli.py update 1 --price 19.99

# Update multiple fields
python cli.py update 1 --quantity 100 --price 19.99 --category "Electronics"
```

**Validation:**
- ✅ ID must be positive integer
- ✅ At least one field must be provided
- ✅ Same validation as create for each field
- ❌ Shows error if no fields provided

**Error Handling:**
- "Item ID must be a positive integer"
- "No fields to update. Provide at least one field."
- API errors show helpful suggestions

---

### 5. Delete Product
Remove an item from inventory with confirmation.

```bash
python cli.py delete <id>
```

**Example:**
```bash
python cli.py delete 1
```

**Features:**
- ✅ Shows item details before deletion
- ✅ Requires confirmation (yes/no)
- ✅ Cannot be undone warning
- ✅ Validation of item ID

**Confirmation Prompt:**
```
⚠️  You are about to delete:
   Name: Coca Cola
   ID: 1
   Barcode: 5449000000996

   This action cannot be undone!
   Are you sure? (yes/no):
```

**Validation:**
- ✅ ID must be positive integer
- ✅ Item must exist
- ❌ Shows error if item not found

---

### 6. Search Items
Find items by name or barcode.

```bash
python cli.py search <query>
```

**Example:**
```bash
python cli.py search "Coca"
python cli.py search "544900"
```

**Features:**
- ✅ Case-insensitive search
- ✅ Searches both name and barcode
- ✅ Shows count of results
- ✅ Empty result message with tips

**Validation:**
- ✅ Query cannot be empty
- ❌ Shows error for empty queries

**Output:**
- List of matching items with full details
- "No items found" message with suggestions

---

### 7. Find Item on OpenFoodFacts API
Search the OpenFoodFacts database for product information.

```bash
python cli.py lookup [--barcode <code>|--name <name>]
```

**Options:**
- `--barcode <barcode>` - Search by barcode
- `--name <name>` - Search by product name

**Examples:**
```bash
# Search by barcode
python cli.py lookup --barcode "5449000000996"

# Search by name
python cli.py lookup --name "Coca Cola"
```

**Features:**
- ✅ Shows comprehensive product details
- ✅ Displays nutrition information
- ✅ Shows quality scores (Nutri-Score, Eco-Score)
- ✅ Lists labels and certifications

**Validation:**
- ✅ Either barcode or name required
- ⚠️ Barcode format warning
- ✅ Name cannot be empty

**Error Handling:**
- Connection errors
- Product not found (404) with helpful tips
- API failures with suggestions

---

### 8. Lookup and Add to Inventory
Find product in OpenFoodFacts and add directly to inventory.

```bash
python cli.py lookup-and-add [options]
```

**Required:**
- `--barcode <barcode>` OR `--name <name>`

**Optional:**
- `--quantity <quantity>` - Initial stock (default: 0)
- `--price <price>` - Item price (default: 0.0)

**Examples:**
```bash
# Add by barcode
python cli.py lookup-and-add --barcode "5449000000996" --quantity 50 --price 1.50

# Add by name
python cli.py lookup-and-add --name "Coca Cola" --quantity 50 --price 1.50
```

**Features:**
- ✅ Automatically fetches product details
- ✅ Merges with provided quantity and price
- ✅ Shows error if product already exists
- ✅ Comprehensive validation

**Validation:**
- ✅ Either barcode or name required
- ✅ Quantity must be non-negative integer
- ✅ Price must be non-negative number
- ❌ Shows error if product already in inventory

---

### 9. Enhance Existing Item
Add OpenFoodFacts data to an existing inventory item.

```bash
python cli.py enhance <id>
```

**Example:**
```bash
python cli.py enhance 1
```

**Features:**
- ✅ Preserves existing quantity and price
- ✅ Adds nutrition information
- ✅ Adds quality scores
- ✅ Adds labels and certifications
- ✅ Updates item with all available data

**Validation:**
- ✅ ID must be positive integer
- ✅ Item must exist
- ✅ Item must have barcode or name for lookup

**Error Handling:**
- Item not found errors
- Product not found in OpenFoodFacts
- Helpful tips for troubleshooting

---

## Error Handling

### Input Validation
All inputs are validated before sending to the API:

- **IDs**: Must be positive integers
- **Names**: Cannot be empty
- **Quantities**: Must be non-negative integers
- **Prices**: Must be non-negative numbers (rounded to 2 decimals)
- **Barcodes**: Should contain only digits (warning if invalid)

### API Error Handling

**Connection Errors:**
```
❌ Error: Connection failed: Could not connect to API at http://localhost:5000
💡 Please ensure the Flask server is running. Start it with: python app.py
```

**HTTP Errors:**
- **400 (Bad Request)**: Invalid input data
- **404 (Not Found)**: Resource doesn't exist
- **409 (Conflict)**: Duplicate barcode
- **500 (Server Error)**: Server-side issue

**Network Errors:**
- Connection timeouts
- Network failures
- Server unavailable

All errors include:
- ❌ Clear error message
- 💡 Helpful suggestions
- 📝 Example commands when applicable

### Error Message Format

```
❌ Error: [Clear error description]
💡 [Helpful suggestion or tip]
```

---

## Tips and Best Practices

1. **Always start the server first:**
   ```bash
   python app.py
   ```

2. **Use quotes for names with spaces:**
   ```bash
   python cli.py create "Coca Cola" --quantity 50
   ```

3. **Check item existence before updating:**
   ```bash
   python cli.py get 1  # Check if item exists
   python cli.py update 1 --quantity 100
   ```

4. **Use search to find items:**
   ```bash
   python cli.py search "product name"
   ```

5. **Enhance items for complete information:**
   ```bash
   python cli.py create "Product" --barcode "1234567890123"
   python cli.py enhance 1  # Add OpenFoodFacts data
   ```

6. **Validate barcodes:**
   - Use only digits
   - Common formats: EAN-13 (13 digits), UPC (12 digits)

---

## Common Issues and Solutions

### Issue: "Connection failed"
**Solution:** Ensure Flask server is running (`python app.py`)

### Issue: "Item not found"
**Solution:** Check item ID with `python cli.py list`

### Issue: "Product not found in OpenFoodFacts"
**Solution:** 
- Try different search terms
- Verify barcode is correct
- Some products may not be in the database

### Issue: "Barcode already exists"
**Solution:** 
- Use different barcode
- Or update existing item instead

### Issue: "Invalid quantity/price"
**Solution:**
- Quantity must be integer >= 0
- Price must be number >= 0

---

## Quick Reference

| Command | Purpose | Example |
|---------|---------|---------|
| `list` | List all items | `python cli.py list` |
| `get <id>` | View item details | `python cli.py get 1` |
| `create <name>` | Add new item | `python cli.py create "Product" --quantity 10` |
| `update <id>` | Update item | `python cli.py update 1 --quantity 100` |
| `delete <id>` | Delete item | `python cli.py delete 1` |
| `search <query>` | Search items | `python cli.py search "Coca"` |
| `lookup` | Find in API | `python cli.py lookup --barcode "123"` |
| `lookup-and-add` | Add from API | `python cli.py lookup-and-add --name "Product"` |
| `enhance <id>` | Enhance item | `python cli.py enhance 1` |
| `help` | Show help | `python cli.py help` |

---

## Support

For issues or questions:
1. Check error messages for suggestions
2. Use `python cli.py help` for command reference
3. Ensure server is running and accessible
4. Verify input format matches examples

