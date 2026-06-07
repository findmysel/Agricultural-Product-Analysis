"""
Deep learning models for price prediction
"""
import numpy as np
import logging
from typing import Tuple
import warnings
warnings.filterwarnings('ignore')

logger = logging.getLogger(__name__)

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers, Sequential
    from tensorflow.keras.optimizers import Adam
    TENSORFLOW_AVAILABLE = True
except ImportError:
    TENSORFLOW_AVAILABLE = False
    logger.warning("TensorFlow not available. Deep learning models will not work.")

class LSTMModel:
    """LSTM model for time series prediction"""
    
    def __init__(self, sequence_length: int = 30, features: int = 1):
        self.sequence_length = sequence_length
        self.features = features
        self.model = None
        self.scaler_params = None
        
        if TENSORFLOW_AVAILABLE:
            self._build_model()
    
    def _build_model(self):
        """Build LSTM model"""
        self.model = Sequential([
            layers.LSTM(64, activation='relu', input_shape=(self.sequence_length, self.features)),
            layers.Dropout(0.2),
            layers.Dense(32, activation='relu'),
            layers.Dropout(0.2),
            layers.Dense(16, activation='relu'),
            layers.Dense(1)
        ])
        
        self.model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        logger.info("LSTM model built successfully")
    
    def prepare_sequences(self, data: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """
        Prepare sequences for LSTM
        
        Args:
            data: Input data
            
        Returns:
            Tuple of (X, y)
        """
        X, y = [], []
        
        for i in range(len(data) - self.sequence_length):
            X.append(data[i:i + self.sequence_length])
            y.append(data[i + self.sequence_length])
        
        return np.array(X), np.array(y)
    
    def train(self, X: np.ndarray, y: np.ndarray, epochs: int = 50, batch_size: int = 32):
        """Train LSTM model"""
        if not TENSORFLOW_AVAILABLE or self.model is None:
            logger.error("TensorFlow not available")
            return
        
        logger.info("Training LSTM model")
        
        # Reshape data if needed
        if len(X.shape) == 2:
            X = X.reshape((X.shape[0], X.shape[1], 1))
        
        self.model.fit(
            X, y,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=0.2,
            verbose=0
        )
        
        logger.info("LSTM model trained successfully")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        if not TENSORFLOW_AVAILABLE or self.model is None:
            logger.error("TensorFlow not available")
            return np.array([])
        
        # Reshape data if needed
        if len(X.shape) == 2:
            X = X.reshape((X.shape[0], X.shape[1], 1))
        
        return self.model.predict(X, verbose=0)

class GRUModel:
    """GRU model for time series prediction"""
    
    def __init__(self, sequence_length: int = 30, features: int = 1):
        self.sequence_length = sequence_length
        self.features = features
        self.model = None
        
        if TENSORFLOW_AVAILABLE:
            self._build_model()
    
    def _build_model(self):
        """Build GRU model"""
        self.model = Sequential([
            layers.GRU(64, activation='relu', input_shape=(self.sequence_length, self.features)),
            layers.Dropout(0.2),
            layers.Dense(32, activation='relu'),
            layers.Dropout(0.2),
            layers.Dense(16, activation='relu'),
            layers.Dense(1)
        ])
        
        self.model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        logger.info("GRU model built successfully")
    
    def train(self, X: np.ndarray, y: np.ndarray, epochs: int = 50, batch_size: int = 32):
        """Train GRU model"""
        if not TENSORFLOW_AVAILABLE or self.model is None:
            logger.error("TensorFlow not available")
            return
        
        logger.info("Training GRU model")
        
        # Reshape data if needed
        if len(X.shape) == 2:
            X = X.reshape((X.shape[0], X.shape[1], 1))
        
        self.model.fit(
            X, y,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=0.2,
            verbose=0
        )
        
        logger.info("GRU model trained successfully")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        if not TENSORFLOW_AVAILABLE or self.model is None:
            logger.error("TensorFlow not available")
            return np.array([])
        
        # Reshape data if needed
        if len(X.shape) == 2:
            X = X.reshape((X.shape[0], X.shape[1], 1))
        
        return self.model.predict(X, verbose=0)

class AttentionLSTMModel:
    """LSTM with Attention mechanism"""
    
    def __init__(self, sequence_length: int = 30, features: int = 1):
        self.sequence_length = sequence_length
        self.features = features
        self.model = None
        
        if TENSORFLOW_AVAILABLE:
            self._build_model()
    
    def _build_model(self):
        """Build Attention LSTM model"""
        inputs = keras.Input(shape=(self.sequence_length, self.features))
        
        # LSTM layer
        lstm_out = layers.LSTM(64, activation='relu', return_sequences=True)(inputs)
        lstm_out = layers.Dropout(0.2)(lstm_out)
        
        # Attention layer
        attention = layers.MultiHeadAttention(num_heads=4, key_dim=16)(lstm_out, lstm_out)
        attention = layers.Dropout(0.2)(attention)
        
        # Dense layers
        x = layers.Flatten()(attention)
        x = layers.Dense(32, activation='relu')(x)
        x = layers.Dropout(0.2)(x)
        x = layers.Dense(16, activation='relu')(x)
        outputs = layers.Dense(1)(x)
        
        self.model = keras.Model(inputs=inputs, outputs=outputs)
        
        self.model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        logger.info("Attention LSTM model built successfully")
    
    def train(self, X: np.ndarray, y: np.ndarray, epochs: int = 50, batch_size: int = 32):
        """Train model"""
        if not TENSORFLOW_AVAILABLE or self.model is None:
            logger.error("TensorFlow not available")
            return
        
        logger.info("Training Attention LSTM model")
        
        # Reshape data if needed
        if len(X.shape) == 2:
            X = X.reshape((X.shape[0], X.shape[1], 1))
        
        self.model.fit(
            X, y,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=0.2,
            verbose=0
        )
        
        logger.info("Attention LSTM model trained successfully")
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        if not TENSORFLOW_AVAILABLE or self.model is None:
            logger.error("TensorFlow not available")
            return np.array([])
        
        # Reshape data if needed
        if len(X.shape) == 2:
            X = X.reshape((X.shape[0], X.shape[1], 1))
        
        return self.model.predict(X, verbose=0)

