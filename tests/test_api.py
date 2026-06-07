"""
API tests
"""
import pytest
import json
from app import create_app, db

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app('testing')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

class TestHealthCheck:
    """Test health check endpoint"""
    
    def test_health_check(self, client):
        """Test health check"""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'

class TestSystemInfo:
    """Test system info endpoint"""
    
    def test_system_info(self, client):
        """Test system info"""
        response = client.get('/api/info')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'name' in data
        assert 'version' in data

class TestDataAPI:
    """Test data management API"""
    
    def test_get_products(self, client):
        """Test get products"""
        response = client.get('/api/data/products')
        assert response.status_code == 200
    
    def test_create_product(self, client):
        """Test create product"""
        data = {
            'name': '测试蔬菜',
            'category': '蔬菜',
            'unit': 'kg'
        }
        response = client.post('/api/data/products', 
                              data=json.dumps(data),
                              content_type='application/json')
        assert response.status_code == 201

class TestModelAPI:
    """Test model management API"""
    
    def test_list_models(self, client):
        """Test list models"""
        response = client.get('/api/model/models')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'available_models' in data

if __name__ == '__main__':
    pytest.main([__file__, '-v'])

