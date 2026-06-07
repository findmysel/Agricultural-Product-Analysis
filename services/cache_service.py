"""
Caching service for performance optimization
"""
import json
import logging
from datetime import timedelta
import redis
from config import Config

logger = logging.getLogger(__name__)

class CacheService:
    """Redis-based caching service"""
    
    def __init__(self):
        try:
            self.redis_client = redis.from_url(Config.REDIS_URL)
            self.redis_client.ping()
            logger.info("Redis connection established")
        except Exception as e:
            logger.warning(f"Redis connection failed: {str(e)}")
            self.redis_client = None
    
    def get(self, key: str):
        """Get value from cache"""
        if not self.redis_client:
            return None
        
        try:
            value = self.redis_client.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            logger.error(f"Error getting cache: {str(e)}")
            return None
    
    def set(self, key: str, value, ttl: int = 3600):
        """Set value in cache"""
        if not self.redis_client:
            return False
        
        try:
            self.redis_client.setex(
                key,
                ttl,
                json.dumps(value, default=str)
            )
            return True
        except Exception as e:
            logger.error(f"Error setting cache: {str(e)}")
            return False
    
    def delete(self, key: str):
        """Delete value from cache"""
        if not self.redis_client:
            return False
        
        try:
            self.redis_client.delete(key)
            return True
        except Exception as e:
            logger.error(f"Error deleting cache: {str(e)}")
            return False
    
    def clear_pattern(self, pattern: str):
        """Clear cache by pattern"""
        if not self.redis_client:
            return False
        
        try:
            keys = self.redis_client.keys(pattern)
            if keys:
                self.redis_client.delete(*keys)
            return True
        except Exception as e:
            logger.error(f"Error clearing cache: {str(e)}")
            return False
    
    def cache_predictions(self, product_id: int, region_id: int, predictions: list):
        """Cache predictions"""
        key = f"predictions:{product_id}:{region_id}"
        return self.set(key, predictions, ttl=3600)
    
    def get_cached_predictions(self, product_id: int, region_id: int):
        """Get cached predictions"""
        key = f"predictions:{product_id}:{region_id}"
        return self.get(key)
    
    def cache_statistics(self, product_id: int, region_id: int, stats: dict):
        """Cache statistics"""
        key = f"stats:{product_id}:{region_id}"
        return self.set(key, stats, ttl=86400)
    
    def get_cached_statistics(self, product_id: int, region_id: int):
        """Get cached statistics"""
        key = f"stats:{product_id}:{region_id}"
        return self.get(key)

# Global cache service instance
cache_service = CacheService()

