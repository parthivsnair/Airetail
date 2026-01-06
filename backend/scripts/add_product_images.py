"""
Add image URLs to existing products.
Run this script to update products with image URLs.
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine
from app.models.product import Product

# Image URLs mapped by SKU
PRODUCT_IMAGES = {
    # Electronics
    "ELEC-001": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=400",
    "ELEC-002": "https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400",
    "ELEC-003": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400",
    "ELEC-004": "https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=400",
    "ELEC-005": "https://images.unsplash.com/photo-1484704849700-f032a568e944?w=400",
    "ELEC-006": "https://images.unsplash.com/photo-1585792180666-f7347c490ee2?w=400",
    "ELEC-007": "https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?w=400",
    "ELEC-008": "https://images.unsplash.com/photo-1585328772121-fda17e34e9dd?w=400",
    "ELEC-009": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=400",
    "ELEC-010": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=400",
    # Fashion
    "FASH-SHOE-001": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400",
    "FASH-JEANS-001": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=400",
    "FASH-JACKET-001": "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400",
    "FASH-GLASS-001": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=400",
    "FASH-SHOE-002": "https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=400",
    "FASH-SHIRT-001": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400",
    "FASH-WATCH-001": "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=400",
    "FASH-HOODIE-001": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400",
    "FASH-SPORT-001": "https://images.unsplash.com/photo-1545205597-3d9d02c29597?w=400",
    "FASH-PANTS-001": "https://images.unsplash.com/photo-1506629082955-511b1aa562c8?w=400",
    # Home & Kitchen
    "HOME-MIX-001": "https://images.unsplash.com/photo-1578643463396-0997cb5328c1?w=400",
    "HOME-VAC-001": "https://images.unsplash.com/photo-1558317374-067fb5f30001?w=400",
    "HOME-POT-001": "https://images.unsplash.com/photo-1585515320310-259814833e62?w=400",
    "HOME-FRY-001": "https://images.unsplash.com/photo-1585937421612-70e2fc356630?w=400",
    "HOME-COFFEE-001": "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=400",
    "HOME-PAN-001": "https://images.unsplash.com/photo-1600857062241-98e5dba60f2f?w=400",
    "HOME-PROC-001": "https://images.unsplash.com/photo-1585659722983-3a675dabf23d?w=400",
    "HOME-ROBOT-001": "https://images.unsplash.com/photo-1558317374-067fb5f30001?w=400",
    "HOME-AIR-001": "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=400",
    "HOME-BLEND-001": "https://images.unsplash.com/photo-1585515320310-259814833e62?w=400",
    # Groceries
    "GROC-FRUIT-001": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400",
    "GROC-DAIRY-001": "https://images.unsplash.com/photo-1550583724-b2692b85b150?w=400",
    "GROC-EGG-001": "https://images.unsplash.com/photo-1582722872445-44dc5f7e3c8f?w=400",
    "GROC-BREAD-001": "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=400",
    "GROC-VEG-001": "https://images.unsplash.com/photo-1523049673857-eb18f1d7b578?w=400",
    "GROC-FISH-001": "https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?w=400",
    "GROC-MEAT-001": "https://images.unsplash.com/photo-1588347818036-3d14f02e3e7f?w=400",
    # Sports
    "SPORT-BALL-001": "https://images.unsplash.com/photo-1546483875-ad9014c88eba?w=400",
    "SPORT-YOGA-001": "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400",
    "SPORT-WEIGHT-001": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=400",
    "SPORT-BIKE-001": "https://images.unsplash.com/photo-1507035895480-2b3156c31fc8?w=400",
    "SPORT-TENT-001": "https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?w=400",
    # Books
    "BOOK-001": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400",
    "BOOK-002": "https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=400",
    "BOOK-003": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400",
    "BOOK-004": "https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=400",
    "BOOK-005": "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=400",
}


def update_product_images():
    """Update products with image URLs."""
    db = SessionLocal()
    try:
        print("\n" + "="*50)
        print("Updating product images...")
        print("="*50)
        
        updated_count = 0
        for sku, image_url in PRODUCT_IMAGES.items():
            product = db.query(Product).filter(Product.sku == sku).first()
            if product:
                product.image_url = image_url
                updated_count += 1
        
        db.commit()
        print(f"Updated {updated_count} products with images")
        print("="*50)
        print("Image update completed successfully!")
        print("="*50 + "\n")
        
    except Exception as e:
        print(f"Error updating images: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    update_product_images()
