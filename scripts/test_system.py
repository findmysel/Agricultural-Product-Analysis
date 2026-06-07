#!/usr/bin/env python
"""
System integration test script
Tests all major components of the Agricultural Price Prediction System
"""
import os
import sys
import json
import requests
import time
from pathlib import Path

# Color codes
class Colors:
    OKGREEN = '\033[92m'
    FAIL = '\033[91m'
    OKCYAN = '\033[96m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_test(name):
    print(f"\n{Colors.OKCYAN}{'='*60}{Colors.ENDC}")
    print(f"{Colors.OKCYAN}{Colors.BOLD}Testing: {name}{Colors.ENDC}")
    print(f"{Colors.OKCYAN}{'='*60}{Colors.ENDC}")

def print_pass(msg):
    print(f"{Colors.OKGREEN}✓ {msg}{Colors.ENDC}")

def print_fail(msg):
    print(f"{Colors.FAIL}✗ {msg}{Colors.ENDC}")

def test_imports():
    """Test if all required packages can be imported"""
    print_test("Package Imports")
    
    packages = [
        ('flask', 'Flask'),
        ('sqlalchemy', 'SQLAlchemy'),
        ('pandas', 'Pandas'),
        ('numpy', 'NumPy'),
        ('sklearn', 'scikit-learn'),
        ('xgboost', 'XGBoost'),
    ]
    
    for package, name in packages:
        try:
            __import__(package)
            print_pass(f"{name} imported successfully")
        except ImportError as e:
            print_fail(f"Failed to import {name}: {e}")
            return False
    
    return True

def test_config():
    """Test configuration loading"""
    print_test("Configuration Loading")
    
    try:
        from config import config, DevelopmentConfig
        print_pass("Configuration module loaded")
        
        dev_config = DevelopmentConfig()
        print_pass(f"Database URI: {dev_config.SQLALCHEMY_DATABASE_URI[:50]}...")
        print_pass(f"Redis URL: {dev_config.REDIS_URL}")
        
        return True
    except Exception as e:
        print_fail(f"Configuration loading failed: {e}")
        return False

def test_database_models():
    """Test database models"""
    print_test("Database Models")
    
    try:
        from models.database import Product, Region, Price, Weather, Prediction, ModelMetrics
        print_pass("All database models imported successfully")
        
        # Check model attributes
        product = Product(name='Test', category='Test', unit='kg')
        print_pass(f"Product model created: {product.name}")
        
        region = Region(name='Test', province='Test', latitude=0, longitude=0)
        print_pass(f"Region model created: {region.name}")
        
        return True
    except Exception as e:
        print_fail(f"Database models test failed: {e}")
        return False

def test_ml_models():
    """Test ML models"""
    print_test("Machine Learning Models")
    
    try:
        from models.ml_models import XGBoostModel, RandomForestModel, EnsembleModel
        print_pass("ML models imported successfully")
        
        from models.timeseries_models import ARIMAModel, ProphetModel
        print_pass("Time series models imported successfully")
        
        return True
    except Exception as e:
        print_fail(f"ML models test failed: {e}")
        return False

def test_feature_engineering():
    """Test feature engineering"""
    print_test("Feature Engineering")
    
    try:
        from feature_engineering.features import FeatureEngineer
        from feature_engineering.advanced_features import AdvancedFeatureEngineer
        print_pass("Feature engineering modules imported successfully")
        
        import pandas as pd
        import numpy as np
        
        # Create sample data
        dates = pd.date_range('2023-01-01', periods=100)
        df = pd.DataFrame({
            'date': dates,
            'price': np.random.rand(100) * 10 + 2
        })
        
        fe = FeatureEngineer()
        df_features = fe.create_features(df)
        print_pass(f"Features created: {df_features.shape[1]} columns")
        
        return True
    except Exception as e:
        print_fail(f"Feature engineering test failed: {e}")
        return False

def test_api_endpoints():
    """Test API endpoints"""
    print_test("API Endpoints")
    
    base_url = "http://localhost:5000/api"
    
    endpoints = [
        ('GET', '/data/products', 'Get products'),
        ('GET', '/data/regions', 'Get regions'),
        ('GET', '/dashboard/statistics', 'Get statistics'),
    ]
    
    for method, endpoint, description in endpoints:
        try:
            url = base_url + endpoint
            if method == 'GET':
                response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                print_pass(f"{description}: {response.status_code}")
            else:
                print_fail(f"{description}: {response.status_code}")
        except requests.exceptions.ConnectionError:
            print_fail(f"Cannot connect to API at {base_url}")
            return False
        except Exception as e:
            print_fail(f"{description} failed: {e}")
            return False
    
    return True

def test_services():
    """Test service modules"""
    print_test("Service Modules")
    
    try:
        from services.prediction_service import PredictionService
        print_pass("PredictionService imported successfully")
        
        from services.cache_service import CacheService
        print_pass("CacheService imported successfully")
        
        return True
    except Exception as e:
        print_fail(f"Service modules test failed: {e}")
        return False

def test_data_collection():
    """Test data collection modules"""
    print_test("Data Collection Modules")
    
    try:
        from data_collection.scraper import DataScraper
        print_pass("DataScraper imported successfully")
        
        from data_collection.data_loader import DataLoader
        print_pass("DataLoader imported successfully")
        
        from data_collection.data_cleaner import DataCleaner
        print_pass("DataCleaner imported successfully")
        
        return True
    except Exception as e:
        print_fail(f"Data collection modules test failed: {e}")
        return False

def test_frontend_files():
    """Test frontend files exist"""
    print_test("Frontend Files")
    
    frontend_files = [
        'frontend/package.json',
        'frontend/vite.config.js',
        'frontend/index.html',
        'frontend/src/main.js',
        'frontend/src/App.vue',
        'frontend/src/router/index.js',
    ]
    
    for file_path in frontend_files:
        if Path(file_path).exists():
            print_pass(f"Found: {file_path}")
        else:
            print_fail(f"Missing: {file_path}")
            return False
    
    return True

def test_backend_files():
    """Test backend files exist"""
    print_test("Backend Files")
    
    backend_files = [
        'app.py',
        'config.py',
        'init_db.py',
        'requirements.txt',
        'api/routes.py',
        'models/database.py',
        'services/prediction_service.py',
    ]
    
    for file_path in backend_files:
        if Path(file_path).exists():
            print_pass(f"Found: {file_path}")
        else:
            print_fail(f"Missing: {file_path}")
            return False
    
    return True

def main():
    """Run all tests"""
    print(f"\n{Colors.BOLD}{'='*60}{Colors.ENDC}")
    print(f"{Colors.BOLD}Agricultural Price Prediction System - Test Suite{Colors.ENDC}")
    print(f"{Colors.BOLD}{'='*60}{Colors.ENDC}")
    
    tests = [
        test_imports,
        test_config,
        test_database_models,
        test_ml_models,
        test_feature_engineering,
        test_services,
        test_data_collection,
        test_backend_files,
        test_frontend_files,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print_fail(f"Test {test.__name__} crashed: {e}")
            failed += 1
    
    # Summary
    print(f"\n{Colors.BOLD}{'='*60}{Colors.ENDC}")
    print(f"{Colors.BOLD}Test Summary{Colors.ENDC}")
    print(f"{Colors.BOLD}{'='*60}{Colors.ENDC}")
    print(f"{Colors.OKGREEN}Passed: {passed}{Colors.ENDC}")
    print(f"{Colors.FAIL}Failed: {failed}{Colors.ENDC}")
    print(f"Total: {passed + failed}")
    
    if failed == 0:
        print(f"\n{Colors.OKGREEN}{Colors.BOLD}All tests passed! ✓{Colors.ENDC}")
        return 0
    else:
        print(f"\n{Colors.FAIL}{Colors.BOLD}Some tests failed! ✗{Colors.ENDC}")
        return 1

if __name__ == '__main__':
    sys.exit(main())

