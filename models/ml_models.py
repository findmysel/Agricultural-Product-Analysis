"""
Machine learning models for price prediction
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
import xgboost as xgb
import logging
from typing import Tuple, Dict

logger = logging.getLogger(__name__)

class BaseModel:
    """Base model class"""
    
    def __init__(self, name: str):
        self.name = name
        self.model = None
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X: np.ndarray, y: np.ndarray):
        """Train the model"""
        raise NotImplementedError
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        raise NotImplementedError
    
    def evaluate(self, X: np.ndarray, y: np.ndarray) -> Dict:
        """Evaluate model performance"""
        from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
        
        predictions = self.predict(X)
        
        mae = mean_absolute_error(y, predictions)
        rmse = np.sqrt(mean_squared_error(y, predictions))
        mape = np.mean(np.abs((y - predictions) / y)) * 100
        r2 = r2_score(y, predictions)
        
        return {
            'mae': mae,
            'rmse': rmse,
            'mape': mape,
            'r2': r2
        }

class XGBoostModel(BaseModel):
    """XGBoost regression model"""
    
    def __init__(self, name: str = 'xgboost'):
        super().__init__(name)
        self.model = xgb.XGBRegressor(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.1,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42
        )
    
    def train(self, X: np.ndarray, y: np.ndarray):
        """Train XGBoost model"""
        logger.info(f"Training {self.name} model")
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled, y)
        self.is_trained = True
        logger.info(f"{self.name} model trained successfully")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)

class RandomForestModel(BaseModel):
    """Random Forest regression model"""
    
    def __init__(self, name: str = 'random_forest'):
        super().__init__(name)
        self.model = RandomForestRegressor(
            n_estimators=100,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )
    
    def train(self, X: np.ndarray, y: np.ndarray):
        """Train Random Forest model"""
        logger.info(f"Training {self.name} model")
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled, y)
        self.is_trained = True
        logger.info(f"{self.name} model trained successfully")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)

class EnsembleModel(BaseModel):
    """Ensemble model combining multiple models"""
    
    def __init__(self, models: list = None, weights: list = None):
        super().__init__('ensemble')
        self.models = models or [
            XGBoostModel('xgboost'),
            RandomForestModel('random_forest')
        ]
        self.weights = weights or [0.6, 0.4]
    
    def train(self, X: np.ndarray, y: np.ndarray):
        """Train all models"""
        logger.info("Training ensemble model")
        for model in self.models:
            model.train(X, y)
        self.is_trained = True
        logger.info("Ensemble model trained successfully")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make ensemble predictions"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        predictions = np.zeros(len(X))
        for model, weight in zip(self.models, self.weights):
            predictions += weight * model.predict(X)
        
        return predictions

class ModelFactory:
    """Factory for creating models"""
    
    @staticmethod
    def create_model(model_type: str = 'xgboost') -> BaseModel:
        """Create a model instance"""
        if model_type == 'xgboost':
            return XGBoostModel()
        elif model_type == 'random_forest':
            return RandomForestModel()
        elif model_type == 'ensemble':
            return EnsembleModel()
        else:
            raise ValueError(f"Unknown model type: {model_type}")

