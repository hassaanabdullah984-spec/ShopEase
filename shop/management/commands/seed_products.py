
from django.core.management.base import BaseCommand
from pymongo.errors import PyMongoError
from shop.db import db


class Command(BaseCommand):

    help = "Add or update the ShopEase product catalogue"

    def handle(self, *args, **kwargs):

        products = [

            # =========================
            # ELECTRONICS
            # =========================

            {
                "sku": "ELEC001",
                "name": "Logitech Wireless Mouse",
                "brand": "Logitech",
                "category": "Electronics",
                "price": 2499,
                "stock": 35,
                "description": "A comfortable wireless mouse designed for everyday computing, office work and study. Its compact design makes it easy to carry and use.",
                "features": [
                    "Wireless connectivity",
                    "Comfortable ergonomic design",
                    "USB receiver",
                    "Suitable for office and home use"
                ],
                "specifications": {
                    "Connectivity": "Wireless",
                    "Colour": "Black",
                    "Usage": "Office and Home"
                },
                "warranty": "1 year (demo listing)",
                "rating": 4.5,
                "image": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=700",
                "tags": ["mouse", "computer", "wireless"]
            },

            {
                "sku": "ELEC002",
                "name": "Bluetooth Wireless Headphones",
                "brand": "SoundMax",
                "category": "Electronics",
                "price": 4599,
                "stock": 25,
                "description": "Wireless headphones for listening to music, attending online classes and making calls. Designed with comfortable ear cushions.",
                "features": [
                    "Bluetooth connectivity",
                    "Rechargeable battery",
                    "Comfortable ear cushions",
                    "Built-in microphone"
                ],
                "specifications": {
                    "Connectivity": "Bluetooth",
                    "Colour": "Black",
                    "Type": "Over-ear"
                },
                "warranty": "6 months (demo listing)",
                "rating": 4.4,
                "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=700",
                "tags": ["headphones", "audio", "bluetooth"]
            },

            {
                "sku": "ELEC003",
                "name": "Smart Fitness Watch",
                "brand": "TechFit",
                "category": "Electronics",
                "price": 5999,
                "stock": 18,
                "description": "A modern fitness watch for tracking daily activity, checking notifications and monitoring your exercise routine.",
                "features": [
                    "Digital display",
                    "Activity tracking",
                    "Call and message notifications",
                    "Rechargeable battery"
                ],
                "specifications": {
                    "Display": "Digital",
                    "Connectivity": "Bluetooth",
                    "Colour": "Black"
                },
                "warranty": "6 months (demo listing)",
                "rating": 4.2,
                "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=700",
                "tags": ["watch", "fitness", "smartwatch"]
            },

            {
                "sku": "ELEC004",
                "name": "Mechanical Gaming Keyboard",
                "brand": "GamePro",
                "category": "Electronics",
                "price": 7499,
                "stock": 15,
                "description": "A gaming keyboard with responsive keys for gaming, typing and everyday computer tasks.",
                "features": [
                    "Mechanical-style keys",
                    "USB connection",
                    "Gaming design",
                    "Comfortable typing layout"
                ],
                "specifications": {
                    "Connection": "USB",
                    "Layout": "Full-size",
                    "Colour": "Black"
                },
                "warranty": "1 year (demo listing)",
                "rating": 4.6,
                "image": "https://images.unsplash.com/photo-1541140532154-b024d705b90a?w=700",
                "tags": ["keyboard", "gaming", "computer"]
            },

            {
                "sku": "ELEC005",
                "name": "Portable Bluetooth Speaker",
                "brand": "AudioPlus",
                "category": "Electronics",
                "price": 3299,
                "stock": 22,
                "description": "A compact portable speaker for enjoying music at home, outdoors and during travel.",
                "features": [
                    "Bluetooth connectivity",
                    "Portable design",
                    "Rechargeable battery",
                    "Easy-to-use controls"
                ],
                "specifications": {
                    "Connectivity": "Bluetooth",
                    "Type": "Portable speaker",
                    "Colour": "Black"
                },
                "warranty": "6 months (demo listing)",
                "rating": 4.3,
                "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=700",
                "tags": ["speaker", "music", "bluetooth"]
            },

            # =========================
            # CLOTHING
            # =========================

            {
                "sku": "CLO001",
                "name": "Men's Cotton Casual Shirt",
                "brand": "Urban Wear",
                "category": "Clothing",
                "price": 1899,
                "stock": 30,
                "description": "A comfortable casual shirt made for everyday wear. Suitable for university, office and informal occasions.",
                "features": [
                    "Casual style",
                    "Button-front design",
                    "Comfortable fabric",
                    "Suitable for everyday wear"
                ],
                "specifications": {
                    "Material": "Cotton blend",
                    "Fit": "Regular",
                    "Colour": "Blue"
                },
                "warranty": "Not applicable",
                "rating": 4.3,
                "image": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=700",
                "tags": ["shirt", "men", "casual"]
            },

            {
                "sku": "CLO002",
                "name": "Women's Casual Handbag",
                "brand": "Fashion House",
                "category": "Clothing",
                "price": 2799,
                "stock": 20,
                "description": "A stylish everyday handbag with a practical design for carrying personal belongings, accessories and essentials.",
                "features": [
                    "Everyday carry design",
                    "Spacious main compartment",
                    "Shoulder straps",
                    "Versatile styling"
                ],
                "specifications": {
                    "Material": "Synthetic",
                    "Colour": "Brown",
                    "Style": "Casual"
                },
                "warranty": "Not applicable",
                "rating": 4.4,
                "image": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=700",
                "tags": ["handbag", "fashion", "women"]
            },

            {
                "sku": "CLO003",
                "name": "Men's Running Sneakers",
                "brand": "SportWalk",
                "category": "Clothing",
                "price": 3999,
                "stock": 24,
                "description": "Sporty everyday sneakers designed for walking, casual activities and comfortable daily use.",
                "features": [
                    "Sporty appearance",
                    "Comfortable upper",
                    "Flexible sole",
                    "Lace-up closure"
                ],
                "specifications": {
                    "Type": "Sneakers",
                    "Colour": "Black",
                    "Use": "Casual and walking"
                },
                "warranty": "Not applicable",
                "rating": 4.2,
                "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=700",
                "tags": ["shoes", "sneakers", "men"]
            },

            {
                "sku": "CLO004",
                "name": "Women's Casual Summer Dress",
                "brand": "Style Avenue",
                "category": "Clothing",
                "price": 3199,
                "stock": 16,
                "description": "A lightweight casual dress suitable for everyday outings, informal gatherings and summer wear.",
                "features": [
                    "Casual design",
                    "Lightweight fabric",
                    "Comfortable fit",
                    "Suitable for summer"
                ],
                "specifications": {
                    "Material": "Fabric blend",
                    "Style": "Casual",
                    "Season": "Summer"
                },
                "warranty": "Not applicable",
                "rating": 4.1,
                "image": "https://images.unsplash.com/photo-1539008835657-9e8e9680c956?w=700",
                "tags": ["dress", "women", "fashion"]
            },

            # =========================
            # BOOKS
            # =========================

            {
                "sku": "BOOK001",
                "name": "Programming in C++ for Beginners",
                "brand": "Learning Press",
                "category": "Books",
                "price": 1200,
                "stock": 40,
                "description": "An introductory programming book covering C++ syntax, variables, conditions, loops, functions and object-oriented programming.",
                "features": [
                    "Beginner-friendly explanations",
                    "Programming examples",
                    "C++ fundamentals",
                    "Practice exercises"
                ],
                "specifications": {
                    "Subject": "Computer Programming",
                    "Language": "English",
                    "Level": "Beginner"
                },
                "warranty": "Not applicable",
                "rating": 4.7,
                "image": "https://images.unsplash.com/photo-1532012197267-da84d127e765?w=700",
                "tags": ["programming", "cpp", "education"]
            },

            {
                "sku": "BOOK002",
                "name": "Data Structures and Algorithms",
                "brand": "Academic Books",
                "category": "Books",
                "price": 1650,
                "stock": 32,
                "description": "A study guide introducing arrays, linked lists, stacks, queues, trees, sorting and searching algorithms.",
                "features": [
                    "Data structure concepts",
                    "Algorithm examples",
                    "Sorting and searching",
                    "Practice problems"
                ],
                "specifications": {
                    "Subject": "Computer Science",
                    "Language": "English",
                    "Level": "Intermediate"
                },
                "warranty": "Not applicable",
                "rating": 4.8,
                "image": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=700",
                "tags": ["algorithms", "computer science", "education"]
            },

            {
                "sku": "BOOK003",
                "name": "Introduction to Web Development",
                "brand": "Learning Press",
                "category": "Books",
                "price": 1350,
                "stock": 28,
                "description": "A beginner's guide to creating websites using HTML, CSS and JavaScript with practical examples.",
                "features": [
                    "HTML fundamentals",
                    "CSS styling",
                    "JavaScript basics",
                    "Website building exercises"
                ],
                "specifications": {
                    "Subject": "Web Development",
                    "Language": "English",
                    "Level": "Beginner"
                },
                "warranty": "Not applicable",
                "rating": 4.5,
                "image": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=700",
                "tags": ["web development", "html", "javascript"]
            },

            {
                "sku": "BOOK004",
                "name": "Database Management Systems",
                "brand": "Academic Books",
                "category": "Books",
                "price": 1550,
                "stock": 20,
                "description": "A learning resource covering database concepts, relational models, SQL queries, normalization and database design.",
                "features": [
                    "Database fundamentals",
                    "SQL examples",
                    "Normalization",
                    "Database design"
                ],
                "specifications": {
                    "Subject": "Database Systems",
                    "Language": "English",
                    "Level": "Intermediate"
                },
                "warranty": "Not applicable",
                "rating": 4.6,
                "image": "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=700",
                "tags": ["database", "sql", "education"]
            },

            # =========================
            # HOME
            # =========================

            {
                "sku": "HOME001",
                "name": "Ergonomic Office Chair",
                "brand": "Comfort Living",
                "category": "Home",
                "price": 12999,
                "stock": 12,
                "description": "An office chair designed to provide comfortable seating for working, studying and everyday desk activities.",
                "features": [
                    "Adjustable seat height",
                    "Back support",
                    "Wheeled base",
                    "Suitable for study rooms"
                ],
                "specifications": {
                    "Type": "Office chair",
                    "Colour": "Black",
                    "Usage": "Office and study"
                },
                "warranty": "1 year (demo listing)",
                "rating": 4.5,
                "image": "https://images.unsplash.com/photo-1505843490701-5be5d1b2b1a3?w=700",
                "tags": ["chair", "office", "furniture"]
            },

            {
                "sku": "HOME002",
                "name": "Modern Table Lamp",
                "brand": "HomeStyle",
                "category": "Home",
                "price": 2199,
                "stock": 19,
                "description": "A decorative table lamp suitable for bedrooms, study tables and office desks.",
                "features": [
                    "Modern appearance",
                    "Compact design",
                    "Suitable for desk use",
                    "Decorative lighting"
                ],
                "specifications": {
                    "Type": "Table lamp",
                    "Colour": "White",
                    "Usage": "Indoor"
                },
                "warranty": "6 months (demo listing)",
                "rating": 4.2,
                "image": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=700",
                "tags": ["lamp", "home", "lighting"]
            },

            {
                "sku": "HOME003",
                "name": "Decorative Wall Clock",
                "brand": "HomeStyle",
                "category": "Home",
                "price": 1799,
                "stock": 25,
                "description": "A decorative wall clock for living rooms, bedrooms and office spaces.",
                "features": [
                    "Wall-mounted design",
                    "Easy-to-read display",
                    "Home decoration",
                    "Suitable for indoor use"
                ],
                "specifications": {
                    "Type": "Wall clock",
                    "Display": "Analog",
                    "Colour": "Wood finish"
                },
                "warranty": "6 months (demo listing)",
                "rating": 4.1,
                "image": "https://images.unsplash.com/photo-1563861826100-9cb868fdbe1c?w=700",
                "tags": ["clock", "decoration", "home"]
            },

            {
                "sku": "HOME004",
                "name": "Stainless Steel Water Bottle",
                "brand": "Daily Essentials",
                "category": "Home",
                "price": 999,
                "stock": 45,
                "description": "A reusable stainless steel water bottle for carrying water to university, office, gym and outdoor activities.",
                "features": [
                    "Reusable design",
                    "Portable size",
                    "Screw-top lid",
                    "Suitable for daily use"
                ],
                "specifications": {
                    "Material": "Stainless steel",
                    "Colour": "Silver",
                    "Usage": "Daily"
                },
                "warranty": "Not applicable",
                "rating": 4.3,
                "image": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=700",
                "tags": ["bottle", "water", "daily essentials"]
            },

            # =========================
            # SPORTS
            # =========================

            {
                "sku": "SPORT001",
                "name": "Professional Training Football",
                "brand": "SportZone",
                "category": "Sports",
                "price": 2499,
                "stock": 20,
                "description": "A football designed for recreational play, practice sessions and outdoor sporting activities.",
                "features": [
                    "Football design",
                    "Suitable for training",
                    "Outdoor use",
                    "Easy to carry"
                ],
                "specifications": {
                    "Sport": "Football",
                    "Colour": "White and Black",
                    "Use": "Training and recreation"
                },
                "warranty": "Not applicable",
                "rating": 4.4,
                "image": "https://images.unsplash.com/photo-1614632537423-1e6c2e7e0aab?w=700",
                "tags": ["football", "sports", "training"]
            },

            {
                "sku": "SPORT002",
                "name": "Adjustable Dumbbell Set",
                "brand": "FitLife",
                "category": "Sports",
                "price": 6999,
                "stock": 10,
                "description": "A home workout dumbbell set for strength training and general fitness exercises.",
                "features": [
                    "Home workout equipment",
                    "Strength training",
                    "Compact storage",
                    "Suitable for fitness routines"
                ],
                "specifications": {
                    "Equipment": "Dumbbells",
                    "Usage": "Strength training",
                    "Location": "Indoor"
                },
                "warranty": "6 months (demo listing)",
                "rating": 4.5,
                "image": "https://images.unsplash.com/photo-1583454110551-21f2fa2afe61?w=700",
                "tags": ["dumbbells", "fitness", "exercise"]
            },

            {
                "sku": "SPORT003",
                "name": "Sports Training Yoga Mat",
                "brand": "FitLife",
                "category": "Sports",
                "price": 1899,
                "stock": 26,
                "description": "A workout mat suitable for yoga, stretching, home exercises and general fitness routines.",
                "features": [
                    "Exercise surface",
                    "Easy to roll and store",
                    "Suitable for stretching",
                    "Home workout use"
                ],
                "specifications": {
                    "Type": "Exercise mat",
                    "Colour": "Blue",
                    "Usage": "Yoga and fitness"
                },
                "warranty": "Not applicable",
                "rating": 4.3,
                "image": "https://images.unsplash.com/photo-1592432678016-e910b452f9a2?w=700",
                "tags": ["yoga", "mat", "fitness"]
            },

            {
                "sku": "SPORT004",
                "name": "Sports Running Water Bottle",
                "brand": "SportZone",
                "category": "Sports",
                "price": 799,
                "stock": 38,
                "description": "A lightweight sports bottle for carrying drinking water during running, exercise and outdoor activities.",
                "features": [
                    "Lightweight design",
                    "Portable bottle",
                    "Easy-to-carry shape",
                    "Suitable for sports"
                ],
                "specifications": {
                    "Type": "Sports bottle",
                    "Colour": "Blue",
                    "Usage": "Outdoor and fitness"
                },
                "warranty": "Not applicable",
                "rating": 4.2,
                "image": "https://images.unsplash.com/photo-1523362628745-0c100150b504?w=700",
                "tags": ["sports", "bottle", "running"]
            }

        ]

        try:

            inserted = 0
            updated = 0

            for product in products:

                result = db.products.update_one(
                    {"sku": product["sku"]},
                    {"$set": {
                        **product,
                        "catalog": True
                    }},
                    upsert=True
                )

                if result.upserted_id:
                    inserted += 1
                elif result.modified_count:
                    updated += 1

            self.stdout.write(
                self.style.SUCCESS(
                    "ShopEase catalogue completed successfully!"
                )
            )

            self.stdout.write(
                f"New products added: {inserted}"
            )

            self.stdout.write(
                f"Existing products updated: {updated}"
            )

            self.stdout.write(
                f"Total catalogue products processed: {len(products)}"
            )

        except PyMongoError as error:

            self.stdout.write(
                self.style.ERROR(
                    f"MongoDB Error: {error}"
                )
            )
