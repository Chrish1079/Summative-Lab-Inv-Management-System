"""
Mock OpenFoodFacts Database
This module contains a mock database array that simulates OpenFoodFacts API responses.
Each item contains an ID and resembles the structure of OpenFoodFacts API data.
"""

MOCK_OPENFOODFACTS_DB = [
    {
        "id": "001",
        "status": 1,
        "product": {
            "code": "5449000000996",
            "product_name": "Coca-Cola",
            "product_name_en": "Coca-Cola",
            "product_name_fr": "Coca-Cola",
            "brands": "Coca-Cola",
            "categories": "Beverages, Carbonated drinks, Sodas, Colas",
            "ingredients_text": "Carbonated water, sugar, caramel color, phosphoric acid, natural flavors, caffeine",
            "ingredients_text_en": "Carbonated water, sugar, caramel color, phosphoric acid, natural flavors, caffeine",
            "generic_name": "Carbonated soft drink",
            "image_url": "https://images.openfoodfacts.org/images/products/544/900/000/0996/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/544/900/000/0996/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/544/900/000/0996/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 42,
                "sugars_100g": 10.6,
                "sodium_100g": 0.01
            },
            "nutriscore_grade": "e",
            "ecoscore_grade": "c"
        }
    },
    {
        "id": "002",
        "status": 1,
        "product": {
            "code": "3017620422003",
            "product_name": "Nutella",
            "product_name_en": "Nutella",
            "product_name_fr": "Nutella",
            "brands": "Ferrero, Nutella",
            "categories": "Breakfasts, Spreads, Sweet spreads, Hazelnut spreads, Cocoa and hazelnuts spreads",
            "ingredients_text": "Sugar, palm oil, hazelnuts (13%), skimmed milk powder (8.7%), fat-reduced cocoa powder (7.4%), emulsifier: lecithins (soya), vanillin",
            "ingredients_text_en": "Sugar, palm oil, hazelnuts (13%), skimmed milk powder (8.7%), fat-reduced cocoa powder (7.4%), emulsifier: lecithins (soya), vanillin",
            "generic_name": "Hazelnut and cocoa spread",
            "image_url": "https://images.openfoodfacts.org/images/products/301/762/042/2003/front_en.5.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/301/762/042/2003/front_en.5.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/301/762/042/2003/front_en.5.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 539,
                "sugars_100g": 56.3,
                "fat_100g": 30.9
            },
            "nutriscore_grade": "e",
            "ecoscore_grade": "d"
        }
    },
    {
        "id": "003",
        "status": 1,
        "product": {
            "code": "7613034626844",
            "product_name": "Kinder Bueno",
            "product_name_en": "Kinder Bueno",
            "product_name_fr": "Kinder Bueno",
            "brands": "Ferrero, Kinder",
            "categories": "Snacks, Sweet snacks, Biscuits and cakes, Chocolate biscuits, Wafer biscuits",
            "ingredients_text": "Sugar, vegetable fats, wheat flour, hazelnuts (13%), skimmed milk powder, cocoa powder, emulsifier: lecithins (soya), raising agent: sodium bicarbonate, salt, vanillin",
            "ingredients_text_en": "Sugar, vegetable fats, wheat flour, hazelnuts (13%), skimmed milk powder, cocoa powder, emulsifier: lecithins (soya), raising agent: sodium bicarbonate, salt, vanillin",
            "generic_name": "Chocolate and hazelnut wafer bar",
            "image_url": "https://images.openfoodfacts.org/images/products/761/303/462/6844/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/761/303/462/6844/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/761/303/462/6844/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 575,
                "sugars_100g": 37.5,
                "fat_100g": 37.5
            },
            "nutriscore_grade": "e",
            "ecoscore_grade": "d"
        }
    },
    {
        "id": "004",
        "status": 1,
        "product": {
            "code": "8001090300000",
            "product_name": "Barilla Spaghetti",
            "product_name_en": "Barilla Spaghetti",
            "product_name_fr": "Spaghetti Barilla",
            "brands": "Barilla",
            "categories": "Plant-based foods and beverages, Plant-based foods, Cereals and potatoes, Cereals and their products, Pasta, Durum wheat pasta",
            "ingredients_text": "Durum wheat semolina, water",
            "ingredients_text_en": "Durum wheat semolina, water",
            "generic_name": "Durum wheat spaghetti",
            "image_url": "https://images.openfoodfacts.org/images/products/800/109/030/0000/front_en.5.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/800/109/030/0000/front_en.5.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/800/109/030/0000/front_en.5.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 351,
                "carbohydrates_100g": 71,
                "proteins_100g": 12.5
            },
            "nutriscore_grade": "b",
            "ecoscore_grade": "a"
        }
    },
    {
        "id": "005",
        "status": 1,
        "product": {
            "code": "3017620429483",
            "product_name": "Organic Almond Milk",
            "product_name_en": "Organic Almond Milk",
            "product_name_fr": "Lait d'amande bio",
            "brands": "Silk",
            "categories": "Plant-based foods and beverages, Plant-based foods, Beverages, Plant-based beverages, Non-dairy beverages, Almond milks",
            "ingredients_text": "Filtered water, almonds, cane sugar, sea salt, gellan gum, natural flavor, vitamin A palmitate, vitamin D2, vitamin E",
            "ingredients_text_en": "Filtered water, almonds, cane sugar, sea salt, gellan gum, natural flavor, vitamin A palmitate, vitamin D2, vitamin E",
            "generic_name": "Almond-based beverage",
            "image_url": "https://images.openfoodfacts.org/images/products/301/762/042/9483/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/301/762/042/9483/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/301/762/042/9483/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 30,
                "sugars_100g": 3,
                "proteins_100g": 1
            },
            "nutriscore_grade": "b",
            "ecoscore_grade": "a"
        }
    },
    {
        "id": "006",
        "status": 1,
        "product": {
            "code": "5000159461125",
            "product_name": "Heinz Tomato Ketchup",
            "product_name_en": "Heinz Tomato Ketchup",
            "product_name_fr": "Ketchup tomate Heinz",
            "brands": "Heinz",
            "categories": "Condiments, Tomato ketchups",
            "ingredients_text": "Tomatoes (148g per 100g of ketchup), spirit vinegar, sugar, salt, spice and herb extracts (contains celery), spice",
            "ingredients_text_en": "Tomatoes (148g per 100g of ketchup), spirit vinegar, sugar, salt, spice and herb extracts (contains celery), spice",
            "generic_name": "Tomato ketchup",
            "image_url": "https://images.openfoodfacts.org/images/products/500/015/946/1125/front_en.5.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/500/015/946/1125/front_en.5.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/500/015/946/1125/front_en.5.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 112,
                "sugars_100g": 22.8,
                "sodium_100g": 1.1
            },
            "nutriscore_grade": "d",
            "ecoscore_grade": "b"
        }
    },
    {
        "id": "007",
        "status": 1,
        "product": {
            "code": "7622210949483",
            "product_name": "Milka Chocolate Bar",
            "product_name_en": "Milka Chocolate Bar",
            "product_name_fr": "Tablette de chocolat Milka",
            "brands": "Milka",
            "categories": "Snacks, Sweet snacks, Chocolates, Milk chocolates",
            "ingredients_text": "Sugar, cocoa butter, whole milk powder, cocoa mass, whey powder, milk fat, emulsifier: soya lecithins, flavoring: vanillin",
            "ingredients_text_en": "Sugar, cocoa butter, whole milk powder, cocoa mass, whey powder, milk fat, emulsifier: soya lecithins, flavoring: vanillin",
            "generic_name": "Milk chocolate",
            "image_url": "https://images.openfoodfacts.org/images/products/762/221/094/9483/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/762/221/094/9483/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/762/221/094/9483/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 540,
                "sugars_100g": 57,
                "fat_100g": 30
            },
            "nutriscore_grade": "e",
            "ecoscore_grade": "d"
        }
    },
    {
        "id": "008",
        "status": 1,
        "product": {
            "code": "8000500310427",
            "product_name": "Barilla Penne",
            "product_name_en": "Barilla Penne",
            "product_name_fr": "Penne Barilla",
            "brands": "Barilla",
            "categories": "Plant-based foods and beverages, Plant-based foods, Cereals and potatoes, Cereals and their products, Pasta, Durum wheat pasta",
            "ingredients_text": "Durum wheat semolina, water",
            "ingredients_text_en": "Durum wheat semolina, water",
            "generic_name": "Durum wheat penne",
            "image_url": "https://images.openfoodfacts.org/images/products/800/050/031/0427/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/800/050/031/0427/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/800/050/031/0427/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 351,
                "carbohydrates_100g": 71,
                "proteins_100g": 12.5
            },
            "nutriscore_grade": "b",
            "ecoscore_grade": "a"
        }
    },
    {
        "id": "009",
        "status": 1,
        "product": {
            "code": "3017620422004",
            "product_name": "Pringles Original",
            "product_name_en": "Pringles Original",
            "product_name_fr": "Pringles Original",
            "brands": "Pringles",
            "categories": "Snacks, Salty snacks, Potato chips",
            "ingredients_text": "Potatoes, vegetable oils (sunflower, corn), wheat starch, rice flour, salt, emulsifier: mono- and diglycerides of fatty acids",
            "ingredients_text_en": "Potatoes, vegetable oils (sunflower, corn), wheat starch, rice flour, salt, emulsifier: mono- and diglycerides of fatty acids",
            "generic_name": "Potato crisps",
            "image_url": "https://images.openfoodfacts.org/images/products/301/762/042/2004/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/301/762/042/2004/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/301/762/042/2004/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 536,
                "fat_100g": 33,
                "sodium_100g": 0.8
            },
            "nutriscore_grade": "e",
            "ecoscore_grade": "c"
        }
    },
    {
        "id": "010",
        "status": 1,
        "product": {
            "code": "3017620422005",
            "product_name": "Lay's Classic Potato Chips",
            "product_name_en": "Lay's Classic Potato Chips",
            "product_name_fr": "Chips de pommes de terre Lay's",
            "brands": "Lay's, Frito-Lay",
            "categories": "Snacks, Salty snacks, Potato chips",
            "ingredients_text": "Potatoes, vegetable oil (sunflower, corn, and/or canola), salt",
            "ingredients_text_en": "Potatoes, vegetable oil (sunflower, corn, and/or canola), salt",
            "generic_name": "Potato chips",
            "image_url": "https://images.openfoodfacts.org/images/products/301/762/042/2005/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/301/762/042/2005/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/301/762/042/2005/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 536,
                "fat_100g": 35,
                "sodium_100g": 0.6
            },
            "nutriscore_grade": "e",
            "ecoscore_grade": "c"
        }
    },
    {
        "id": "011",
        "status": 1,
        "product": {
            "code": "3017620422006",
            "product_name": "Red Bull Energy Drink",
            "product_name_en": "Red Bull Energy Drink",
            "product_name_fr": "Boisson énergisante Red Bull",
            "brands": "Red Bull",
            "categories": "Beverages, Energy drinks",
            "ingredients_text": "Water, sucrose, glucose, citric acid, taurine, sodium bicarbonates, magnesium carbonates, caffeine, niacin, pantothenic acid, vitamin B6, vitamin B12, natural flavors, colors",
            "ingredients_text_en": "Water, sucrose, glucose, citric acid, taurine, sodium bicarbonates, magnesium carbonates, caffeine, niacin, pantothenic acid, vitamin B6, vitamin B12, natural flavors, colors",
            "generic_name": "Energy drink",
            "image_url": "https://images.openfoodfacts.org/images/products/301/762/042/2006/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/301/762/042/2006/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/301/762/042/2006/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 45,
                "sugars_100g": 10.5,
                "caffeine_100g": 0.032
            },
            "nutriscore_grade": "e",
            "ecoscore_grade": "d"
        }
    },
    {
        "id": "012",
        "status": 1,
        "product": {
            "code": "3017620422007",
            "product_name": "Oreo Cookies",
            "product_name_en": "Oreo Cookies",
            "product_name_fr": "Biscuits Oreo",
            "brands": "Oreo, Mondelez",
            "categories": "Snacks, Sweet snacks, Biscuits and cakes, Chocolate biscuits",
            "ingredients_text": "Wheat flour, sugar, palm oil, cocoa powder, glucose-fructose syrup, raising agents (ammonium carbonates, sodium carbonates), salt, emulsifier (soya lecithins), vanillin",
            "ingredients_text_en": "Wheat flour, sugar, palm oil, cocoa powder, glucose-fructose syrup, raising agents (ammonium carbonates, sodium carbonates), salt, emulsifier (soya lecithins), vanillin",
            "generic_name": "Chocolate sandwich biscuits",
            "image_url": "https://images.openfoodfacts.org/images/products/301/762/042/2007/front_en.4.400.jpg",
            "image_front_url": "https://images.openfoodfacts.org/images/products/301/762/042/2007/front_en.4.400.jpg",
            "image_small_url": "https://images.openfoodfacts.org/images/products/301/762/042/2007/front_en.4.200.jpg",
            "nutriments": {
                "energy-kcal_100g": 480,
                "sugars_100g": 38,
                "fat_100g": 20
            },
            "nutriscore_grade": "d",
            "ecoscore_grade": "d"
        }
    }
]


def get_product_by_id(product_id: str) -> dict:
    """Get product by ID from mock database"""
    for item in MOCK_OPENFOODFACTS_DB:
        if item["id"] == product_id:
            return item
    return None


def get_product_by_barcode(barcode: str) -> dict:
    """Get product by barcode from mock database"""
    for item in MOCK_OPENFOODFACTS_DB:
        if item["product"].get("code") == barcode:
            return item
    return None


def search_products_by_name(name: str) -> list:
    """Search products by name from mock database"""
    results = []
    name_lower = name.lower()
    for item in MOCK_OPENFOODFACTS_DB:
        product = item["product"]
        product_name = (
            product.get("product_name", "") or 
            product.get("product_name_en", "") or 
            product.get("product_name_fr", "")
        ).lower()
        if name_lower in product_name:
            results.append(item)
    return results


def get_all_products() -> list:
    """Get all products from mock database"""
    return MOCK_OPENFOODFACTS_DB


if __name__ == "__main__":
    # Example usage
    print("Mock OpenFoodFacts Database")
    print("=" * 50)
    print(f"Total products: {len(MOCK_OPENFOODFACTS_DB)}")
    print("\nSample product (ID: 001):")
    product = get_product_by_id("001")
    if product:
        print(f"  Name: {product['product']['product_name']}")
        print(f"  Barcode: {product['product']['code']}")
        print(f"  Brand: {product['product']['brands']}")
    
    print("\nSearch for 'Chocolate':")
    results = search_products_by_name("Chocolate")
    for item in results:
        print(f"  - {item['product']['product_name']} ({item['product']['code']})")

