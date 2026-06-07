"""
Generate sample price data for testing
"""
import sys
import os
import random
import math
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from models.database import Product, Region, Price

def generate_sample_data():
    """Generate sample price data"""
    app = create_app()
    
    with app.app_context():
        print("📊 Generating sample price data...")
        
        products = Product.query.all()
        regions = Region.query.all()
        
        if not products or not regions:
            print("❌ No products or regions found. Run init_database.py first.")
            return
        
        # Base prices for different products (yuan per kg)
        base_prices = {
            '白菜': 3.5, '番茄': 6.8, '黄瓜': 5.2,
            '苹果': 12.5, '香蕉': 8.3, '葡萄': 15.8,
            '玉米': 4.2, '小麦': 3.8, '大米': 6.5,
            '猪肉': 32.5, '鸡肉': 18.6, '牛肉': 58.9
        }
        
        count = 0
        # Generate data for last 180 days
        for product in products:
            base_price = base_prices.get(product.name, 10.0)
            
            for region in regions:
                # Regional price variation
                region_factor = random.uniform(0.85, 1.15)
                
                for days_ago in range(180):
                    date = (datetime.now() - timedelta(days=days_ago)).date()
                    
                    # Check if price already exists
                    existing = Price.query.filter_by(
                        product_id=product.id,
                        region_id=region.id,
                        date=date
                    ).first()
                    
                    if not existing:
                        # Add seasonal and random variation
                        seasonal_factor = 1 + 0.1 * math.sin(days_ago / 30)
                        random_factor = random.uniform(0.95, 1.05)
                        
                        price = base_price * region_factor * seasonal_factor * random_factor
                        
                        price_record = Price(
                            product_id=product.id,
                            region_id=region.id,
                            price=round(price, 2),
                            date=date,
                            source='generated'
                        )
                        db.session.add(price_record)
                        count += 1
                        
                        if count % 1000 == 0:
                            db.session.commit()
                            print(f"  ✓ Generated {count} records...")
        
        db.session.commit()
        
        print("\n" + "="*60)
        print(f"✅ Successfully generated {count} price records!")
        print("="*60)
        print(f"📊 Total products: {len(products)}")
        print(f"🗺️  Total regions: {len(regions)}")
        print(f"📅 Date range: {180} days")
        print(f"💰 Total prices: {Price.query.count()}")
        print("="*60)

if __name__ == '__main__':
    generate_sample_data()
