
from django.core.management.base import BaseCommand
from pymongo.errors import PyMongoError
from shop.db import db


# Product data:
# SKU, Product Name, Brand, Category, Price in PKR, Stock

PRODUCTS = [

    # ==================== ELECTRONICS (20) ====================

    ("EL001", "Apple iPhone 16 128GB", "Apple", "Electronics", 249999, 12),
    ("EL002", "Samsung Galaxy S24 FE", "Samsung", "Electronics", 179999, 15),
    ("EL003", "Xiaomi Redmi Note 13 Pro", "Xiaomi", "Electronics", 79999, 20),
    ("EL004", "Google Pixel 8a", "Google", "Electronics", 139999, 10),
    ("EL005", "Apple iPad 10th Generation", "Apple", "Electronics", 119999, 8),
    ("EL006", "Samsung Galaxy Tab S9 FE", "Samsung", "Electronics", 139999, 9),
    ("EL007", "Apple MacBook Air M3", "Apple", "Electronics", 349999, 5),
    ("EL008", "HP Pavilion 15 Laptop", "HP", "Electronics", 189999, 7),
    ("EL009", "Dell Inspiron 15 3530", "Dell", "Electronics", 169999, 8),
    ("EL010", "Lenovo IdeaPad Slim 3", "Lenovo", "Electronics", 149999, 10),
    ("EL011", "Sony WH-1000XM5 Headphones", "Sony", "Electronics", 89999, 12),
    ("EL012", "Bose QuietComfort Ultra Headphones", "Bose", "Electronics", 119999, 5),
    ("EL013", "Apple AirPods Pro 2", "Apple", "Electronics", 64999, 14),
    ("EL014", "Samsung Galaxy Buds FE", "Samsung", "Electronics", 24999, 18),
    ("EL015", "Logitech MX Master 3S Mouse", "Logitech", "Electronics", 29999, 16),
    ("EL016", "Logitech K380 Bluetooth Keyboard", "Logitech", "Electronics", 11999, 20),
    ("EL017", "Keychron K2 Wireless Mechanical Keyboard", "Keychron", "Electronics", 27999, 8),
    ("EL018", "Samsung T7 Portable SSD 1TB", "Samsung", "Electronics", 29999, 12),
    ("EL019", "Anker 737 Power Bank", "Anker", "Electronics", 34999, 10),
    ("EL020", "JBL Flip 6 Bluetooth Speaker", "JBL", "Electronics", 34999, 15),

    # ==================== CLOTHING (20) ====================

    ("CL001", "Nike Sportswear Club Fleece Hoodie", "Nike", "Clothing", 12999, 15),
    ("CL002", "Adidas Essentials 3-Stripes Track Pants", "Adidas", "Clothing", 8999, 20),
    ("CL003", "Levi's 501 Original Fit Jeans", "Levi's", "Clothing", 14999, 12),
    ("CL004", "Levi's 511 Slim Fit Jeans", "Levi's", "Clothing", 13999, 12),
    ("CL005", "Uniqlo Oxford Slim-Fit Shirt", "Uniqlo", "Clothing", 7999, 18),
    ("CL006", "H&M Regular Fit Hoodie", "H&M", "Clothing", 6999, 20),
    ("CL007", "Nike Dri-FIT Academy T-Shirt", "Nike", "Clothing", 4999, 25),
    ("CL008", "Adidas Own The Run T-Shirt", "Adidas", "Clothing", 5999, 20),
    ("CL009", "Puma Essentials Logo T-Shirt", "Puma", "Clothing", 3999, 22),
    ("CL010", "Under Armour Tech 2.0 T-Shirt", "Under Armour", "Clothing", 5499, 15),
    ("CL011", "Nike Air Force 1 '07", "Nike", "Clothing", 24999, 10),
    ("CL012", "Adidas Ultraboost Light Shoes", "Adidas", "Clothing", 39999, 8),
    ("CL013", "Adidas Stan Smith Shoes", "Adidas", "Clothing", 22999, 10),
    ("CL014", "Converse Chuck Taylor All Star", "Converse", "Clothing", 14999, 15),
    ("CL015", "Vans Old Skool Shoes", "Vans", "Clothing", 17999, 12),
    ("CL016", "Puma Suede Classic Shoes", "Puma", "Clothing", 16999, 10),
    ("CL017", "New Balance 574 Shoes", "New Balance", "Clothing", 24999, 8),
    ("CL018", "ASICS GEL-KAYANO 30 Shoes", "ASICS", "Clothing", 42999, 6),
    ("CL019", "Reebok Classic Leather Shoes", "Reebok", "Clothing", 18999, 10),
    ("CL020", "Crocs Classic Clog", "Crocs", "Clothing", 9999, 20),

    # ==================== BOOKS (20) ====================

    ("BK001", "Atomic Habits - James Clear", "Penguin Random House", "Books", 1800, 25),
    ("BK002", "The Psychology of Money - Morgan Housel", "Harriman House", "Books", 1600, 20),
    ("BK003", "Rich Dad Poor Dad - Robert Kiyosaki", "Plata Publishing", "Books", 1500, 22),
    ("BK004", "The 7 Habits of Highly Effective People - Stephen Covey", "Simon & Schuster", "Books", 1900, 15),
    ("BK005", "Deep Work - Cal Newport", "Grand Central Publishing", "Books", 1700, 18),
    ("BK006", "Think and Grow Rich - Napoleon Hill", "TarcherPerigee", "Books", 1400, 20),
    ("BK007", "Ikigai - Hector Garcia and Francesc Miralles", "Penguin Books", "Books", 1300, 25),
    ("BK008", "The Alchemist - Paulo Coelho", "HarperOne", "Books", 1200, 30),
    ("BK009", "1984 - George Orwell", "Penguin Books", "Books", 1100, 25),
    ("BK010", "To Kill a Mockingbird - Harper Lee", "Harper Perennial", "Books", 1400, 15),
    ("BK011", "Clean Code - Robert C. Martin", "Prentice Hall", "Books", 3500, 10),
    ("BK012", "The Pragmatic Programmer - David Thomas and Andrew Hunt", "Addison-Wesley", "Books", 4200, 8),
    ("BK013", "Introduction to Algorithms - Thomas H. Cormen et al.", "MIT Press", "Books", 6500, 7),
    ("BK014", "Computer Networking: A Top-Down Approach - James Kurose and Keith Ross", "Pearson", "Books", 5500, 8),
    ("BK015", "Database System Concepts - Abraham Silberschatz et al.", "McGraw Hill", "Books", 5200, 8),
    ("BK016", "Python Crash Course - Eric Matthes", "No Starch Press", "Books", 3500, 12),
    ("BK017", "The C++ Programming Language - Bjarne Stroustrup", "Addison-Wesley", "Books", 4800, 7),
    ("BK018", "Head First Java - Kathy Sierra and Bert Bates", "O'Reilly Media", "Books", 3900, 10),
    ("BK019", "Artificial Intelligence: A Modern Approach - Stuart Russell and Peter Norvig", "Pearson", "Books", 6200, 6),
    ("BK020", "The Lean Startup - Eric Ries", "Crown Business", "Books", 1800, 15),

    # ==================== HOME (20) ====================

    ("HM001", "IKEA MALM Bed Frame", "IKEA", "Home", 69999, 5),
    ("HM002", "IKEA LACK Side Table", "IKEA", "Home", 8999, 12),
    ("HM003", "IKEA POANG Armchair", "IKEA", "Home", 39999, 6),
    ("HM004", "Philips Hue White Smart Bulb", "Philips", "Home", 8999, 15),
    ("HM005", "Dyson V8 Cordless Vacuum Cleaner", "Dyson", "Home", 119999, 4),
    ("HM006", "Xiaomi Robot Vacuum Mop 2", "Xiaomi", "Home", 79999, 5),
    ("HM007", "Instant Pot Duo 7-in-1", "Instant Pot", "Home", 39999, 8),
    ("HM008", "Philips Essential Airfryer HD9252", "Philips", "Home", 34999, 9),
    ("HM009", "De'Longhi Dedica Espresso Machine", "De'Longhi", "Home", 69999, 5),
    ("HM010", "Ninja Professional Blender", "Ninja", "Home", 29999, 8),
    ("HM011", "KitchenAid Artisan Stand Mixer", "KitchenAid", "Home", 149999, 3),
    ("HM012", "Tefal Easy Fry Air Fryer", "Tefal", "Home", 39999, 7),
    ("HM013", "Panasonic NN-ST34 Microwave Oven", "Panasonic", "Home", 49999, 6),
    ("HM014", "Samsung 253L Double Door Refrigerator", "Samsung", "Home", 149999, 4),
    ("HM015", "Haier 1 Ton Inverter Air Conditioner", "Haier", "Home", 139999, 5),
    ("HM016", "Braun Series 7 Electric Shaver", "Braun", "Home", 39999, 8),
    ("HM017", "Oral-B Pro 3 Electric Toothbrush", "Oral-B", "Home", 14999, 12),
    ("HM018", "Philips Series 3000 Garment Steamer", "Philips", "Home", 17999, 10),
    ("HM019", "IKEA BILLY Bookcase", "IKEA", "Home", 24999, 7),
    ("HM020", "Rubbermaid Brilliance Food Storage Set", "Rubbermaid", "Home", 8999, 15),

    # ==================== SPORTS (20) ====================

    ("SP001", "Wilson Pro Staff Tennis Racket", "Wilson", "Sports", 49999, 6),
    ("SP002", "Wilson Federer Tennis Racket", "Wilson", "Sports", 14999, 10),
    ("SP003", "Yonex Astrox 99 Badminton Racket", "Yonex", "Sports", 34999, 7),
    ("SP004", "Yonex Nanoflare 700 Badminton Racket", "Yonex", "Sports", 29999, 8),
    ("SP005", "Adidas FIFA World Cup Football", "Adidas", "Sports", 8999, 15),
    ("SP006", "Nike Academy Football", "Nike", "Sports", 5999, 18),
    ("SP007", "Wilson Evolution Basketball", "Wilson", "Sports", 11999, 10),
    ("SP008", "Spalding NBA Street Basketball", "Spalding", "Sports", 8999, 12),
    ("SP009", "Speedo Biofuse Swimming Goggles", "Speedo", "Sports", 4999, 15),
    ("SP010", "Speedo Endurance+ Swimwear", "Speedo", "Sports", 6999, 10),
    ("SP011", "Garmin Forerunner 255", "Garmin", "Sports", 89999, 5),
    ("SP012", "Fitbit Charge 6 Fitness Tracker", "Fitbit", "Sports", 49999, 7),
    ("SP013", "Manduka PRO Yoga Mat", "Manduka", "Sports", 29999, 8),
    ("SP014", "Decathlon Domyos Exercise Mat", "Domyos", "Sports", 4999, 20),
    ("SP015", "Everlast Pro Style Boxing Gloves", "Everlast", "Sports", 9999, 12),
    ("SP016", "Adidas Boxing Speed Bag", "Adidas", "Sports", 12999, 8),
    ("SP017", "Schwinn IC4 Indoor Cycling Bike", "Schwinn", "Sports", 249999, 2),
    ("SP018", "NordicTrack T Series Treadmill", "NordicTrack", "Sports", 299999, 2),
    ("SP019", "Black Diamond Spot 400 Headlamp", "Black Diamond", "Sports", 12999, 10),
    ("SP020", "Coleman Sundome Camping Tent", "Coleman", "Sports", 24999, 6),

]


# Illustrative category photos, not verified photos of each exact model.
CATEGORY_IMAGES = {
    "Electronics": "https://images.unsplash.com/photo-1498049794561-7780e7231661?w=700",
    "Clothing": "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=700",
    "Books": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=700",
    "Home": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=700",
    "Sports": "https://images.unsplash.com/photo-1461896836934-ffe607ba8211?w=700",
}


class Command(BaseCommand):

    help = "Insert or update 100 real-world ShopEase catalogue products"

    def handle(self, *args, **kwargs):

        try:

            inserted = 0
            updated = 0

            for sku, name, brand, category, price, stock in PRODUCTS:

                if category == "Electronics":
                    description = (
                        f"{name} by {brand} is a consumer electronics product "
                        "for everyday technology, communication, entertainment "
                        "or productivity. Check the manufacturer's official "
                        "listing for exact model specifications."
                    )
                    features = [
                        "Recognized product model",
                        "Designed for everyday use",
                        "Manufacturer-specific features",
                        "Refer to official product documentation"
                    ]

                elif category == "Clothing":
                    description = (
                        f"{name} by {brand} is a fashion and footwear product. "
                        "Check the manufacturer's official size guide, colour "
                        "options and material information before purchasing."
                    )
                    features = [
                        "Recognized brand product",
                        "Everyday fashion and lifestyle use",
                        "Check available sizes",
                        "Check manufacturer care instructions"
                    ]

                elif category == "Books":
                    description = (
                        f"{name} is a published book listed under "
                        f"{brand}. It is included in the ShopEase reading "
                        "collection. Check the publisher's edition details "
                        "for ISBN, publication year and page count."
                    )
                    features = [
                        "Published book title",
                        "Printed reading material",
                        "Useful for personal learning",
                        "Check edition and ISBN before purchase"
                    ]

                elif category == "Home":
                    description = (
                        f"{name} by {brand} is a home and household product. "
                        "It is listed for home, kitchen, furniture or personal "
                        "care use. Refer to the manufacturer's listing for "
                        "exact dimensions and technical specifications."
                    )
                    features = [
                        "Recognized brand product",
                        "Designed for home use",
                        "Manufacturer-specific design",
                        "Check official product instructions"
                    ]

                else:
                    description = (
                        f"{name} by {brand} is a sports or fitness product "
                        "for training, recreation or outdoor activities. "
                        "Check the manufacturer's official listing for "
                        "materials, sizes and exact specifications."
                    )
                    features = [
                        "Recognized sports brand product",
                        "Sports and fitness use",
                        "Designed for training or recreation",
                        "Check official sizing and specifications"
                    ]

                product = {
                    "sku": sku,
                    "name": name,
                    "brand": brand,
                    "category": category,
                    "price": price,
                    "stock": stock,
                    "description": description,
                    "features": features,
                    "specifications": {
                        "Brand": brand,
                        "Product": name,
                        "Category": category,
                        "SKU": sku
                    },
                    "warranty": "Check manufacturer's warranty",
                    "rating": 0,
                    "image": CATEGORY_IMAGES[category],
                    "tags": [
                        brand.lower(),
                        category.lower(),
                        name.lower()
                    ],
                    "catalog": True,
                    "seeded": False
                }

                result = db.products.update_one(
                    {"sku": sku},
                    {"$set": product},
                    upsert=True
                )

                if result.upserted_id:
                    inserted += 1
                elif result.modified_count:
                    updated += 1

            total = db.products.count_documents({
                "catalog": True
            })

            self.stdout.write(
                self.style.SUCCESS(
                    "ShopEase real-world catalogue processed successfully!"
                )
            )

            self.stdout.write(f"New products added: {inserted}")
            self.stdout.write(f"Existing products updated: {updated}")
            self.stdout.write(f"Products in catalogue: {total}")
            self.stdout.write(f"Products in this command: {len(PRODUCTS)}")

        except PyMongoError as error:

            self.stdout.write(
                self.style.ERROR(f"MongoDB Error: {error}")
            )
