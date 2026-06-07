"""
Data loading and storage module
"""
import pandas as pd
import logging
from datetime import datetime, timedelta
from app import db
from models.database import Product, Region, Price, Weather

logger = logging.getLogger(__name__)

class DataLoader:
    """Load and store data in database"""
    
    @staticmethod
    def load_prices(prices_data: list) -> int:
        """
        Load price data into database
        
        Args:
            prices_data: List of price records
            
        Returns:
            Number of records loaded
        """
        count = 0
        try:
            for record in prices_data:
                # Find product and region
                product = Product.query.filter_by(name=record['product']).first()
                region = Region.query.filter_by(name=record['region']).first()
                
                if not product or not region:
                    logger.warning(f"Product or region not found: {record}")
                    continue
                
                # Check if price already exists
                existing = Price.query.filter_by(
                    product_id=product.id,
                    region_id=region.id,
                    date=record['date']
                ).first()
                
                if not existing:
                    price = Price(
                        product_id=product.id,
                        region_id=region.id,
                        price=record['price'],
                        date=record['date'],
                        source=record.get('source', 'unknown')
                    )
                    db.session.add(price)
                    count += 1
            
            db.session.commit()
            logger.info(f"Loaded {count} price records")
            return count
            
        except Exception as e:
            logger.error(f"Error loading prices: {str(e)}")
            db.session.rollback()
            return 0
    
    @staticmethod
    def load_weather(weather_data: list) -> int:
        """
        Load weather data into database
        
        Args:
            weather_data: List of weather records
            
        Returns:
            Number of records loaded
        """
        count = 0
        try:
            for record in weather_data:
                # Find region
                region = Region.query.filter_by(name=record['region']).first()
                
                if not region:
                    logger.warning(f"Region not found: {record['region']}")
                    continue
                
                # Check if weather already exists
                existing = Weather.query.filter_by(
                    region_id=region.id,
                    date=record['date']
                ).first()
                
                if not existing:
                    weather = Weather(
                        region_id=region.id,
                        date=record['date'],
                        temperature=record.get('temperature'),
                        humidity=record.get('humidity'),
                        precipitation=record.get('precipitation'),
                        wind_speed=record.get('wind_speed')
                    )
                    db.session.add(weather)
                    count += 1
            
            db.session.commit()
            logger.info(f"Loaded {count} weather records")
            return count
            
        except Exception as e:
            logger.error(f"Error loading weather: {str(e)}")
            db.session.rollback()
            return 0

class DataExporter:
    """Export data from database"""
    
    @staticmethod
    def export_prices(product_id: int = None, region_id: int = None, 
                     days: int = 365) -> pd.DataFrame:
        """
        Export price data as DataFrame
        
        Args:
            product_id: Filter by product
            region_id: Filter by region
            days: Number of days to export
            
        Returns:
            DataFrame with price data
        """
        try:
            query = Price.query
            
            if product_id:
                query = query.filter_by(product_id=product_id)
            if region_id:
                query = query.filter_by(region_id=region_id)
            
            # Filter by date range
            start_date = datetime.now() - timedelta(days=days)
            query = query.filter(Price.date >= start_date.date())
            
            prices = query.order_by(Price.date).all()
            
            data = []
            for price in prices:
                data.append({
                    'date': price.date,
                    'product': price.product.name,
                    'region': price.region.name,
                    'price': price.price,
                    'source': price.source
                })
            
            return pd.DataFrame(data)
            
        except Exception as e:
            logger.error(f"Error exporting prices: {str(e)}")
            return pd.DataFrame()
    
    @staticmethod
    def export_weather(region_id: int = None, days: int = 365) -> pd.DataFrame:
        """
        Export weather data as DataFrame
        
        Args:
            region_id: Filter by region
            days: Number of days to export
            
        Returns:
            DataFrame with weather data
        """
        try:
            query = Weather.query
            
            if region_id:
                query = query.filter_by(region_id=region_id)
            
            # Filter by date range
            start_date = datetime.now() - timedelta(days=days)
            query = query.filter(Weather.date >= start_date.date())
            
            weather = query.order_by(Weather.date).all()
            
            data = []
            for w in weather:
                data.append({
                    'date': w.date,
                    'region': w.region.name,
                    'temperature': w.temperature,
                    'humidity': w.humidity,
                    'precipitation': w.precipitation,
                    'wind_speed': w.wind_speed
                })
            
            return pd.DataFrame(data)
            
        except Exception as e:
            logger.error(f"Error exporting weather: {str(e)}")
            return pd.DataFrame()

