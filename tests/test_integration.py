"""
Integration tests for the system
"""
import pytest
import json
from datetime import datetime, timedelta
from app import create_app, db
from models.database import Product, Region, Price, Weather, Prediction

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app('testing')
    
    with app.app_context():
        db.create_all()
        
        # Add test data
        product = Product(name='测试蔬菜', category='蔬菜', unit='kg')
        region = Region(name='测试地区', province='测试省', latitude=0, longitude=0)
        
        db.session.add(product)
        db.session.add(region)
        db.session.commit()
        
        yield app
        
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

class TestDataFlow:
    """Test complete data flow"""
    
    def test_create_and_retrieve_product(self, client):
        """Test creating and retrieving product"""
        # Create product
        data = {
            'name': '新产品',
            'category': '蔬菜',
            'unit': 'kg'
        }
        response = client.post('/api/data/products',
                              data=json.dumps(data),
                              content_type='application/json')
        assert response.status_code == 201
        
        # Retrieve products
        response = client.get('/api/data/products')
        assert response.status_code == 200
        products = json.loads(response.data)
        assert len(products) > 0
    
    def test_create_and_retrieve_region(self, client):
        """Test creating and retrieving region"""
        # Create region
        data = {
            'name': '新地区',
            'province': '新省',
            'latitude': 39.9,
            'longitude': 116.4
        }
        response = client.post('/api/data/regions',
                              data=json.dumps(data),
                              content_type='application/json')
        assert response.status_code == 201
        
        # Retrieve regions
        response = client.get('/api/data/regions')
        assert response.status_code == 200
        regions = json.loads(response.data)
        assert len(regions) > 0
    
    def test_create_and_retrieve_price(self, client):
        """Test creating and retrieving price"""
        # Get test product and region
        products = client.get('/api/data/products')
        regions = client.get('/api/data/regions')
        
        product_id = json.loads(products.data)[0]['id']
        region_id = json.loads(regions.data)[0]['id']
        
        # Create price
        data = {
            'product_id': product_id,
            'region_id': region_id,
            'price': 5.5,
            'date': datetime.now().date().isoformat(),
            'source': 'test'
        }
        response = client.post('/api/data/prices',
                              data=json.dumps(data),
                              content_type='application/json')
        assert response.status_code == 201
        
        # Retrieve prices
        response = client.get('/api/data/prices')
        assert response.status_code == 200
        prices = json.loads(response.data)
        assert len(prices) > 0

class TestDashboard:
    """Test dashboard endpoints"""
    
    def test_get_statistics(self, client):
        """Test getting statistics"""
        response = client.get('/api/dashboard/statistics')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'totalProducts' in data
        assert 'totalRegions' in data
    
    def test_get_system_status(self, client):
        """Test getting system status"""
        response = client.get('/api/dashboard/system-status')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'

class TestPrediction:
    """Test prediction endpoints"""
    
    def test_make_prediction(self, client):
        """Test making prediction"""
        # Get test product and region
        products = client.get('/api/data/products')
        regions = client.get('/api/data/regions')
        
        product_id = json.loads(products.data)[0]['id']
        region_id = json.loads(regions.data)[0]['id']
        
        # Make prediction
        data = {
            'product_id': product_id,
            'region_id': region_id,
            'days_ahead': 7
        }
        response = client.post('/api/prediction/predict',
                              data=json.dumps(data),
                              content_type='application/json')
        
        # Should return 200 or 400 (if model not trained)
        assert response.status_code in [200, 400]

class TestAnalysis:
    """Test analysis endpoints"""
    
    def test_get_statistics(self, client):
        """Test getting analysis statistics"""
        response = client.get('/api/analysis/statistics')
        assert response.status_code in [200, 400]

class TestErrorHandling:
    """Test error handling"""
    
    def test_invalid_product_id(self, client):
        """Test invalid product ID"""
        response = client.get('/api/data/products/99999')
        assert response.status_code == 404
    
    def test_invalid_json(self, client):
        """Test invalid JSON"""
        response = client.post('/api/data/products',
                              data='invalid json',
                              content_type='application/json')
        assert response.status_code == 400

if __name__ == '__main__':
    pytest.main([__file__, '-v'])

