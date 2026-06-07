"""
Performance tests
"""
import pytest
import time
import json
from app import create_app, db
from models.database import Product, Region, Price
from datetime import datetime, timedelta

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app('testing')
    
    with app.app_context():
        db.create_all()
        
        # Add test data
        products = [Product(name=f'产品{i}', category='蔬菜', unit='kg') for i in range(10)]
        regions = [Region(name=f'地区{i}', province='测试省', latitude=0, longitude=0) for i in range(5)]
        
        db.session.add_all(products)
        db.session.add_all(regions)
        db.session.commit()
        
        # Add price data
        for product in products:
            for region in regions:
                for day in range(365):
                    price = Price(
                        product_id=product.id,
                        region_id=region.id,
                        price=5.0 + (day % 10) * 0.1,
                        date=(datetime.now() - timedelta(days=day)).date(),
                        source='test'
                    )
                    db.session.add(price)
        
        db.session.commit()
        
        yield app
        
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

class TestPerformance:
    """Performance tests"""
    
    def test_get_products_performance(self, client):
        """Test getting products performance"""
        start = time.time()
        response = client.get('/api/data/products')
        elapsed = time.time() - start
        
        assert response.status_code == 200
        assert elapsed < 1.0  # Should complete in less than 1 second
    
    def test_get_prices_performance(self, client):
        """Test getting prices performance"""
        start = time.time()
        response = client.get('/api/data/prices')
        elapsed = time.time() - start
        
        assert response.status_code == 200
        assert elapsed < 2.0  # Should complete in less than 2 seconds
    
    def test_dashboard_statistics_performance(self, client):
        """Test dashboard statistics performance"""
        start = time.time()
        response = client.get('/api/dashboard/statistics')
        elapsed = time.time() - start
        
        assert response.status_code == 200
        assert elapsed < 1.0  # Should complete in less than 1 second
    
    def test_concurrent_requests(self, client):
        """Test handling concurrent requests"""
        import concurrent.futures
        
        def make_request():
            return client.get('/api/dashboard/statistics')
        
        start = time.time()
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_request) for _ in range(10)]
            results = [f.result() for f in concurrent.futures.as_completed(futures)]
        elapsed = time.time() - start
        
        assert all(r.status_code == 200 for r in results)
        assert elapsed < 5.0  # Should complete 10 requests in less than 5 seconds

class TestMemoryUsage:
    """Memory usage tests"""
    
    def test_large_dataset_handling(self, client):
        """Test handling large datasets"""
        import sys
        
        # Get large dataset
        response = client.get('/api/data/prices')
        assert response.status_code == 200
        
        # Check response size
        data = json.loads(response.data)
        size = sys.getsizeof(data)
        
        # Should be reasonable size (less than 10MB)
        assert size < 10 * 1024 * 1024

if __name__ == '__main__':
    pytest.main([__file__, '-v'])

