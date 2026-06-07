"""
Dashboard API routes
"""
from flask import Blueprint, request, jsonify
from app import db
from models.database import Product, Region, Price, Prediction, ModelMetrics
from services.prediction_service import AnalysisService
from services.cache_service import cache_service
from datetime import datetime, timedelta
import logging
import numpy as np

logger = logging.getLogger(__name__)

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/api/dashboard')
analysis_service = AnalysisService()

@dashboard_bp.route('/statistics', methods=['GET'])
def get_statistics():
    """Get dashboard statistics"""
    try:
        # Check cache
        cached = cache_service.get('dashboard:statistics')
        if cached:
            return jsonify(cached)
        
        stats = {
            'totalProducts': Product.query.count(),
            'totalRegions': Region.query.count(),
            'totalPrices': Price.query.count(),
            'totalPredictions': Prediction.query.count(),
            'modelAccuracy': 85.5  # Calculate from ModelMetrics
        }
        
        # Cache for 1 hour
        cache_service.set('dashboard:statistics', stats, ttl=3600)
        
        return jsonify(stats)
    except Exception as e:
        logger.error(f"Error getting statistics: {str(e)}")
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/price-trend', methods=['GET'])
def get_price_trend():
    """Get price trend data"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        days = request.args.get('days', default=30, type=int)
        
        # Check cache
        cache_key = f"price_trend:{product_id}:{region_id}:{days}"
        cached = cache_service.get(cache_key)
        if cached:
            return jsonify(cached)
        
        # Get data
        trend = analysis_service.get_price_trend(product_id, region_id, days)
        
        result = {
            'dates': [t['date'] for t in trend],
            'prices': [t['price'] for t in trend]
        }
        
        # Cache for 1 hour
        cache_service.set(cache_key, result, ttl=3600)
        
        return jsonify(result)
    except Exception as e:
        logger.error(f"Error getting price trend: {str(e)}")
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/region-comparison', methods=['GET'])
def get_region_comparison():
    """Get region price comparison"""
    try:
        product_id = request.args.get('product_id', type=int)
        days = request.args.get('days', default=30, type=int)
        
        # Check cache
        cache_key = f"region_comparison:{product_id}:{days}"
        cached = cache_service.get(cache_key)
        if cached:
            return jsonify(cached)
        
        # Get data
        comparison = analysis_service.compare_regions(product_id, days)
        
        result = {
            'regions': list(comparison.keys()),
            'prices': [comparison[r]['mean'] for r in comparison.keys()]
        }
        
        # Cache for 1 hour
        cache_service.set(cache_key, result, ttl=3600)
        
        return jsonify(result)
    except Exception as e:
        logger.error(f"Error comparing regions: {str(e)}")
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/recent-predictions', methods=['GET'])
def get_recent_predictions():
    """Get recent predictions"""
    try:
        limit = request.args.get('limit', default=10, type=int)
        
        predictions = Prediction.query.order_by(
            Prediction.prediction_date.desc()
        ).limit(limit).all()
        
        result = []
        for pred in predictions:
            result.append({
                'id': pred.id,
                'product': pred.product.name,
                'region': pred.region.name,
                'predictedPrice': pred.predicted_price,
                'actualPrice': pred.actual_price,
                'confidence': pred.confidence,
                'date': pred.prediction_date.isoformat(),
                'modelName': pred.model_name
            })
        
        return jsonify(result)
    except Exception as e:
        logger.error(f"Error getting recent predictions: {str(e)}")
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/model-performance', methods=['GET'])
def get_model_performance():
    """Get model performance metrics"""
    try:
        metrics = ModelMetrics.query.all()
        
        result = []
        for metric in metrics:
            result.append({
                'modelName': metric.model_name,
                'product': metric.product.name if metric.product else 'All',
                'mape': metric.mape,
                'rmse': metric.rmse,
                'mae': metric.mae,
                'r2Score': metric.r2_score
            })
        
        return jsonify(result)
    except Exception as e:
        logger.error(f"Error getting model performance: {str(e)}")
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/price-statistics', methods=['GET'])
def get_price_statistics():
    """Get price statistics"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        days = request.args.get('days', 30, type=int)

        query = Price.query
        if product_id:
            query = query.filter_by(product_id=product_id)
        if region_id:
            query = query.filter_by(region_id=region_id)

        # Filter by date range
        start_date = datetime.now().date() - timedelta(days=days)
        query = query.filter(Price.date >= start_date)

        prices = query.all()

        if not prices:
            return jsonify({'error': 'No price data found'}), 404

        price_values = [p.price for p in prices]

        stats = {
            'count': len(price_values),
            'mean': round(np.mean(price_values), 2),
            'median': round(np.median(price_values), 2),
            'std': round(np.std(price_values), 2),
            'min': round(min(price_values), 2),
            'max': round(max(price_values), 2),
            'range': round(max(price_values) - min(price_values), 2),
            'period_days': days
        }

        return jsonify(stats), 200
    except Exception as e:
        logger.error(f"Error getting price statistics: {str(e)}")
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/product-comparison', methods=['GET'])
def get_product_comparison():
    """Compare prices across products"""
    try:
        region_id = request.args.get('region_id', type=int)
        days = request.args.get('days', 30, type=int)

        if not region_id:
            return jsonify({'error': 'region_id is required'}), 400

        # Get all products
        products = Product.query.all()
        comparison = []

        start_date = datetime.now().date() - timedelta(days=days)

        for product in products:
            prices = Price.query.filter(
                Price.product_id == product.id,
                Price.region_id == region_id,
                Price.date >= start_date
            ).all()

            if prices:
                price_values = [p.price for p in prices]
                comparison.append({
                    'product_id': product.id,
                    'product_name': product.name,
                    'mean_price': round(np.mean(price_values), 2),
                    'current_price': round(prices[-1].price, 2),
                    'min_price': round(min(price_values), 2),
                    'max_price': round(max(price_values), 2),
                    'data_points': len(price_values)
                })

        return jsonify(comparison), 200
    except Exception as e:
        logger.error(f"Error comparing products: {str(e)}")
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/volatility-analysis', methods=['GET'])
def get_volatility_analysis():
    """Analyze price volatility"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        days = request.args.get('days', 30, type=int)

        query = Price.query
        if product_id:
            query = query.filter_by(product_id=product_id)
        if region_id:
            query = query.filter_by(region_id=region_id)

        start_date = datetime.now().date() - timedelta(days=days)
        query = query.filter(Price.date >= start_date)

        prices = query.order_by(Price.date.asc()).all()

        if len(prices) < 2:
            return jsonify({'error': 'Insufficient data for volatility analysis'}), 400

        price_values = [p.price for p in prices]
        returns = np.diff(price_values) / price_values[:-1]

        volatility = {
            'daily_volatility': round(np.std(returns), 4),
            'annualized_volatility': round(np.std(returns) * np.sqrt(252), 4),
            'coefficient_of_variation': round(np.std(price_values) / np.mean(price_values), 4),
            'price_range': round(max(price_values) - min(price_values), 2),
            'average_daily_change': round(np.mean(np.abs(returns)) * 100, 2)
        }

        return jsonify(volatility), 200
    except Exception as e:
        logger.error(f"Error analyzing volatility: {str(e)}")
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/system-status', methods=['GET'])
def get_system_status():
    """Get system status"""
    try:
        # Check database connection
        try:
            db.session.execute('SELECT 1')
            db_status = 'connected'
        except Exception as e:
            logger.error(f"Database connection error: {str(e)}")
            db_status = 'disconnected'

        # Check cache connection
        try:
            cache_service.get('test')
            cache_status = 'connected'
        except Exception as e:
            logger.error(f"Cache connection error: {str(e)}")
            cache_status = 'disconnected'

        status = {
            'status': 'healthy' if db_status == 'connected' else 'unhealthy',
            'database': db_status,
            'cache': cache_status,
            'timestamp': datetime.now().isoformat()
        }

        return jsonify(status), 200
    except Exception as e:
        logger.error(f"Error getting system status: {str(e)}")
        return jsonify({'error': str(e)}), 500
