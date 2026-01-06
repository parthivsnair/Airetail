"""
Add image_url column to products table.
"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from sqlalchemy import text
from app.core.database import engine

def add_image_column():
    """Add image_url column to products table."""
    with engine.connect() as conn:
        try:
            # Add the column if it doesn't exist
            conn.execute(text("ALTER TABLE products ADD COLUMN IF NOT EXISTS image_url VARCHAR(500)"))
            conn.commit()
            print("✅ Successfully added image_url column to products table")
        except Exception as e:
            print(f"Error: {e}")
            print("Column might already exist or database error occurred")

if __name__ == "__main__":
    add_image_column()
