"""
Model training and management
"""
import numpy as np
import pandas as pd
import logging
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from models.ml_models import ModelFactory
from models.timeseries_models import ARIMAModel, ProphetModel
import pickle
import os

logger = logging.getLogger(__name__)

class ModelManager:
    """Manage model training and evaluation"""
    
    def __init__(self, model_dir: str = 'models/saved'):
        self.model_dir = model_dir
        self.models = {}
        
        # Create model directory if not exists
        if not os.path.exists(model_dir):
            os.makedirs(model_dir)
    
    def train_ml_model(self, X: np.ndarray, y: np.ndarray, 
                      model_type: str = 'xgboost', test_size: float = 0.2) -> dict:
        """
        Train machine learning model
        
        Args:
            X: Feature matrix
            y: Target vector
            model_type: Type of model
            test_size: Test set size
            
        Returns:
            Dictionary with training results
        """
        logger.info(f"Training {model_type} model")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        # Create and train model
        model = ModelFactory.create_model(model_type)
        model.train(X_train, y_train)
        
        # Evaluate
        metrics = model.evaluate(X_test, y_test)
        
        # Store model
        model_key = f"{model_type}_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}"
        self.models[model_key] = model
        
        # Save model
        self._save_model(model, model_key)
        
        logger.info(f"Model trained: {model_key}")
        logger.info(f"Metrics: {metrics}")
        
        return {
            'model_key': model_key,
            'model_type': model_type,
            'metrics': metrics,
            'train_size': len(X_train),
            'test_size': len(X_test)
        }
    
    def train_timeseries_model(self, data: pd.Series, model_type: str = 'arima') -> dict:
        """
        Train time series model
        
        Args:
            data: Time series data
            model_type: Type of model (arima or prophet)
            
        Returns:
            Dictionary with training results
        """
        logger.info(f"Training {model_type} model")
        
        if model_type == 'arima':
            model = ARIMAModel(order=(1, 1, 1))
            model.train(data)
        elif model_type == 'prophet':
            df = pd.DataFrame({
                'ds': pd.date_range(start='2020-01-01', periods=len(data)),
                'y': data.values
            })
            model = ProphetModel()
            model.train(df)
        else:
            raise ValueError(f"Unknown model type: {model_type}")
        
        # Store model
        model_key = f"{model_type}_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}"
        self.models[model_key] = model
        
        # Save model
        self._save_model(model, model_key)
        
        logger.info(f"Model trained: {model_key}")
        
        return {
            'model_key': model_key,
            'model_type': model_type,
            'data_size': len(data)
        }
    
    def _save_model(self, model, model_key: str):
        """Save model to disk"""
        try:
            model_path = os.path.join(self.model_dir, f"{model_key}.pkl")
            with open(model_path, 'wb') as f:
                pickle.dump(model, f)
            logger.info(f"Model saved: {model_path}")
        except Exception as e:
            logger.error(f"Error saving model: {str(e)}")
    
    def load_model(self, model_key: str):
        """Load model from disk"""
        try:
            model_path = os.path.join(self.model_dir, f"{model_key}.pkl")
            with open(model_path, 'rb') as f:
                model = pickle.load(f)
            self.models[model_key] = model
            logger.info(f"Model loaded: {model_key}")
            return model
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            return None
    
    def get_model(self, model_key: str):
        """Get model from memory or disk"""
        if model_key in self.models:
            return self.models[model_key]
        else:
            return self.load_model(model_key)
    
    def list_models(self) -> list:
        """List all saved models"""
        models = []
        for filename in os.listdir(self.model_dir):
            if filename.endswith('.pkl'):
                models.append(filename[:-4])
        return models

class HyperparameterTuner:
    """Hyperparameter tuning"""
    
    @staticmethod
    def tune_xgboost(X: np.ndarray, y: np.ndarray) -> dict:
        """
        Tune XGBoost hyperparameters
        
        Args:
            X: Feature matrix
            y: Target vector
            
        Returns:
            Best hyperparameters
        """
        from sklearn.model_selection import GridSearchCV
        import xgboost as xgb
        
        logger.info("Tuning XGBoost hyperparameters")
        
        param_grid = {
            'n_estimators': [50, 100, 200],
            'max_depth': [3, 5, 7],
            'learning_rate': [0.01, 0.1, 0.3],
            'subsample': [0.7, 0.8, 0.9]
        }
        
        model = xgb.XGBRegressor(random_state=42)
        
        grid_search = GridSearchCV(
            model, param_grid, cv=5, scoring='neg_mean_squared_error', n_jobs=-1
        )
        
        grid_search.fit(X, y)
        
        logger.info(f"Best parameters: {grid_search.best_params_}")
        logger.info(f"Best score: {grid_search.best_score_}")
        
        return grid_search.best_params_
    
    @staticmethod
    def tune_random_forest(X: np.ndarray, y: np.ndarray) -> dict:
        """
        Tune Random Forest hyperparameters
        
        Args:
            X: Feature matrix
            y: Target vector
            
        Returns:
            Best hyperparameters
        """
        from sklearn.model_selection import GridSearchCV
        from sklearn.ensemble import RandomForestRegressor
        
        logger.info("Tuning Random Forest hyperparameters")
        
        param_grid = {
            'n_estimators': [50, 100, 200],
            'max_depth': [10, 15, 20],
            'min_samples_split': [2, 5, 10],
            'min_samples_leaf': [1, 2, 4]
        }
        
        model = RandomForestRegressor(random_state=42, n_jobs=-1)
        
        grid_search = GridSearchCV(
            model, param_grid, cv=5, scoring='neg_mean_squared_error', n_jobs=-1
        )
        
        grid_search.fit(X, y)
        
        logger.info(f"Best parameters: {grid_search.best_params_}")
        logger.info(f"Best score: {grid_search.best_score_}")
        
        return grid_search.best_params_

