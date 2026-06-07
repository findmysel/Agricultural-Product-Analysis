"""
Data cleaning and validation module
"""
import pandas as pd
import numpy as np
import logging
from typing import Tuple

logger = logging.getLogger(__name__)

class DataCleaner:
    """Data cleaning and preprocessing"""
    
    @staticmethod
    def clean_prices(df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean price data
        
        Args:
            df: DataFrame with price data
            
        Returns:
            Cleaned DataFrame
        """
        df = df.copy()
        
        # Remove duplicates
        df = df.drop_duplicates(subset=['date', 'product', 'region'])
        logger.info(f"Removed duplicates: {len(df)} records remaining")
        
        # Remove outliers (prices > 3 standard deviations)
        df['price_zscore'] = np.abs((df['price'] - df['price'].mean()) / df['price'].std())
        df = df[df['price_zscore'] <= 3]
        df = df.drop('price_zscore', axis=1)
        logger.info(f"Removed outliers: {len(df)} records remaining")
        
        # Handle missing values
        df = df.dropna(subset=['price'])
        logger.info(f"Removed missing values: {len(df)} records remaining")
        
        # Ensure price is positive
        df = df[df['price'] > 0]
        logger.info(f"Removed negative prices: {len(df)} records remaining")
        
        return df
    
    @staticmethod
    def clean_weather(df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean weather data
        
        Args:
            df: DataFrame with weather data
            
        Returns:
            Cleaned DataFrame
        """
        df = df.copy()
        
        # Remove duplicates
        df = df.drop_duplicates(subset=['date', 'region'])
        logger.info(f"Removed duplicates: {len(df)} records remaining")
        
        # Handle missing values - interpolate
        numeric_cols = ['temperature', 'humidity', 'precipitation', 'wind_speed']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = df[col].interpolate(method='linear')
        
        logger.info(f"Interpolated missing values: {len(df)} records remaining")
        
        # Validate ranges
        if 'temperature' in df.columns:
            df = df[(df['temperature'] >= -50) & (df['temperature'] <= 60)]
        if 'humidity' in df.columns:
            df = df[(df['humidity'] >= 0) & (df['humidity'] <= 100)]
        if 'precipitation' in df.columns:
            df = df[df['precipitation'] >= 0]
        if 'wind_speed' in df.columns:
            df = df[df['wind_speed'] >= 0]
        
        logger.info(f"Validated ranges: {len(df)} records remaining")
        
        return df

class DataValidator:
    """Data validation"""
    
    @staticmethod
    def validate_prices(df: pd.DataFrame) -> Tuple[bool, list]:
        """
        Validate price data
        
        Args:
            df: DataFrame with price data
            
        Returns:
            Tuple of (is_valid, error_messages)
        """
        errors = []
        
        # Check required columns
        required_cols = ['date', 'product', 'region', 'price']
        for col in required_cols:
            if col not in df.columns:
                errors.append(f"Missing required column: {col}")
        
        if errors:
            return False, errors
        
        # Check data types
        if not pd.api.types.is_datetime64_any_dtype(df['date']):
            errors.append("Date column must be datetime")
        
        if not pd.api.types.is_numeric_dtype(df['price']):
            errors.append("Price column must be numeric")
        
        # Check for missing values
        missing_count = df.isnull().sum().sum()
        if missing_count > 0:
            errors.append(f"Found {missing_count} missing values")
        
        # Check price range
        if (df['price'] < 0).any():
            errors.append("Found negative prices")
        
        if (df['price'] > 1000).any():
            errors.append("Found unrealistic prices (> 1000)")
        
        return len(errors) == 0, errors
    
    @staticmethod
    def validate_weather(df: pd.DataFrame) -> Tuple[bool, list]:
        """
        Validate weather data
        
        Args:
            df: DataFrame with weather data
            
        Returns:
            Tuple of (is_valid, error_messages)
        """
        errors = []
        
        # Check required columns
        required_cols = ['date', 'region']
        for col in required_cols:
            if col not in df.columns:
                errors.append(f"Missing required column: {col}")
        
        if errors:
            return False, errors
        
        # Check data types
        if not pd.api.types.is_datetime64_any_dtype(df['date']):
            errors.append("Date column must be datetime")
        
        # Check temperature range
        if 'temperature' in df.columns:
            if (df['temperature'] < -50).any() or (df['temperature'] > 60).any():
                errors.append("Temperature out of valid range (-50 to 60)")
        
        # Check humidity range
        if 'humidity' in df.columns:
            if (df['humidity'] < 0).any() or (df['humidity'] > 100).any():
                errors.append("Humidity out of valid range (0 to 100)")
        
        return len(errors) == 0, errors

class DataNormalizer:
    """Data normalization"""
    
    @staticmethod
    def normalize_prices(df: pd.DataFrame) -> pd.DataFrame:
        """Normalize price data"""
        df = df.copy()
        
        # Group by product and normalize
        for product in df['product'].unique():
            mask = df['product'] == product
            min_price = df[mask]['price'].min()
            max_price = df[mask]['price'].max()
            
            if max_price - min_price > 0:
                df.loc[mask, 'price_normalized'] = (
                    (df[mask]['price'] - min_price) / (max_price - min_price)
                )
        
        return df
    
    @staticmethod
    def normalize_weather(df: pd.DataFrame) -> pd.DataFrame:
        """Normalize weather data"""
        df = df.copy()
        
        # Normalize temperature
        if 'temperature' in df.columns:
            temp_min = df['temperature'].min()
            temp_max = df['temperature'].max()
            if temp_max - temp_min > 0:
                df['temperature_normalized'] = (
                    (df['temperature'] - temp_min) / (temp_max - temp_min)
                )
        
        # Normalize humidity
        if 'humidity' in df.columns:
            df['humidity_normalized'] = df['humidity'] / 100
        
        return df

