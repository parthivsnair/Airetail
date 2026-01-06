"""
Database seed script with realistic retail data.
Creates products, customers, inventory, and orders with realistic patterns.
"""
import sys
import os
from datetime import datetime, timedelta
import random
from decimal import Decimal

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal, init_db
from app.models import (
    Product, Inventory, Customer, Order, OrderItem,
    UserRole, OrderStatus
)


def clear_database(db):
    """Clear existing data."""
    print("Clearing existing data...")
    db.query(OrderItem).delete()
    db.query(Order).delete()
    db.query(Inventory).delete()
    db.query(Product).delete()
    db.query(Customer).delete()
    db.commit()


def seed_products(db):
    """Seed product catalog with diverse retail items."""
    print("Seeding products...")
    
    products_data = [
        # Electronics
        {"name": "Samsung 65\" 4K Smart TV", "category": "Electronics", "price": 899.99, "sku": "ELEC-TV-001", "description": "65-inch 4K UHD Smart TV with HDR"},
        {"name": "Apple iPhone 15 Pro", "category": "Electronics", "price": 1199.99, "sku": "ELEC-PHONE-001", "description": "Latest iPhone with A17 chip"},
        {"name": "Sony WH-1000XM5 Headphones", "category": "Electronics", "price": 399.99, "sku": "ELEC-AUDIO-001", "description": "Noise-cancelling wireless headphones"},
        {"name": "Dell XPS 15 Laptop", "category": "Electronics", "price": 1899.99, "sku": "ELEC-LAPTOP-001", "description": "15.6-inch laptop with Intel i7"},
        {"name": "Apple iPad Air", "category": "Electronics", "price": 599.99, "sku": "ELEC-TABLET-001", "description": "10.9-inch tablet with M1 chip"},
        {"name": "Canon EOS R6 Camera", "category": "Electronics", "price": 2499.99, "sku": "ELEC-CAM-001", "description": "Full-frame mirrorless camera"},
        {"name": "Samsung Galaxy Watch 6", "category": "Electronics", "price": 349.99, "sku": "ELEC-WATCH-001", "description": "Smart watch with health tracking"},
        {"name": "LG 27\" Gaming Monitor", "category": "Electronics", "price": 449.99, "sku": "ELEC-MON-001", "description": "144Hz 1ms gaming monitor"},
        {"name": "Bose SoundLink Speaker", "category": "Electronics", "price": 129.99, "sku": "ELEC-SPEAK-001", "description": "Portable Bluetooth speaker"},
        {"name": "Nintendo Switch OLED", "category": "Electronics", "price": 349.99, "sku": "ELEC-GAME-001", "description": "Gaming console with OLED screen"},
        
        # Fashion
        {"name": "Nike Air Max Sneakers", "category": "Fashion", "price": 139.99, "sku": "FASH-SHOE-001", "description": "Men's athletic sneakers"},
        {"name": "Levi's 501 Original Jeans", "category": "Fashion", "price": 79.99, "sku": "FASH-JEANS-001", "description": "Classic straight-leg jeans"},
        {"name": "North Face Winter Jacket", "category": "Fashion", "price": 299.99, "sku": "FASH-JACKET-001", "description": "Insulated winter jacket"},
        {"name": "Ray-Ban Aviator Sunglasses", "category": "Fashion", "price": 169.99, "sku": "FASH-GLASS-001", "description": "Classic aviator sunglasses"},
        {"name": "Adidas Running Shoes", "category": "Fashion", "price": 119.99, "sku": "FASH-SHOE-002", "description": "Women's running shoes"},
        {"name": "Calvin Klein T-Shirt Pack", "category": "Fashion", "price": 49.99, "sku": "FASH-SHIRT-001", "description": "3-pack cotton t-shirts"},
        {"name": "Timex Expedition Watch", "category": "Fashion", "price": 89.99, "sku": "FASH-WATCH-001", "description": "Outdoor adventure watch"},
        {"name": "Columbia Fleece Hoodie", "category": "Fashion", "price": 69.99, "sku": "FASH-HOODIE-001", "description": "Warm fleece hoodie"},
        {"name": "Under Armour Sports Bra", "category": "Fashion", "price": 39.99, "sku": "FASH-SPORT-001", "description": "High-impact sports bra"},
        {"name": "Puma Track Pants", "category": "Fashion", "price": 59.99, "sku": "FASH-PANTS-001", "description": "Athletic track pants"},
        
        # Home & Kitchen
        {"name": "KitchenAid Stand Mixer", "category": "Home & Kitchen", "price": 449.99, "sku": "HOME-MIX-001", "description": "5-quart stand mixer"},
        {"name": "Dyson V15 Vacuum", "category": "Home & Kitchen", "price": 649.99, "sku": "HOME-VAC-001", "description": "Cordless vacuum cleaner"},
        {"name": "Instant Pot Duo 7-in-1", "category": "Home & Kitchen", "price": 99.99, "sku": "HOME-POT-001", "description": "Multi-use pressure cooker"},
        {"name": "Ninja Air Fryer", "category": "Home & Kitchen", "price": 129.99, "sku": "HOME-FRY-001", "description": "4-quart air fryer"},
        {"name": "Breville Espresso Machine", "category": "Home & Kitchen", "price": 699.99, "sku": "HOME-COFFEE-001", "description": "Barista-quality espresso"},
        {"name": "Lodge Cast Iron Skillet", "category": "Home & Kitchen", "price": 34.99, "sku": "HOME-PAN-001", "description": "12-inch cast iron pan"},
        {"name": "Cuisinart Food Processor", "category": "Home & Kitchen", "price": 149.99, "sku": "HOME-PROC-001", "description": "14-cup food processor"},
        {"name": "Shark Robot Vacuum", "category": "Home & Kitchen", "price": 399.99, "sku": "HOME-ROBOT-001", "description": "Self-emptying robot vacuum"},
        {"name": "Philips Air Purifier", "category": "Home & Kitchen", "price": 249.99, "sku": "HOME-AIR-001", "description": "HEPA air purifier"},
        {"name": "Vitamix Blender", "category": "Home & Kitchen", "price": 449.99, "sku": "HOME-BLEND-001", "description": "Professional-grade blender"},
        
        # Groceries
        {"name": "Organic Bananas (bunch)", "category": "Groceries", "price": 3.99, "sku": "GROC-FRUIT-001", "description": "Fresh organic bananas"},
        {"name": "Whole Milk (gallon)", "category": "Groceries", "price": 4.49, "sku": "GROC-DAIRY-001", "description": "Fresh whole milk"},
        {"name": "Organic Free-Range Eggs", "category": "Groceries", "price": 6.99, "sku": "GROC-EGG-001", "description": "Dozen large eggs"},
        {"name": "Whole Wheat Bread", "category": "Groceries", "price": 3.49, "sku": "GROC-BREAD-001", "description": "Fresh baked bread"},
        {"name": "Avocados (4-pack)", "category": "Groceries", "price": 5.99, "sku": "GROC-VEG-001", "description": "Ripe avocados"},
        {"name": "Wild-Caught Salmon", "category": "Groceries", "price": 15.99, "sku": "GROC-FISH-001", "description": "Fresh salmon fillet per lb"},
        {"name": "Organic Chicken Breast", "category": "Groceries", "price": 9.99, "sku": "GROC-MEAT-001", "description": "Boneless chicken per lb"},
        {"name": "Greek Yogurt (32oz)", "category": "Groceries", "price": 5.49, "sku": "GROC-DAIRY-002", "description": "Plain Greek yogurt"},
        {"name": "Baby Spinach (16oz)", "category": "Groceries", "price": 4.99, "sku": "GROC-VEG-002", "description": "Fresh baby spinach"},
        {"name": "Almond Butter (16oz)", "category": "Groceries", "price": 12.99, "sku": "GROC-SPREAD-001", "description": "Organic almond butter"},
        
        # Sports & Outdoors
        {"name": "Bowflex Adjustable Dumbbells", "category": "Sports & Outdoors", "price": 399.99, "sku": "SPORT-WEIGHT-001", "description": "5-52.5 lb adjustable weights"},
        {"name": "Peloton Bike Mat", "category": "Sports & Outdoors", "price": 89.99, "sku": "SPORT-MAT-001", "description": "Exercise bike floor mat"},
        {"name": "Yeti Rambler Tumbler", "category": "Sports & Outdoors", "price": 39.99, "sku": "SPORT-BOTTLE-001", "description": "30oz insulated tumbler"},
        {"name": "Manduka Yoga Mat", "category": "Sports & Outdoors", "price": 119.99, "sku": "SPORT-YOGA-001", "description": "Premium yoga mat"},
        {"name": "Fitbit Charge 6", "category": "Sports & Outdoors", "price": 159.99, "sku": "SPORT-TRACK-001", "description": "Fitness tracker"},
        {"name": "TRX Suspension Trainer", "category": "Sports & Outdoors", "price": 179.99, "sku": "SPORT-TRX-001", "description": "Home suspension system"},
        {"name": "Coleman Camping Tent", "category": "Sports & Outdoors", "price": 149.99, "sku": "SPORT-TENT-001", "description": "4-person camping tent"},
        {"name": "Osprey Hiking Backpack", "category": "Sports & Outdoors", "price": 189.99, "sku": "SPORT-PACK-001", "description": "65L hiking backpack"},
        {"name": "Wilson Basketball", "category": "Sports & Outdoors", "price": 29.99, "sku": "SPORT-BALL-001", "description": "Official size basketball"},
        {"name": "Spalding Volleyball", "category": "Sports & Outdoors", "price": 24.99, "sku": "SPORT-VBALL-001", "description": "Indoor/outdoor volleyball"},
        
        # Books
        {"name": "Atomic Habits - James Clear", "category": "Books", "price": 16.99, "sku": "BOOK-SELF-001", "description": "Self-improvement bestseller"},
        {"name": "Sapiens - Yuval Noah Harari", "category": "Books", "price": 19.99, "sku": "BOOK-HIST-001", "description": "History of humankind"},
        {"name": "The Lean Startup", "category": "Books", "price": 18.99, "sku": "BOOK-BIZ-001", "description": "Business strategy guide"},
        {"name": "Educated - Tara Westover", "category": "Books", "price": 17.99, "sku": "BOOK-BIO-001", "description": "Memoir bestseller"},
        {"name": "Project Hail Mary", "category": "Books", "price": 15.99, "sku": "BOOK-FIC-001", "description": "Science fiction novel"},
    ]
    
    products = []
    for data in products_data:
        product = Product(**data)
        db.add(product)
        products.append(product)
    
    db.commit()
    print(f"Created {len(products)} products")
    return products


def seed_inventory(db, products):
    """Seed inventory with varying stock levels."""
    print("Seeding inventory...")
    
    warehouses = ["Warehouse A", "Warehouse B", "Warehouse C", "Distribution Center"]
    
    for product in products:
        # Different stock patterns by category
        if product.category == "Groceries":
            quantity = random.randint(500, 2000)
            reorder = 100
        elif product.category == "Electronics":
            quantity = random.randint(20, 200)
            reorder = 10
        else:
            quantity = random.randint(50, 500)
            reorder = 20
        
        inventory = Inventory(
            product_id=product.id,
            quantity=quantity,
            warehouse_location=random.choice(warehouses),
            reorder_level=reorder
        )
        db.add(inventory)
    
    db.commit()
    print(f"Created inventory for {len(products)} products")


def seed_customers(db):
    """Seed customer database."""
    print("Seeding customers...")
    
    first_names = ["John", "Jane", "Michael", "Emily", "David", "Sarah", "Robert", "Lisa",
                   "William", "Jennifer", "James", "Mary", "Christopher", "Patricia", "Daniel"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
                  "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", "Anderson", "Thomas"]
    cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia",
              "San Antonio", "San Diego", "Dallas", "San Jose"]
    
    customers = []
    for i in range(100):
        first = random.choice(first_names)
        last = random.choice(last_names)
        
        customer = Customer(
            name=f"{first} {last}",
            email=f"{first.lower()}.{last.lower()}{i}@email.com",
            phone=f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}",
            address=f"{random.randint(100, 9999)} {random.choice(['Main', 'Oak', 'Maple', 'Cedar'])} St",
            city=random.choice(cities),
            country="USA"
        )
        db.add(customer)
        customers.append(customer)
    
    db.commit()
    print(f"Created {len(customers)} customers")
    return customers


def seed_orders(db, customers, products):
    """Seed orders with realistic patterns across multiple months."""
    print("Seeding orders...")
    
    statuses = [
        OrderStatus.DELIVERED,
        OrderStatus.DELIVERED,
        OrderStatus.DELIVERED,
        OrderStatus.SHIPPED,
        OrderStatus.PROCESSING,
        OrderStatus.PENDING
    ]
    
    # Generate orders over past 6 months
    end_date = datetime.now()
    start_date = end_date - timedelta(days=180)
    
    orders_created = 0
    
    for customer in customers:
        # Each customer has 1-5 orders
        num_orders = random.randint(1, 5)
        
        for _ in range(num_orders):
            # Random date within range
            days_ago = random.randint(0, 180)
            order_date = end_date - timedelta(days=days_ago)
            
            # Create order
            order = Order(
                customer_id=customer.id,
                order_date=order_date,
                total=Decimal("0.00"),
                status=random.choice(statuses),
                shipping_address=customer.address
            )
            db.add(order)
            db.flush()  # Get order ID
            
            # Add 1-7 items to order
            num_items = random.randint(1, 7)
            order_products = random.sample(products, num_items)
            
            order_total = Decimal("0.00")
            for product in order_products:
                quantity = random.randint(1, 3)
                item_price = product.price
                
                order_item = OrderItem(
                    order_id=order.id,
                    product_id=product.id,
                    quantity=quantity,
                    price=item_price
                )
                db.add(order_item)
                order_total += Decimal(str(item_price)) * quantity
            
            order.total = order_total
            orders_created += 1
    
    db.commit()
    print(f"Created {orders_created} orders")


def main():
    """Main seed function."""
    print("=" * 50)
    print("Starting database seed...")
    print("=" * 50)
    
    # Initialize database
    init_db()
    
    # Create session
    db = SessionLocal()
    
    try:
        # Clear existing data
        clear_database(db)
        
        # Seed in order
        products = seed_products(db)
        seed_inventory(db, products)
        customers = seed_customers(db)
        seed_orders(db, customers, products)
        
        print("=" * 50)
        print("Database seed completed successfully!")
        print("=" * 50)
        
    except Exception as e:
        print(f"Error during seeding: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
