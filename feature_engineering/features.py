"""
Feature engineering module for price prediction
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class FeatureEngineer:
    """Feature engineering for agricultural price prediction"""
    
    def __init__(self):
        self.holidays = self._get_holidays()
    
    def _get_holidays(self) -> list:
        """Get Chinese holidays"""
        return [
            (1, 1),    # New Year
            (2, 10),   # Spring Festival
            (4, 4),    # Qingming Festival
            (5, 1),    # Labor Day
            (6, 10),   # Dragon Boat Festival
            (9, 15),   # Mid-Autumn Festival
            (10, 1),   # National Day
        ]
    
    def create_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Create all features for the model
        
        Args:
            df: DataFrame with date and price columns
            
        Returns:
            DataFrame with engineered features
        """
        df = df.copy()
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date')
        
        # Temporal features
        df = self._add_temporal_features(df)
        
        # Lag features
        df = self._add_lag_features(df)
        
        # Rolling statistics
        df = self._add_rolling_features(df)
        
        # Holiday features
        df = self._add_holiday_features(df)
        
        # Seasonal features
        df = self._add_seasonal_features(df)
        
        # Price difference features
        df = self._add_price_diff_features(df)
        
        return df.dropna()
    
    def _add_temporal_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add temporal features"""
        df['year'] = df['date'].dt.year
        df['month'] = df['date'].dt.month
        df['day'] = df['date'].dt.day
        df['dayofweek'] = df['date'].dt.dayofweek
        df['dayofyear'] = df['date'].dt.dayofyear
        df['quarter'] = df['date'].dt.quarter
        df['week'] = df['date'].dt.isocalendar().week
        
        return df
    
    def _add_lag_features(self, df: pd.DataFrame, lags: list = [1, 7, 14, 30]) -> pd.DataFrame:
        """Add lagged price features"""
        for lag in lags:
            df[f'price_lag_{lag}'] = df['price'].shift(lag)
        
        return df
    
    def _add_rolling_features(self, df: pd.DataFrame, windows: list = [7, 14, 30]) -> pd.DataFrame:
        """Add rolling statistics"""
        for window in windows:
            df[f'price_rolling_mean_{window}'] = df['price'].rolling(window=window).mean()
            df[f'price_rolling_std_{window}'] = df['price'].rolling(window=window).std()
            df[f'price_rolling_min_{window}'] = df['price'].rolling(window=window).min()
            df[f'price_rolling_max_{window}'] = df['price'].rolling(window=window).max()
        
        return df
    
    def _add_holiday_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add holiday-related features"""
        df['is_holiday'] = df['date'].apply(
            lambda x: 1 if (x.month, x.day) in self.holidays else 0
        )
        
        # Days to next holiday
        df['days_to_holiday'] = df['date'].apply(self._days_to_next_holiday)
        
        return df
    
    def _days_to_next_holiday(self, date: datetime) -> int:
        """Calculate days to next holiday"""
        min_days = 365
        for month, day in self.holidays:
            holiday_date = datetime(date.year, month, day)
            if holiday_date < date:
                holiday_date = datetime(date.year + 1, month, day)
            
            days = (holiday_date - date).days
            min_days = min(min_days, days)
        
        return min_days
    
    def _add_seasonal_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add seasonal features"""
        # Seasonal decomposition
        df['season'] = df['month'].apply(self._get_season)
        
        # Seasonal indicators
        df['is_spring'] = (df['month'].isin([3, 4, 5])).astype(int)
        df['is_summer'] = (df['month'].isin([6, 7, 8])).astype(int)
        df['is_autumn'] = (df['month'].isin([9, 10, 11])).astype(int)
        df['is_winter'] = (df['month'].isin([12, 1, 2])).astype(int)
        
        return df
    
    def _get_season(self, month: int) -> str:
        """Get season from month"""
        if month in [3, 4, 5]:
            return 'spring'
        elif month in [6, 7, 8]:
            return 'summer'
        elif month in [9, 10, 11]:
            return 'autumn'
        else:
            return 'winter'
    
    def _add_price_diff_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add price difference features"""
        df['price_diff_1'] = df['price'].diff()
        df['price_pct_change_1'] = df['price'].pct_change()
        df['price_diff_7'] = df['price'].diff(7)
        df['price_pct_change_7'] = df['price'].pct_change(7)
        
        return df

class DataPreprocessor:
    """Data preprocessing and normalization"""
    
    @staticmethod
    def normalize_data(df: pd.DataFrame, columns: list = None) -> tuple:
        """
        Normalize data using min-max scaling
        
        Returns:
            Normalized dataframe and scaler parameters
        """
        if columns is None:
            columns = df.select_dtypes(include=[np.number]).columns
        
        scaler_params = {}
        df_normalized = df.copy()
        
        for col in columns:
            min_val = df[col].min()
            max_val = df[col].max()
            scaler_params[col] = {'min': min_val, 'max': max_val}
            
            if max_val - min_val != 0:
                df_normalized[col] = (df[col] - min_val) / (max_val - min_val)
        
        return df_normalized, scaler_params
    
    @staticmethod
    def handle_missing_values(df: pd.DataFrame, method: str = 'interpolate') -> pd.DataFrame:
        """Handle missing values"""
        if method == 'interpolate':
            return df.interpolate(method='linear')
        elif method == 'forward_fill':
            return df.fillna(method='ffill').fillna(method='bfill')
        else:
            return df.dropna()

