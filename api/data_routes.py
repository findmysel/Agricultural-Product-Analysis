"""
Data management API routes
"""
from flask import Blueprint, jsonify, request
import logging
from datetime import datetime, timedelta
from app import db
from models.database import Product, Region, Price, Weather
from data_collection.scraper import DataCollector
from data_collection.data_loader import DataLoader, DataExporter

logger = logging.getLogger(__name__)

data_bp = Blueprint('data', __name__)

@data_bp.route('/products', methods=['GET'])
def get_products():
    """Get all products"""
    try:
        products = Product.query.all()
        return jsonify([{
            'id': p.id,
            'name': p.name,
            'category': p.category,
            'unit': p.unit,
            'description': p.description
        } for p in products]), 200
    except Exception as e:
        logger.error(f"Error getting products: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get product by ID"""
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'error': 'Product not found'}), 404
        return jsonify({
            'id': product.id,
            'name': product.name,
            'category': product.category,
            'unit': product.unit,
            'description': product.description
        }), 200
    except Exception as e:
        logger.error(f"Error getting product: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/products', methods=['POST'])
def create_product():
    """Create a new product"""
    try:
        data = request.get_json()
        if not data.get('name'):
            return jsonify({'error': 'Product name is required'}), 400
        existing = Product.query.filter_by(name=data['name']).first()
        if existing:
            return jsonify({'error': 'Product already exists'}), 409
        product = Product(
            name=data['name'],
            category=data.get('category', ''),
            unit=data.get('unit', ''),
            description=data.get('description', '')
        )
        db.session.add(product)
        db.session.commit()
        logger.info(f"Product created: {product.name}")
        return jsonify({'id': product.id, 'name': product.name, 'message': 'Product created successfully'}), 201
    except Exception as e:
        logger.error(f"Error creating product: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@data_bp.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """Update product"""
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'error': 'Product not found'}), 404
        data = request.get_json()
        product.name = data.get('name', product.name)
        product.category = data.get('category', product.category)
        product.unit = data.get('unit', product.unit)
        product.description = data.get('description', product.description)
        db.session.commit()
        logger.info(f"Product updated: {product.name}")
        return jsonify({'id': product.id, 'name': product.name, 'message': 'Product updated successfully'}), 200
    except Exception as e:
        logger.error(f"Error updating product: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@data_bp.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """Delete product"""
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'error': 'Product not found'}), 404
        db.session.delete(product)
        db.session.commit()
        logger.info(f"Product deleted: {product.name}")
        return jsonify({'message': 'Product deleted successfully'}), 200
    except Exception as e:
        logger.error(f"Error deleting product: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@data_bp.route('/regions', methods=['GET'])
def get_regions():
    """Get all regions"""
    try:
        regions = Region.query.all()
        return jsonify([{
            'id': r.id,
            'name': r.name,
            'province': r.province,
            'latitude': r.latitude,
            'longitude': r.longitude
        } for r in regions]), 200
    except Exception as e:
        logger.error(f"Error getting regions: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/regions/<int:region_id>', methods=['GET'])
def get_region(region_id):
    """Get region by ID"""
    try:
        region = Region.query.get(region_id)
        if not region:
            return jsonify({'error': 'Region not found'}), 404
        return jsonify({
            'id': region.id,
            'name': region.name,
            'province': region.province,
            'latitude': region.latitude,
            'longitude': region.longitude
        }), 200
    except Exception as e:
        logger.error(f"Error getting region: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/regions', methods=['POST'])
def create_region():
    """Create a new region"""
    try:
        data = request.get_json()
        if not data.get('name'):
            return jsonify({'error': 'Region name is required'}), 400
        existing = Region.query.filter_by(name=data['name']).first()
        if existing:
            return jsonify({'error': 'Region already exists'}), 409
        region = Region(
            name=data['name'],
            province=data.get('province', ''),
            latitude=data.get('latitude', 0),
            longitude=data.get('longitude', 0)
        )
        db.session.add(region)
        db.session.commit()
        logger.info(f"Region created: {region.name}")
        return jsonify({'id': region.id, 'name': region.name, 'message': 'Region created successfully'}), 201
    except Exception as e:
        logger.error(f"Error creating region: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@data_bp.route('/regions/<int:region_id>', methods=['PUT'])
def update_region(region_id):
    """Update region"""
    try:
        region = Region.query.get(region_id)
        if not region:
            return jsonify({'error': 'Region not found'}), 404
        data = request.get_json()
        region.name = data.get('name', region.name)
        region.province = data.get('province', region.province)
        region.latitude = data.get('latitude', region.latitude)
        region.longitude = data.get('longitude', region.longitude)
        db.session.commit()
        logger.info(f"Region updated: {region.name}")
        return jsonify({'id': region.id, 'name': region.name, 'message': 'Region updated successfully'}), 200
    except Exception as e:
        logger.error(f"Error updating region: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@data_bp.route('/regions/<int:region_id>', methods=['DELETE'])
def delete_region(region_id):
    """Delete region"""
    try:
        region = Region.query.get(region_id)
        if not region:
            return jsonify({'error': 'Region not found'}), 404
        db.session.delete(region)
        db.session.commit()
        logger.info(f"Region deleted: {region.name}")
        return jsonify({'message': 'Region deleted successfully'}), 200
    except Exception as e:
        logger.error(f"Error deleting region: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@data_bp.route('/prices', methods=['GET'])
def get_prices():
    """Get price data"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        days = request.args.get('days', 30, type=int)
        exporter = DataExporter()
        df = exporter.export_prices(product_id, region_id, days=days)
        if df.empty:
            return jsonify([]), 200
        return jsonify(df.to_dict('records')), 200
    except Exception as e:
        logger.error(f"Error getting prices: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/prices', methods=['POST'])
def add_price():
    """Add price data"""
    try:
        data = request.get_json()
        if not all(k in data for k in ['product_id', 'region_id', 'price', 'date']):
            return jsonify({'error': 'Missing required fields'}), 400
        price = Price(
            product_id=data['product_id'],
            region_id=data['region_id'],
            price=data['price'],
            date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
            source=data.get('source', 'manual')
        )
        db.session.add(price)
        db.session.commit()
        logger.info(f"Price added: product_id={data['product_id']}, region_id={data['region_id']}")
        return jsonify({'id': price.id, 'message': 'Price added successfully'}), 201
    except Exception as e:
        logger.error(f"Error adding price: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@data_bp.route('/weather', methods=['GET'])
def get_weather():
    """Get weather data"""
    try:
        region_id = request.args.get('region_id', type=int)
        days = request.args.get('days', 30, type=int)
        exporter = DataExporter()
        df = exporter.export_weather(region_id, days=days)
        if df.empty:
            return jsonify([]), 200
        return jsonify(df.to_dict('records')), 200
    except Exception as e:
        logger.error(f"Error getting weather: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/collect', methods=['POST'])
def collect_data():
    """Trigger data collection"""
    try:
        days = request.args.get('days', 365, type=int)
        collector = DataCollector()
        data = collector.collect_all_data(days=days)
        loader = DataLoader(db)
        price_loaded, price_skipped = loader.load_prices(data['prices'])
        weather_loaded, weather_skipped = loader.load_weather(data['weather'])
        logger.info(f"Data collection completed: {price_loaded} prices, {weather_loaded} weather records")
        return jsonify({
            'prices_loaded': price_loaded,
            'prices_skipped': price_skipped,
            'weather_loaded': weather_loaded,
            'weather_skipped': weather_skipped,
            'message': 'Data collection completed'
        }), 200
    except Exception as e:
        logger.error(f"Error collecting data: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/collect/product', methods=['POST'])
def collect_product_data():
    """Collect data for a specific product"""
    try:
        data = request.get_json()
        product = data.get('product')
        days = data.get('days', 365)
        if not product:
            return jsonify({'error': 'Product name is required'}), 400
        collector = DataCollector()
        collected_data = collector.collect_product_data(product, days=days)
        loader = DataLoader(db)
        price_loaded, price_skipped = loader.load_prices(collected_data['prices'])
        weather_loaded, weather_skipped = loader.load_weather(collected_data['weather'])
        logger.info(f"Product data collection completed for {product}")
        return jsonify({
            'product': product,
            'prices_loaded': price_loaded,
            'prices_skipped': price_skipped,
            'weather_loaded': weather_loaded,
            'weather_skipped': weather_skipped,
            'message': 'Product data collection completed'
        }), 200
    except Exception as e:
        logger.error(f"Error collecting product data: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/collect/region', methods=['POST'])
def collect_region_data():
    """Collect data for a specific region"""
    try:
        data = request.get_json()
        region = data.get('region')
        days = data.get('days', 365)
        if not region:
            return jsonify({'error': 'Region name is required'}), 400
        collector = DataCollector()
        collected_data = collector.collect_region_data(region, days=days)
        loader = DataLoader(db)
        price_loaded, price_skipped = loader.load_prices(collected_data['prices'])
        weather_loaded, weather_skipped = loader.load_weather(collected_data['weather'])
        logger.info(f"Region data collection completed for {region}")
        return jsonify({
            'region': region,
            'prices_loaded': price_loaded,
            'prices_skipped': price_skipped,
            'weather_loaded': weather_loaded,
            'weather_skipped': weather_skipped,
            'message': 'Region data collection completed'
        }), 200
    except Exception as e:
        logger.error(f"Error collecting region data: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/export/prices', methods=['GET'])
def export_prices():
    """Export price data"""
    try:
        product_id = request.args.get('product_id', type=int)
        region_id = request.args.get('region_id', type=int)
        days = request.args.get('days', 365, type=int)
        format_type = request.args.get('format', 'json')
        exporter = DataExporter()
        df = exporter.export_prices(product_id, region_id, days=days)
        if format_type == 'csv':
            csv_data = df.to_csv(index=False)
            return csv_data, 200, {'Content-Type': 'text/csv'}
        else:
            return jsonify(df.to_dict('records')), 200
    except Exception as e:
        logger.error(f"Error exporting prices: {str(e)}")
        return jsonify({'error': str(e)}), 500

@data_bp.route('/export/weather', methods=['GET'])
def export_weather():
    """Export weather data"""
    try:
        region_id = request.args.get('region_id', type=int)
        days = request.args.get('days', 365, type=int)
        format_type = request.args.get('format', 'json')
        exporter = DataExporter()
        df = exporter.export_weather(region_id, days=days)
        if format_type == 'csv':
            csv_data = df.to_csv(index=False)
            return csv_data, 200, {'Content-Type': 'text/csv'}
        else:
            return jsonify(df.to_dict('records')), 200
    except Exception as e:
        logger.error(f"Error exporting weather: {str(e)}")
        return jsonify({'error': str(e)}), 500
