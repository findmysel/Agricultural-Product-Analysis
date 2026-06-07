"""
Database initialization script
"""
import os
from app import create_app, db
from models.database import Product, Region, Price, Weather, Prediction, ModelMetrics

def init_database():
    """Initialize database with sample data"""
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("✓ Database tables created")
        
        # Add sample products
        products = [
            Product(name='白菜', category='蔬菜', unit='kg'),
            Product(name='番茄', category='蔬菜', unit='kg'),
            Product(name='黄瓜', category='蔬菜', unit='kg'),
            Product(name='苹果', category='水果', unit='kg'),
            Product(name='香蕉', category='水果', unit='kg'),
            Product(name='葡萄', category='水果', unit='kg'),
            Product(name='玉米', category='粮食', unit='kg'),
            Product(name='小麦', category='粮食', unit='kg'),
            Product(name='大米', category='粮食', unit='kg'),
            Product(name='猪肉', category='肉类', unit='kg'),
            Product(name='鸡肉', category='肉类', unit='kg'),
            Product(name='牛肉', category='肉类', unit='kg'),
        ]
        
        for product in products:
            if not Product.query.filter_by(name=product.name).first():
                db.session.add(product)
        
        print("✓ Sample products added")
        
        # Add sample regions
        regions = [
            Region(name='北京', province='北京市', latitude=39.9042, longitude=116.4074),
            Region(name='天津', province='天津市', latitude=39.0842, longitude=117.2010),
            Region(name='石家庄', province='河北省', latitude=37.8706, longitude=114.5149),
            Region(name='保定', province='河北省', latitude=38.8671, longitude=115.4826),
            Region(name='邯郸', province='河北省', latitude=36.6171, longitude=114.8857),
        ]
        
        for region in regions:
            if not Region.query.filter_by(name=region.name).first():
                db.session.add(region)
        
        print("✓ Sample regions added")
        
        db.session.commit()
        print("✓ Database initialization completed successfully!")

if __name__ == '__main__':
    init_database()

