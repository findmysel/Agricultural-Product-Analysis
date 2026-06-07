"""
Time series models for price prediction
"""
import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from prophet import Prophet
import logging
from typing import Dict, Tuple

logger = logging.getLogger(__name__)

class ARIMAModel:
    """ARIMA model for time series forecasting"""
    
    def __init__(self, order: Tuple = (1, 1, 1)):
        self.order = order
        self.model = None
        self.fitted_model = None
    
    def train(self, data: pd.Series):
        """Train ARIMA model"""
        logger.info(f"Training ARIMA{self.order} model")
        try:
            self.fitted_model = ARIMA(data, order=self.order).fit()
            logger.info("ARIMA model trained successfully")
        except Exception as e:
            logger.error(f"Error training ARIMA model: {str(e)}")
            raise
    
    def predict(self, steps: int = 30) -> np.ndarray:
        """Make predictions"""
        if self.fitted_model is None:
            raise ValueError("Model must be trained before prediction")
        
        forecast = self.fitted_model.get_forecast(steps=steps)
        return forecast.predicted_mean.values
    
    def evaluate(self, test_data: pd.Series) -> Dict:
        """Evaluate model on test data"""
        from sklearn.metrics import mean_absolute_error, mean_squared_error
        
        predictions = self.predict(len(test_data))
        
        mae = mean_absolute_error(test_data, predictions)
        rmse = np.sqrt(mean_squared_error(test_data, predictions))
        mape = np.mean(np.abs((test_data - predictions) / test_data)) * 100
        
        return {
            'mae': mae,
            'rmse': rmse,
            'mape': mape
        }

class ProphetModel:
    """Facebook Prophet model for time series forecasting"""
    
    def __init__(self, yearly_seasonality: bool = True, 
                 weekly_seasonality: bool = True,
                 daily_seasonality: bool = False):
        self.yearly_seasonality = yearly_seasonality
        self.weekly_seasonality = weekly_seasonality
        self.daily_seasonality = daily_seasonality
        self.model = None
    
    def train(self, df: pd.DataFrame):
        """
        Train Prophet model
        
        Args:
            df: DataFrame with 'ds' (date) and 'y' (value) columns
        """
        logger.info("Training Prophet model")
        try:
            self.model = Prophet(
                yearly_seasonality=self.yearly_seasonality,
                weekly_seasonality=self.weekly_seasonality,
                daily_seasonality=self.daily_seasonality,
                interval_width=0.95
            )
            self.model.fit(df)
            logger.info("Prophet model trained successfully")
        except Exception as e:
            logger.error(f"Error training Prophet model: {str(e)}")
            raise
    
    def predict(self, periods: int = 30) -> pd.DataFrame:
        """Make predictions"""
        if self.model is None:
            raise ValueError("Model must be trained before prediction")
        
        future = self.model.make_future_dataframe(periods=periods)
        forecast = self.model.predict(future)
        
        return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(periods)
    
    def evaluate(self, test_df: pd.DataFrame) -> Dict:
        """Evaluate model on test data"""
        from sklearn.metrics import mean_absolute_error, mean_squared_error
        
        forecast = self.model.predict(test_df[['ds']])
        predictions = forecast['yhat'].values
        actual = test_df['y'].values
        
        mae = mean_absolute_error(actual, predictions)
        rmse = np.sqrt(mean_squared_error(actual, predictions))
        mape = np.mean(np.abs((actual - predictions) / actual)) * 100
        
        return {
            'mae': mae,
            'rmse': rmse,
            'mape': mape
        }

class TimeSeriesEnsemble:
    """Ensemble of time series models"""
    
    def __init__(self):
        self.arima_model = ARIMAModel()
        self.prophet_model = ProphetModel()
        self.weights = [0.5, 0.5]
    
    def train(self, data: pd.Series, df: pd.DataFrame = None):
        """Train all models"""
        logger.info("Training time series ensemble")
        
        # Train ARIMA
        self.arima_model.train(data)
        
        # Train Prophet
        if df is None:
            df = pd.DataFrame({
                'ds': pd.date_range(start='2020-01-01', periods=len(data)),
                'y': data.values
            })
        self.prophet_model.train(df)
        
        logger.info("Time series ensemble trained successfully")
    
    def predict(self, steps: int = 30) -> np.ndarray:
        """Make ensemble predictions"""
        arima_pred = self.arima_model.predict(steps)
        prophet_pred = self.prophet_model.predict(steps)['yhat'].values
        
        # Weighted average
        ensemble_pred = (self.weights[0] * arima_pred + 
                        self.weights[1] * prophet_pred)
        
        return ensemble_pred

