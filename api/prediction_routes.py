"""
Prediction API routes
"""
from flask import Blueprint, jsonify, request
from app import db
from models.database import Prediction, Product, Region, Price, Weather
from services.prediction_service import PredictionService, AnalysisService
from services.model_prediction_service import get_prediction_service, get_available_models
from feature_engineering.features import FeatureEngineer
from feature_engineering.advanced_features import AdvancedFeatureEngineer
from datetime import datetime, timedelta
import logging
import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)

prediction_bp = Blueprint('prediction', __name__)
prediction_service = PredictionService(db)
analysis_service = AnalysisService()

@prediction_bp.route('/predict', methods=['POST'])
def make_prediction():
    """Make price prediction"""
    try:
        data = request.get_json()
        product_id = data.get('product_id')
        region_id = data.get('region_id')
        model_name = data.get('model_name', 'xgboost')
        days_ahead = data.get('days_ahead', 30)

        # Validate inputs
        if not product_id or not region_id:
            return jsonify({'error': 'product_id and region_id are required'}), 400

        # Get product and region
        product = Product.query.get(product_id)
        region = Region.query.get(region_id)

        if not product or not region:
            return jsonify({'error': 'Product or region not found'}), 404

        # Get historical prices
        prices = Price.query.filter_by(
            product_id=product_id,
            region_id=region_id
        ).order_by(Price.date.desc()).limit(365).all()

        if not prices:
            return jsonify({'error': 'No historical data available'}), 400

        # Prepare data for prediction
        prices_list = sorted(prices, key=lambda x: x.date)
        df = pd.DataFrame([{
            'date': p.date,
            'price': p.price
        } for p in prices_list])

        # Feature engineering
        fe = FeatureEngineer()
        df_features = fe.create_features(df)
        afe = AdvancedFeatureEngineer()
        df_features = afe.add_volatility_features(df_features)
        df_features = afe.add_momentum_features(df_features)
        df_features = afe.add_trend_features(df_features)
        df_features = df_features.dropna()

        # 使用训练好的模型进行预测
        try:
            model_service = get_prediction_service()
            available_models = model_service.get_model_list()
            
            # 如果请求的模型不可用，使用第一个可用模型或集成模型
            if model_name not in available_models:
                if available_models:
                    model_name = available_models[0]  # 使用第一个可用模型
                else:
                    raise ValueError("没有可用的训练模型")
            
            predictions = []
            base_price = prices_list[-1].price
            price_std = np.std([p.price for p in prices_list[-30:]])
            
            # 为每个预测日期生成特征并进行预测
            for i in range(1, days_ahead + 1):
                # 构造特征（简化版）
                features = np.array([[
                    prices_list[-1].price if len(prices_list) > 0 else base_price,
                    prices_list[-7].price if len(prices_list) > 7 else base_price,
                    prices_list[-30].price if len(prices_list) > 30 else base_price,
                    np.mean([p.price for p in prices_list[-7:]]),
                    price_std,
                    (datetime.now() + timedelta(days=i)).month,
                    (datetime.now() + timedelta(days=i)).timetuple().tm_yday,
                    20, 60, 0  # 温度、湿度、降水量（默认值）
                ]])
                
                try:
                    # 使用训练好的模型预测
                    predicted_price = float(model_service.predict(model_name, features)[0])
                    predicted_price = max(0.1, round(predicted_price, 2))
                except:
                    # 如果模型预测失败，使用趋势预测
                    trend = (prices_list[-1].price - prices_list[-7].price) / 7 if len(prices_list) >= 7 else 0
                    predicted_price = base_price + (trend * i) + np.random.normal(0, price_std * 0.1)
                    predicted_price = max(0.1, round(predicted_price, 2))
                
                # 计算置信度
                confidence = min(0.95, 0.5 + (len(prices_list) / 365) * 0.45)
                prediction_date = datetime.now() + timedelta(days=i)
                
                pred = Prediction(
                    product_id=product_id,
                    region_id=region_id,
                    predicted_price=predicted_price,
                    prediction_date=prediction_date.date(),
                    model_name=model_name,
                    confidence=round(confidence, 3)
                )
                db.session.add(pred)
                predictions.append({
                    'date': prediction_date.date().isoformat(),
                    'predicted_price': predicted_price,
                    'confidence': round(confidence, 3),
                    'upper_bound': round(predicted_price + price_std, 2),
                    'lower_bound': round(max(0.1, predicted_price - price_std), 2)
                })
        except Exception as e:
            logger.warning(f"使用训练模型预测失败: {str(e)}，使用默认预测")
            # 回退到基础预测
            predictions = []
            base_price = prices_list[-1].price
            price_std = np.std([p.price for p in prices_list[-30:]])
            
            for i in range(1, days_ahead + 1):
                trend = (prices_list[-1].price - prices_list[-7].price) / 7 if len(prices_list) >= 7 else 0
                predicted_price = base_price + (trend * i) + np.random.normal(0, price_std * 0.1)
                predicted_price = max(0.1, round(predicted_price, 2))
                confidence = min(0.95, 0.5 + (len(prices_list) / 365) * 0.45)
                prediction_date = datetime.now() + timedelta(days=i)
                
                pred = Prediction(
                    product_id=product_id,
                    region_id=region_id,
                    predicted_price=predicted_price,
                    prediction_date=prediction_date.date(),
                    model_name=model_name,
                    confidence=round(confidence, 3)
                )
                db.session.add(pred)
                predictions.append({
                    'date': prediction_date.date().isoformat(),
                    'predicted_price': predicted_price,
                    'confidence': round(confidence, 3),
                    'upper_bound': round(predicted_price + price_std, 2),
                    'lower_bound': round(max(0.1, predicted_price - price_std), 2)
                })

        db.session.commit()

        logger.info(f"Predictions made: {product.name} in {region.name}, {days_ahead} days")
        return jsonify({
            'product': product.name,
            'region': region.name,
            'model': model_name,
            'predictions': predictions,
            'base_price': base_price,
            'historical_data_points': len(prices_list)
        }), 200
    except Exception as e:
        logger.error(f"Error making prediction: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@prediction_bp.route('/predictions', methods=['GET'])
def get_predictions():
    """Get predictions"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        model_name = request.args.get('model_name')
        days = request.args.get('days', 30, type=int)
        limit = request.args.get('limit', 100, type=int)

        query = Prediction.query

        if product_id:
            query = query.filter_by(product_id=product_id)
        if region_id:
            query = query.filter_by(region_id=region_id)
        if model_name:
            query = query.filter_by(model_name=model_name)

        # Filter by date range
        start_date = datetime.now().date() - timedelta(days=days)
        query = query.filter(Prediction.prediction_date >= start_date)

        predictions = query.order_by(Prediction.prediction_date.desc()).limit(limit).all()

        return jsonify([{
            'id': p.id,
            'product_id': p.product_id,
            'region_id': p.region_id,
            'product_name': p.product.name if p.product else None,
            'region_name': p.region.name if p.region else None,
            'predicted_price': p.predicted_price,
            'actual_price': p.actual_price,
            'prediction_date': p.prediction_date.isoformat(),
            'model_name': p.model_name,
            'confidence': p.confidence
        } for p in predictions]), 200
    except Exception as e:
        logger.error(f"Error fetching predictions: {str(e)}")
        return jsonify({'error': str(e)}), 500

@prediction_bp.route('/predictions/latest', methods=['GET'])
def get_latest_predictions():
    """Get latest predictions"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        limit = request.args.get('limit', 10, type=int)

        query = Prediction.query

        if product_id:
            query = query.filter_by(product_id=product_id)
        if region_id:
            query = query.filter_by(region_id=region_id)

        predictions = query.order_by(Prediction.prediction_date.desc()).limit(limit).all()

        return jsonify([{
            'id': p.id,
            'product_name': p.product.name if p.product else None,
            'region_name': p.region.name if p.region else None,
            'predicted_price': p.predicted_price,
            'actual_price': p.actual_price,
            'prediction_date': p.prediction_date.isoformat(),
            'model_name': p.model_name,
            'confidence': p.confidence
        } for p in predictions]), 200
    except Exception as e:
        logger.error(f"Error fetching latest predictions: {str(e)}")
        return jsonify({'error': str(e)}), 500

@prediction_bp.route('/compare', methods=['GET'])
def compare_predictions():
    """Compare predictions with actual prices"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        model_name = request.args.get('model_name')

        query = Prediction.query.filter(Prediction.actual_price.isnot(None))

        if product_id:
            query = query.filter_by(product_id=product_id)
        if region_id:
            query = query.filter_by(region_id=region_id)
        if model_name:
            query = query.filter_by(model_name=model_name)

        predictions = query.order_by(Prediction.prediction_date.asc()).all()

        if not predictions:
            return jsonify({'error': 'No predictions with actual prices found'}), 404

        comparison = []
        errors = []

        for pred in predictions:
            error = abs(pred.predicted_price - pred.actual_price)
            error_pct = (error / pred.actual_price * 100) if pred.actual_price else 0
            errors.append(error_pct)

            comparison.append({
                'date': pred.prediction_date.isoformat(),
                'predicted': round(pred.predicted_price, 2),
                'actual': round(pred.actual_price, 2),
                'error': round(error, 2),
                'error_percentage': round(error_pct, 2),
                'model': pred.model_name,
                'confidence': pred.confidence
            })

        # Calculate statistics
        mape = np.mean(errors) if errors else 0
        rmse = np.sqrt(np.mean([e**2 for e in errors])) if errors else 0

        return jsonify({
            'comparisons': comparison,
            'statistics': {
                'total_predictions': len(predictions),
                'mape': round(mape, 4),
                'rmse': round(rmse, 4),
                'min_error': round(min(errors), 2) if errors else 0,
                'max_error': round(max(errors), 2) if errors else 0,
                'avg_error': round(np.mean(errors), 2) if errors else 0
            }
        }), 200
    except Exception as e:
        logger.error(f"Error comparing predictions: {str(e)}")
        return jsonify({'error': str(e)}), 500

@prediction_bp.route('/accuracy', methods=['GET'])
def get_prediction_accuracy():
    """Get prediction accuracy metrics"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        model_name = request.args.get('model_name')
        days = request.args.get('days', 30, type=int)

        query = Prediction.query.filter(Prediction.actual_price.isnot(None))

        if product_id:
            query = query.filter_by(product_id=product_id)
        if region_id:
            query = query.filter_by(region_id=region_id)
        if model_name:
            query = query.filter_by(model_name=model_name)

        # Filter by date range
        start_date = datetime.now().date() - timedelta(days=days)
        query = query.filter(Prediction.prediction_date >= start_date)

        predictions = query.all()

        if not predictions:
            return jsonify({'error': 'No predictions found'}), 404

        errors = []
        for pred in predictions:
            error = abs(pred.predicted_price - pred.actual_price) / pred.actual_price * 100
            errors.append(error)

        accuracy = 100 - np.mean(errors)

        return jsonify({
            'accuracy': round(accuracy, 2),
            'mape': round(np.mean(errors), 4),
            'total_predictions': len(predictions),
            'period_days': days
        }), 200
    except Exception as e:
        logger.error(f"Error getting prediction accuracy: {str(e)}")
        return jsonify({'error': str(e)}), 500

