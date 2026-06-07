"""
Advanced feature engineering for price prediction
"""
import pandas as pd
import numpy as np
from scipy import stats
import logging

logger = logging.getLogger(__name__)

class AdvancedFeatureEngineer:
    """Advanced feature engineering techniques"""
    
    @staticmethod
    def add_cross_region_features(df: pd.DataFrame) -> pd.DataFrame:
        """
        Add cross-region features (price differences between regions)
        
        Args:
            df: DataFrame with price data
            
        Returns:
            DataFrame with cross-region features
        """
        df = df.copy()
        
        # Calculate price differences between regions
        regions = df['region'].unique()
        for i, region1 in enumerate(regions):
            for region2 in regions[i+1:]:
                mask1 = df['region'] == region1
                mask2 = df['region'] == region2
                
                # Get prices for each region
                prices1 = df[mask1].set_index('date')['price']
                prices2 = df[mask2].set_index('date')['price']
                
                # Calculate price difference
                price_diff = prices1 - prices2
                
                # Add feature
                feature_name = f'price_diff_{region1}_{region2}'
                df[feature_name] = df['date'].map(price_diff)
        
        return df
    
    @staticmethod
    def add_volatility_features(df: pd.DataFrame, windows: list = [7, 14, 30]) -> pd.DataFrame:
        """
        Add volatility features
        
        Args:
            df: DataFrame with price data
            windows: List of window sizes
            
        Returns:
            DataFrame with volatility features
        """
        df = df.copy()
        
        for window in windows:
            # Calculate returns
            df[f'returns_{window}'] = df['price'].pct_change(window)
            
            # Calculate volatility (standard deviation of returns)
            df[f'volatility_{window}'] = df[f'returns_{window}'].rolling(window=window).std()
            
            # Calculate coefficient of variation
            df[f'cv_{window}'] = df['price'].rolling(window=window).std() / df['price'].rolling(window=window).mean()
        
        return df
    
    @staticmethod
    def add_momentum_features(df: pd.DataFrame, periods: list = [5, 10, 20]) -> pd.DataFrame:
        """
        Add momentum features
        
        Args:
            df: DataFrame with price data
            periods: List of periods
            
        Returns:
            DataFrame with momentum features
        """
        df = df.copy()
        
        for period in periods:
            # Rate of change
            df[f'roc_{period}'] = df['price'].pct_change(period)
            
            # Momentum
            df[f'momentum_{period}'] = df['price'] - df['price'].shift(period)
            
            # RSI (Relative Strength Index)
            delta = df['price'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
            rs = gain / loss
            df[f'rsi_{period}'] = 100 - (100 / (1 + rs))
        
        return df
    
    @staticmethod
    def add_trend_features(df: pd.DataFrame, windows: list = [7, 14, 30]) -> pd.DataFrame:
        """
        Add trend features
        
        Args:
            df: DataFrame with price data
            windows: List of window sizes
            
        Returns:
            DataFrame with trend features
        """
        df = df.copy()
        
        for window in windows:
            # Linear regression slope
            df[f'trend_slope_{window}'] = df['price'].rolling(window=window).apply(
                lambda x: np.polyfit(range(len(x)), x, 1)[0] if len(x) > 1 else 0
            )
            
            # Trend direction (1 for up, -1 for down, 0 for flat)
            df[f'trend_direction_{window}'] = df[f'trend_slope_{window}'].apply(
                lambda x: 1 if x > 0.01 else (-1 if x < -0.01 else 0)
            )
        
        return df
    
    @staticmethod
    def add_autocorrelation_features(df: pd.DataFrame, lags: list = [1, 7, 14]) -> pd.DataFrame:
        """
        Add autocorrelation features
        
        Args:
            df: DataFrame with price data
            lags: List of lags
            
        Returns:
            DataFrame with autocorrelation features
        """
        df = df.copy()
        
        for lag in lags:
            # Autocorrelation
            df[f'autocorr_{lag}'] = df['price'].autocorr(lag=lag)
        
        return df
    
    @staticmethod
    def add_statistical_features(df: pd.DataFrame, windows: list = [7, 14, 30]) -> pd.DataFrame:
        """
        Add statistical features
        
        Args:
            df: DataFrame with price data
            windows: List of window sizes
            
        Returns:
            DataFrame with statistical features
        """
        df = df.copy()
        
        for window in windows:
            # Skewness
            df[f'skewness_{window}'] = df['price'].rolling(window=window).apply(
                lambda x: stats.skew(x) if len(x) > 2 else 0
            )
            
            # Kurtosis
            df[f'kurtosis_{window}'] = df['price'].rolling(window=window).apply(
                lambda x: stats.kurtosis(x) if len(x) > 3 else 0
            )
            
            # Quantiles
            df[f'q25_{window}'] = df['price'].rolling(window=window).quantile(0.25)
            df[f'q75_{window}'] = df['price'].rolling(window=window).quantile(0.75)
            df[f'iqr_{window}'] = df[f'q75_{window}'] - df[f'q25_{window}']
        
        return df

class FeatureSelector:
    """Feature selection and importance analysis"""
    
    @staticmethod
    def select_features_by_correlation(df: pd.DataFrame, target: str, threshold: float = 0.1) -> list:
        """
        Select features by correlation with target
        
        Args:
            df: DataFrame with features
            target: Target column name
            threshold: Correlation threshold
            
        Returns:
            List of selected features
        """
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        correlations = df[numeric_cols].corr()[target].abs()
        selected = correlations[correlations > threshold].index.tolist()
        
        if target in selected:
            selected.remove(target)
        
        logger.info(f"Selected {len(selected)} features by correlation")
        return selected
    
    @staticmethod
    def select_features_by_variance(df: pd.DataFrame, threshold: float = 0.01) -> list:
        """
        Select features by variance
        
        Args:
            df: DataFrame with features
            threshold: Variance threshold
            
        Returns:
            List of selected features
        """
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        variances = df[numeric_cols].var()
        selected = variances[variances > threshold].index.tolist()
        
        logger.info(f"Selected {len(selected)} features by variance")
        return selected

