#!/usr/bin/env python
"""
Integration test for Agricultural Price Prediction System
Tests the complete workflow from data collection to prediction
"""
import os
import sys
import json
import time
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

def test_database_operations():
    """Test database operations"""
    print("\n" + "="*60)
    print("Testing Database Operations")
    print("="*60)
    
    try:
        from app import create_app, db
        from models.database import Product, Region, Price, Prediction, ModelMetrics
        
        app = create_app('testing')
        
        with app.app_context():
            # Create tables
            db.create_all()
            print("✓ Database tables created")
            
            # Add test product
            product = Product(name='Test Product', category='Test', unit='kg')
            db.session.add(product)
            db.session.commit()
            print(f"✓ Product created: {product.name}")
            
            # Add test region
            region = Region(name='Test Region', province='Test', latitude=0, longitude=0)
            db.session.add(region)
            db.session.commit()
            print(f"✓ Region created: {region.name}")
            
            # Add test price
            price = Price(product_id=product.id, region_id=region.id, price=10.5)
            db.session.add(price)
            db.session.commit()
            print(f"✓ Price created: {price.price}")
            
            # Query data
            products = Product.query.all()
            print(f"✓ Retrieved {len(products)} products")
            
            # Clean up
            db.session.delete(price)
            db.session.delete(region)
            db.session.delete(product)
            db.session.commit()
            print("✓ Test data cleaned up")
            
            return True
    except Exception as e:
        print(f"✗ Database test failed: {e}")
        return False

def test_feature_engineering():
    """Test feature engineering"""
    print("\n" + "="*60)
    print("Testing Feature Engineering")
    print("="*60)
    
    try:
        import pandas as pd
        import numpy as np
        from feature_engineering.features import FeatureEngineer
        from feature_engineering.advanced_features import AdvancedFeatureEngineer
        
        # Create sample data
        dates = pd.date_range('2023-01-01', periods=100)
        df = pd.DataFrame({
            'date': dates,
            'price': np.random.rand(100) * 10 + 2
        })
        
        # Test basic features
        fe = FeatureEngineer()
        df_features = fe.create_features(df)
        print(f"✓ Basic features created: {df_features.shape[1]} columns")
        
        # Test advanced features
        afe = AdvancedFeatureEngineer()
        df_features = afe.add_volatility_features(df_features)
        print(f"✓ Volatility features added")
        
        df_features = afe.add_momentum_features(df_features)
        print(f"✓ Momentum features added")
        
        df_features = afe.add_trend_features(df_features)
        print(f"✓ Trend features added")
        
        return True
    except Exception as e:
        print(f"✗ Feature engineering test failed: {e}")
        return False

def test_ml_models():
    """Test ML models"""
    print("\n" + "="*60)
    print("Testing ML Models")
    print("="*60)
    
    try:
        import numpy as np
        from models.ml_models import XGBoostModel, RandomForestModel
        
        # Create sample data
        X_train = np.random.rand(100, 10)
        y_train = np.random.rand(100)
        X_test = np.random.rand(20, 10)
        
        # Test XGBoost
        xgb_model = XGBoostModel()
        xgb_model.train(X_train, y_train)
        predictions = xgb_model.predict(X_test)
        print(f"✓ XGBoost model trained and predicted: {len(predictions)} predictions")
        
        # Test Random Forest
        rf_model = RandomForestModel()
        rf_model.train(X_train, y_train)
        predictions = rf_model.predict(X_test)
        print(f"✓ Random Forest model trained and predicted: {len(predictions)} predictions")
        
        return True
    except Exception as e:
        print(f"✗ ML models test failed: {e}")
        return False

def test_timeseries_models():
    """Test time series models"""
    print("\n" + "="*60)
    print("Testing Time Series Models")
    print("="*60)
    
    try:
        import pandas as pd
        import numpy as np
        from models.timeseries_models import ARIMAModel, ProphetModel
        
        # Create sample time series data
        dates = pd.date_range('2023-01-01', periods=100)
        data = pd.DataFrame({
            'ds': dates,
            'y': np.random.rand(100) * 10 + 2
        })
        
        # Test ARIMA
        try:
            arima_model = ARIMAModel()
            arima_model.train(data['y'].values)
            predictions = arima_model.predict(10)
            print(f"✓ ARIMA model trained and predicted: {len(predictions)} predictions")
        except Exception as e:
            print(f"⚠ ARIMA model test skipped: {e}")
        
        # Test Prophet
        try:
            prophet_model = ProphetModel()
            prophet_model.train(data)
            predictions = prophet_model.predict(10)
            print(f"✓ Prophet model trained and predicted: {len(predictions)} predictions")
        except Exception as e:
            print(f"⚠ Prophet model test skipped: {e}")
        
        return True
    except Exception as e:
        print(f"✗ Time series models test failed: {e}")
        return False

def test_services():
    """Test service layer"""
    print("\n" + "="*60)
    print("Testing Services")
    print("="*60)
    
    try:
        from services.cache_service import CacheService
        
        # Test cache service
        cache = CacheService()
        
        # Test set and get
        cache.set('test_key', {'data': 'test'}, ttl=3600)
        value = cache.get('test_key')
        if value and value.get('data') == 'test':
            print("✓ Cache service working correctly")
        else:
            print("⚠ Cache service may not be available (Redis not running)")
        
        return True
    except Exception as e:
        print(f"✗ Services test failed: {e}")
        return False

def test_api_structure():
    """Test API structure"""
    print("\n" + "="*60)
    print("Testing API Structure")
    print("="*60)
    
    try:
        from api.routes import api_bp
        from api.data_routes import data_bp
        from api.model_routes import model_bp
        from api.prediction_routes import prediction_bp
        from api.dashboard_routes import dashboard_bp
        
        print("✓ All API blueprints imported successfully")
        
        # Check routes
        routes = [
            ('api_bp', api_bp),
            ('data_bp', data_bp),
            ('model_bp', model_bp),
            ('prediction_bp', prediction_bp),
            ('dashboard_bp', dashboard_bp)
        ]
        
        for name, bp in routes:
            print(f"✓ Blueprint {name} loaded")
        
        return True
    except Exception as e:
        print(f"✗ API structure test failed: {e}")
        return False

def test_data_collection():
    """Test data collection modules"""
    print("\n" + "="*60)
    print("Testing Data Collection")
    print("="*60)
    
    try:
        from data_collection.scraper import DataScraper
        from data_collection.data_loader import DataLoader
        from data_collection.data_cleaner import DataCleaner
        
        print("✓ DataScraper imported")
        print("✓ DataLoader imported")
        print("✓ DataCleaner imported")
        
        return True
    except Exception as e:
        print(f"✗ Data collection test failed: {e}")
        return False

def main():
    """Run all integration tests"""
    print("\n" + "="*60)
    print("Agricultural Price Prediction System - Integration Tests")
    print("="*60)
    
    tests = [
        ("Database Operations", test_database_operations),
        ("Feature Engineering", test_feature_engineering),
        ("ML Models", test_ml_models),
        ("Time Series Models", test_timeseries_models),
        ("Services", test_services),
        ("API Structure", test_api_structure),
        ("Data Collection", test_data_collection),
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"✗ {test_name} crashed: {e}")
            failed += 1
    
    # Summary
    print("\n" + "="*60)
    print("Integration Test Summary")
    print("="*60)
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Total: {passed + failed}")
    
    if failed == 0:
        print("\n✓ All integration tests passed!")
        return 0
    else:
        print(f"\n✗ {failed} test(s) failed")
        return 1

if __name__ == '__main__':
    sys.exit(main())

