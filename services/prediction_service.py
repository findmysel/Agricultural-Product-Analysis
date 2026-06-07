"""
Prediction service layer
"""
import logging
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from app import db
from models.database import Product, Region, Price, Prediction
from models.model_manager import ModelManager
from data_collection.data_loader import DataExporter
from feature_engineering.features import FeatureEngineer

logger = logging.getLogger(__name__)

class PredictionService:
    """Service for making predictions"""

    def __init__(self, db_instance=None):
        self.model_manager = ModelManager()
        self.feature_engineer = FeatureEngineer()
        self.data_exporter = DataExporter()
        self.db = db_instance or db
    
    def predict_price(self, product_id: int, region_id: int, 
                     days_ahead: int = 30, model_key: str = None) -> list:
        """
        Predict future prices
        
        Args:
            product_id: Product ID
            region_id: Region ID
            days_ahead: Number of days to predict
            model_key: Model key to use
            
        Returns:
            List of predictions
        """
        try:
            logger.info(f"Predicting prices for product {product_id}, region {region_id}")
            
            # Get historical data
            df = self.data_exporter.export_prices(product_id, region_id, days=365)
            
            if df.empty:
                logger.warning("No historical data available")
                return []
            
            # Create features
            df = self.feature_engineer.create_features(df)
            
            # Get model
            if model_key:
                model = self.model_manager.get_model(model_key)
            else:
                # Use default model
                model = self.model_manager.get_model('xgboost_latest')
            
            if model is None:
                logger.error("Model not found")
                return []
            
            # Prepare data for prediction
            X = df.drop(['date', 'price'], axis=1).values
            
            # Make predictions
            predictions = []
            for i in range(days_ahead):
                pred = model.predict(X[-1:])
                predictions.append({
                    'date': (datetime.now() + timedelta(days=i+1)).date().isoformat(),
                    'predicted_price': float(pred[0]),
                    'confidence': 0.85
                })
            
            # Save predictions to database
            for pred in predictions:
                prediction = Prediction(
                    product_id=product_id,
                    region_id=region_id,
                    predicted_price=pred['predicted_price'],
                    prediction_date=datetime.fromisoformat(pred['date']).date(),
                    model_name=model_key or 'default',
                    confidence=pred['confidence']
                )
                db.session.add(prediction)
            
            db.session.commit()
            
            logger.info(f"Generated {len(predictions)} predictions")
            return predictions
            
        except Exception as e:
            logger.error(f"Error predicting prices: {str(e)}")
            db.session.rollback()
            return []
    
    def batch_predict(self, product_ids: list = None, region_ids: list = None) -> dict:
        """
        Batch predict for multiple products and regions
        
        Args:
            product_ids: List of product IDs
            region_ids: List of region IDs
            
        Returns:
            Dictionary with predictions
        """
        try:
            if not product_ids:
                product_ids = [p.id for p in Product.query.all()]
            if not region_ids:
                region_ids = [r.id for r in Region.query.all()]
            
            results = {}
            
            for product_id in product_ids:
                for region_id in region_ids:
                    key = f"{product_id}_{region_id}"
                    predictions = self.predict_price(product_id, region_id)
                    results[key] = predictions
            
            logger.info(f"Batch prediction completed: {len(results)} combinations")
            return results
            
        except Exception as e:
            logger.error(f"Error in batch prediction: {str(e)}")
            return {}

class AnalysisService:
    """Service for data analysis"""
    
    def __init__(self):
        self.data_exporter = DataExporter()
    
    def get_price_statistics(self, product_id: int = None, 
                            region_id: int = None, days: int = 365) -> dict:
        """
        Get price statistics
        
        Args:
            product_id: Product ID
            region_id: Region ID
            days: Number of days
            
        Returns:
            Dictionary with statistics
        """
        try:
            df = self.data_exporter.export_prices(product_id, region_id, days)
            
            if df.empty:
                return {}
            
            stats = {
                'mean': float(df['price'].mean()),
                'median': float(df['price'].median()),
                'std': float(df['price'].std()),
                'min': float(df['price'].min()),
                'max': float(df['price'].max()),
                'count': len(df)
            }
            
            return stats
            
        except Exception as e:
            logger.error(f"Error calculating statistics: {str(e)}")
            return {}
    
    def get_price_trend(self, product_id: int, region_id: int, 
                       days: int = 90) -> list:
        """
        Get price trend
        
        Args:
            product_id: Product ID
            region_id: Region ID
            days: Number of days
            
        Returns:
            List of trend data
        """
        try:
            df = self.data_exporter.export_prices(product_id, region_id, days)
            
            if df.empty:
                return []
            
            trend = []
            for _, row in df.iterrows():
                trend.append({
                    'date': row['date'].isoformat(),
                    'price': float(row['price'])
                })
            
            return trend
            
        except Exception as e:
            logger.error(f"Error getting trend: {str(e)}")
            return []
    
    def compare_regions(self, product_id: int, days: int = 90) -> dict:
        """
        Compare prices across regions
        
        Args:
            product_id: Product ID
            days: Number of days
            
        Returns:
            Dictionary with comparison data
        """
        try:
            regions = Region.query.all()
            comparison = {}
            
            for region in regions:
                df = self.data_exporter.export_prices(product_id, region.id, days)
                if not df.empty:
                    comparison[region.name] = {
                        'mean': float(df['price'].mean()),
                        'min': float(df['price'].min()),
                        'max': float(df['price'].max())
                    }
            
            return comparison
            
        except Exception as e:
            logger.error(f"Error comparing regions: {str(e)}")
            return {}

