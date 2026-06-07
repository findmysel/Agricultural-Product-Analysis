"""
Model management API routes
"""
from flask import Blueprint, jsonify, request
from app import db
from models.database import ModelMetrics, Product, Price
from models.ml_models import ModelFactory
from models.timeseries_models import TimeSeriesEnsemble
from models.deep_learning_models import LSTMModel, GRUModel, AttentionLSTMModel
from feature_engineering.features import FeatureEngineer
from feature_engineering.advanced_features import AdvancedFeatureEngineer
import logging
import pickle
import os
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

model_bp = Blueprint('model', __name__)

# Store trained models in memory
trained_models = {}

@model_bp.route('/train', methods=['POST'])
def train_model():
    """Train a model"""
    try:
        data = request.get_json()
        model_type = data.get('model_type', 'xgboost')
        product_id = data.get('product_id')
        region_id = data.get('region_id')
        test_size = data.get('test_size', 0.2)

        logger.info(f"Training {model_type} model for product {product_id}, region {region_id}")

        # Get historical price data
        prices = Price.query.filter_by(
            product_id=product_id,
            region_id=region_id
        ).order_by(Price.date).all()

        if len(prices) < 30:
            return jsonify({'error': 'Insufficient historical data (need at least 30 records)'}), 400

        # Prepare data
        df = pd.DataFrame([{
            'date': p.date,
            'price': p.price
        } for p in prices])

        # Feature engineering
        fe = FeatureEngineer()
        df_features = fe.create_features(df)

        # Advanced features
        afe = AdvancedFeatureEngineer()
        df_features = afe.add_volatility_features(df_features)
        df_features = afe.add_momentum_features(df_features)
        df_features = afe.add_trend_features(df_features)

        # Remove NaN values
        df_features = df_features.dropna()

        if len(df_features) < 10:
            return jsonify({'error': 'Insufficient features after engineering'}), 400

        # Split data
        split_idx = int(len(df_features) * (1 - test_size))
        X_train = df_features.drop('price', axis=1).iloc[:split_idx].values
        y_train = df_features['price'].iloc[:split_idx].values
        X_test = df_features.drop('price', axis=1).iloc[split_idx:].values
        y_test = df_features['price'].iloc[split_idx:].values

        # Create and train model
        model = ModelFactory.create_model(model_type)
        model.train(X_train, y_train)

        # Evaluate
        metrics = model.evaluate(X_test, y_test)

        # Store model
        model_key = f"{model_type}_{product_id}_{region_id}"
        trained_models[model_key] = model

        # Save metrics
        metric_record = ModelMetrics(
            model_name=model_type,
            product_id=product_id,
            mape=metrics.get('mape', 0),
            rmse=metrics.get('rmse', 0),
            mae=metrics.get('mae', 0),
            r2_score=metrics.get('r2', 0)
        )
        db.session.add(metric_record)
        db.session.commit()

        logger.info(f"Model trained successfully: {model_key}")
        return jsonify({
            'message': f'{model_type} model trained successfully',
            'model_key': model_key,
            'metrics': metrics,
            'training_samples': len(X_train),
            'test_samples': len(X_test)
        }), 200
    except Exception as e:
        logger.error(f"Error training model: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@model_bp.route('/evaluate', methods=['POST'])
def evaluate_model():
    """Evaluate a model"""
    try:
        data = request.get_json()
        model_type = data.get('model_type', 'xgboost')
        product_id = data.get('product_id')
        region_id = data.get('region_id')

        model_key = f"{model_type}_{product_id}_{region_id}"

        if model_key not in trained_models:
            return jsonify({'error': 'Model not found'}), 404

        model = trained_models[model_key]

        # Get test data
        prices = Price.query.filter_by(
            product_id=product_id,
            region_id=region_id
        ).order_by(Price.date).all()

        if len(prices) < 30:
            return jsonify({'error': 'Insufficient data for evaluation'}), 400

        df = pd.DataFrame([{
            'date': p.date,
            'price': p.price
        } for p in prices])

        # Feature engineering
        fe = FeatureEngineer()
        df_features = fe.create_features(df)
        afe = AdvancedFeatureEngineer()
        df_features = afe.add_volatility_features(df_features)
        df_features = afe.add_momentum_features(df_features)
        df_features = afe.add_trend_features(df_features)
        df_features = df_features.dropna()

        # Use last 20% for evaluation
        split_idx = int(len(df_features) * 0.8)
        X_test = df_features.drop('price', axis=1).iloc[split_idx:].values
        y_test = df_features['price'].iloc[split_idx:].values

        # Evaluate
        metrics = model.evaluate(X_test, y_test)

        # Save metrics to database
        metric_record = ModelMetrics(
            model_name=model_type,
            product_id=product_id,
            mape=metrics.get('mape', 0),
            rmse=metrics.get('rmse', 0),
            mae=metrics.get('mae', 0),
            r2_score=metrics.get('r2', 0)
        )
        db.session.add(metric_record)
        db.session.commit()

        logger.info(f"Model evaluated: {model_key}, MAPE: {metrics.get('mape', 0):.2f}%")
        return jsonify({
            'model': model_type,
            'product_id': product_id,
            'region_id': region_id,
            'metrics': metrics,
            'test_samples': len(X_test)
        }), 200
    except Exception as e:
        logger.error(f"Error evaluating model: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@model_bp.route('/metrics', methods=['GET'])
def get_metrics():
    """Get model metrics"""
    try:
        product_id = request.args.get('product_id', type=int)
        model_name = request.args.get('model_name')
        limit = request.args.get('limit', 100, type=int)

        query = ModelMetrics.query
        if product_id:
            query = query.filter_by(product_id=product_id)
        if model_name:
            query = query.filter_by(model_name=model_name)

        metrics = query.order_by(ModelMetrics.evaluation_date.desc()).limit(limit).all()

        return jsonify([{
            'id': m.id,
            'model_name': m.model_name,
            'product_id': m.product_id,
            'mape': round(m.mape, 4),
            'rmse': round(m.rmse, 4),
            'mae': round(m.mae, 4),
            'r2_score': round(m.r2_score, 4),
            'evaluation_date': m.evaluation_date.isoformat()
        } for m in metrics]), 200
    except Exception as e:
        logger.error(f"Error fetching metrics: {str(e)}")
        return jsonify({'error': str(e)}), 500

@model_bp.route('/metrics/best', methods=['GET'])
def get_best_metrics():
    """Get best model metrics by MAPE"""
    try:
        product_id = request.args.get('product_id', type=int)

        query = ModelMetrics.query
        if product_id:
            query = query.filter_by(product_id=product_id)

        # Get best model by lowest MAPE
        best_metric = query.order_by(ModelMetrics.mape.asc()).first()

        if not best_metric:
            return jsonify({'error': 'No metrics found'}), 404

        return jsonify({
            'id': best_metric.id,
            'model_name': best_metric.model_name,
            'product_id': best_metric.product_id,
            'mape': round(best_metric.mape, 4),
            'rmse': round(best_metric.rmse, 4),
            'mae': round(best_metric.mae, 4),
            'r2_score': round(best_metric.r2_score, 4),
            'evaluation_date': best_metric.evaluation_date.isoformat()
        }), 200
    except Exception as e:
        logger.error(f"Error fetching best metrics: {str(e)}")
        return jsonify({'error': str(e)}), 500

@model_bp.route('/models', methods=['GET'])
def list_models():
    """List available models"""
    return jsonify({
        'available_models': [
            'xgboost', 'random_forest', 'ensemble',
            'arima', 'prophet', 'timeseries_ensemble',
            'lstm', 'gru', 'attention_lstm'
        ],
        'trained_models': list(trained_models.keys()),
        'total_trained': len(trained_models)
    }), 200

@model_bp.route('/models/<model_key>', methods=['GET'])
def get_model_info(model_key):
    """Get model information"""
    try:
        if model_key not in trained_models:
            return jsonify({'error': 'Model not found'}), 404

        model = trained_models[model_key]

        return jsonify({
            'model_key': model_key,
            'model_type': type(model).__name__,
            'status': 'loaded',
            'available_methods': ['predict', 'evaluate', 'train']
        }), 200
    except Exception as e:
        logger.error(f"Error getting model info: {str(e)}")
        return jsonify({'error': str(e)}), 500

@model_bp.route('/models/<model_key>', methods=['DELETE'])
def delete_model(model_key):
    """Delete a trained model"""
    try:
        if model_key not in trained_models:
            return jsonify({'error': 'Model not found'}), 404

        del trained_models[model_key]
        logger.info(f"Model deleted: {model_key}")

        return jsonify({'message': f'Model {model_key} deleted successfully'}), 200
    except Exception as e:
        logger.error(f"Error deleting model: {str(e)}")
        return jsonify({'error': str(e)}), 500

