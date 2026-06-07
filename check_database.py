"""
Check database content
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from models.database import Product, Region, Price

def check_database():
    """Check database content"""
    app = create_app()
    
    with app.app_context():
        print("="*60)
        print("📊 Database Content Check")
        print("="*60)
        
        # Check products
        products = Product.query.all()
        print(f"\n📦 Products: {len(products)}")
        for p in products[:5]:
            print(f"  - ID: {p.id}, Name: {p.name}, Category: {p.category}")
        if len(products) > 5:
            print(f"  ... and {len(products) - 5} more")
        
        # Check regions
        regions = Region.query.all()
        print(f"\n🗺️  Regions: {len(regions)}")
        for r in regions[:5]:
            print(f"  - ID: {r.id}, Name: {r.name}, Province: {r.province}")
        if len(regions) > 5:
            print(f"  ... and {len(regions) - 5} more")
        
        # Check prices
        prices = Price.query.all()
        print(f"\n💰 Prices: {len(prices)}")
        if prices:
            for p in prices[:3]:
                print(f"  - Product ID: {p.product_id}, Region ID: {p.region_id}, Price: {p.price}, Date: {p.date}")
        
        print("\n" + "="*60)
        
        # Test API query
        print("\n🔍 Testing API Query...")
        from api.routes import query_db
        result = query_db("SELECT id, name, category, unit FROM products")
        print(f"Query result: {result}")
        
        if result:
            print(f"✅ Found {len(result)} products via query_db")
        else:
            print("❌ query_db returned None or empty")

if __name__ == '__main__':
    check_database()
