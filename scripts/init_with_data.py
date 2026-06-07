"""
Complete system initialization with sample data
"""
import os
import sys
from datetime import datetime, timedelta
import random
import numpy as np
from app import create_app, db
from models.database import Product, Region, Price, Weather, Prediction, ModelMetrics

def init_database_with_data():
    """Initialize database with comprehensive sample data"""
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.drop_all()  # Clear existing data
        db.create_all()
        print("✓ Database tables created")
        
        # Add products
        products_data = [
            ('白菜', '蔬菜'),
            ('番茄', '蔬菜'),
            ('黄瓜', '蔬菜'),
            ('辣椒', '蔬菜'),
            ('豆角', '蔬菜'),
            ('苹果', '水果'),
            ('梨', '水果'),
            ('香蕉', '水果'),
            ('葡萄', '水果'),
            ('橙子', '水果'),
            ('土豆', '根茎类'),
            ('洋葱', '根茎类'),
        ]
        
        products = []
        for name, category in products_data:
            product = Product(name=name, category=category, unit='kg')
            products.append(product)
            db.session.add(product)
        
        print(f"✓ Added {len(products)} products")
        
        # Add regions
        regions_data = [
            ('北京', '北京市', 39.9042, 116.4074),
            ('天津', '天津市', 39.0842, 117.2010),
            ('石家庄', '河北省', 37.8706, 114.5149),
            ('保定', '河北省', 38.8671, 115.4826),
            ('邯郸', '河北省', 36.6171, 114.8857),
            ('唐山', '河北省', 39.6326, 118.0072),
            ('廊坊', '河北省', 39.5289, 116.7055),
            ('沧州', '河北省', 38.3274, 116.8659),
            ('衡水', '河北省', 37.7473, 115.6720),
            ('邢台', '河北省', 37.0625, 114.5149),
        ]
        
        regions = []
        for name, province, lat, lon in regions_data:
            region = Region(name=name, province=province, latitude=lat, longitude=lon)
            regions.append(region)
            db.session.add(region)
        
        print(f"✓ Added {len(regions)} regions")
        db.session.commit()
        
        # Generate price data for the last 90 days
        print("✓ Generating price data...")
        base_date = datetime.now() - timedelta(days=90)
        
        for product in products:
            for region in regions:
                # Generate realistic price trend
                base_price = random.uniform(2, 15)  # Base price in yuan/kg
                
                for day in range(90):
                    current_date = base_date + timedelta(days=day)
                    
                    # Add trend and seasonality
                    trend = day * 0.01
                    seasonality = 2 * np.sin(2 * np.pi * day / 30)
                    noise = random.gauss(0, 0.5)
                    
                    price = base_price + trend + seasonality + noise
                    price = max(0.5, price)  # Ensure positive price
                    
                    price_record = Price(
                        product_id=product.id,
                        region_id=region.id,
                        date=current_date,
                        price=round(price, 2),
                        source='系统生成'
                    )
                    db.session.add(price_record)
        
        db.session.commit()
        print("✓ Price data generated")
        
        # Generate weather data
        print("✓ Generating weather data...")
        for region in regions:
            for day in range(90):
                current_date = base_date + timedelta(days=day)
                
                weather = Weather(
                    region_id=region.id,
                    date=current_date,
                    temperature=round(random.uniform(5, 35), 1),
                    humidity=random.randint(30, 90),
                    rainfall=round(random.uniform(0, 50), 1),
                    wind_speed=round(random.uniform(0, 20), 1)
                )
                db.session.add(weather)
        
        db.session.commit()
        print("✓ Weather data generated")
        
        # Generate model metrics
        print("✓ Generating model metrics...")
        models = ['XGBoost', 'LightGBM', 'Random Forest', 'ARIMA', 'Prophet', 'LSTM', 'GRU', 'Attention-LSTM']
        
        for model_name in models:
            metrics = ModelMetrics(
                model_name=model_name,
                mape=round(random.uniform(5, 20), 2),
                rmse=round(random.uniform(0.3, 1.0), 2),
                r2_score=round(random.uniform(0.75, 0.95), 3),
                training_time=round(random.uniform(10, 60), 2),
                last_updated=datetime.now()
            )
            db.session.add(metrics)
        
        db.session.commit()
        print("✓ Model metrics generated")
        
        print("\n" + "="*60)
        print("✅ Database initialization completed successfully!")
        print("="*60)
        print(f"\n📊 Data Summary:")
        print(f"   • Products: {len(products)}")
        print(f"   • Regions: {len(regions)}")
        print(f"   • Price records: {len(products) * len(regions) * 90}")
        print(f"   • Weather records: {len(regions) * 90}")
        print(f"   • Models: {len(models)}")
        print("\n✓ System is ready to use!")

if __name__ == '__main__':
    try:
        init_database_with_data()
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

