#!/usr/bin/env python
"""
Simple backend server for testing frontend
"""
from flask import Flask, jsonify
from flask_cors import CORS
import json
from datetime import datetime, timedelta
import random

app = Flask(__name__)
CORS(app)

# Mock data
PRODUCTS = [
    {'id': 1, 'name': '白菜', 'category': '蔬菜', 'unit': 'kg'},
    {'id': 2, 'name': '番茄', 'category': '蔬菜', 'unit': 'kg'},
    {'id': 3, 'name': '黄瓜', 'category': '蔬菜', 'unit': 'kg'},
    {'id': 4, 'name': '辣椒', 'category': '蔬菜', 'unit': 'kg'},
    {'id': 5, 'name': '豆角', 'category': '蔬菜', 'unit': 'kg'},
    {'id': 6, 'name': '苹果', 'category': '水果', 'unit': 'kg'},
    {'id': 7, 'name': '梨', 'category': '水果', 'unit': 'kg'},
    {'id': 8, 'name': '香蕉', 'category': '水果', 'unit': 'kg'},
    {'id': 9, 'name': '葡萄', 'category': '水果', 'unit': 'kg'},
    {'id': 10, 'name': '橙子', 'category': '水果', 'unit': 'kg'},
    {'id': 11, 'name': '土豆', 'category': '根茎', 'unit': 'kg'},
    {'id': 12, 'name': '洋葱', 'category': '根茎', 'unit': 'kg'},
]

REGIONS = [
    {'id': 1, 'name': '北京', 'province': '北京'},
    {'id': 2, 'name': '天津', 'province': '天津'},
    {'id': 3, 'name': '石家庄', 'province': '河北'},
    {'id': 4, 'name': '保定', 'province': '河北'},
    {'id': 5, 'name': '邯郸', 'province': '河北'},
    {'id': 6, 'name': '唐山', 'province': '河北'},
    {'id': 7, 'name': '廊坊', 'province': '河北'},
    {'id': 8, 'name': '沧州', 'province': '河北'},
    {'id': 9, 'name': '衡水', 'province': '河北'},
    {'id': 10, 'name': '邢台', 'province': '河北'},
]

MODELS = [
    {'id': 1, 'name': 'XGBoost', 'mape': 12.5, 'rmse': 0.45, 'r2': 0.88},
    {'id': 2, 'name': 'LightGBM', 'mape': 13.2, 'rmse': 0.48, 'r2': 0.86},
    {'id': 3, 'name': 'Random Forest', 'mape': 14.1, 'rmse': 0.52, 'r2': 0.84},
    {'id': 4, 'name': 'ARIMA', 'mape': 15.3, 'rmse': 0.58, 'r2': 0.81},
    {'id': 5, 'name': 'Prophet', 'mape': 14.8, 'rmse': 0.55, 'r2': 0.82},
    {'id': 6, 'name': 'LSTM', 'mape': 11.9, 'rmse': 0.42, 'r2': 0.89},
    {'id': 7, 'name': 'GRU', 'mape': 12.3, 'rmse': 0.44, 'r2': 0.88},
    {'id': 8, 'name': 'Attention-LSTM', 'mape': 11.5, 'rmse': 0.40, 'r2': 0.90},
]

# Health check
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'ok',
        'message': 'Backend is running',
        'timestamp': datetime.now().isoformat()
    })

# Dashboard stats
@app.route('/api/dashboard/stats', methods=['GET'])
def dashboard_stats():
    return jsonify({
        'total_data': 12458,
        'products': len(PRODUCTS),
        'regions': len(REGIONS),
        'models': len(MODELS),
        'last_update': datetime.now().isoformat()
    })

# Get products
@app.route('/api/products', methods=['GET'])
def get_products():
    return jsonify(PRODUCTS)

# Get regions
@app.route('/api/regions', methods=['GET'])
def get_regions():
    return jsonify(REGIONS)

# Get models
@app.route('/api/models', methods=['GET'])
def get_models():
    return jsonify(MODELS)

# Get price data
@app.route('/api/prices', methods=['GET'])
def get_prices():
    prices = []
    base_date = datetime.now() - timedelta(days=90)
    
    for product in PRODUCTS[:3]:  # Sample data for first 3 products
        for region in REGIONS[:3]:  # Sample data for first 3 regions
            for day in range(90):
                current_date = base_date + timedelta(days=day)
                base_price = random.uniform(2, 15)
                trend = day * 0.01
                seasonality = 2 * (day % 30) / 30
                noise = random.gauss(0, 0.5)
                price = max(0.5, base_price + trend + seasonality + noise)
                
                prices.append({
                    'product_id': product['id'],
                    'product_name': product['name'],
                    'region_id': region['id'],
                    'region_name': region['name'],
                    'date': current_date.strftime('%Y-%m-%d'),
                    'price': round(price, 2)
                })
    
    return jsonify(prices[-30:])  # Return last 30 records

# Get predictions
@app.route('/api/predictions', methods=['GET'])
def get_predictions():
    predictions = []
    base_date = datetime.now()
    
    for product in PRODUCTS[:3]:
        for region in REGIONS[:3]:
            for day in range(1, 31):
                future_date = base_date + timedelta(days=day)
                predicted_price = random.uniform(2, 15)
                
                predictions.append({
                    'product_id': product['id'],
                    'product_name': product['name'],
                    'region_id': region['id'],
                    'region_name': region['name'],
                    'date': future_date.strftime('%Y-%m-%d'),
                    'predicted_price': round(predicted_price, 2),
                    'model_name': 'XGBoost'
                })
    
    return jsonify(predictions[:30])

# Get system info
@app.route('/api/system/info', methods=['GET'])
def system_info():
    return jsonify({
        'system_name': '京津冀农产品价格预测及可视化分析系统',
        'version': '1.0.0',
        'database': 'MySQL 8.0',
        'cache': 'Redis 5.0',
        'status': 'running',
        'timestamp': datetime.now().isoformat()
    })

# Dashboard routes
@app.route('/api/dashboard/statistics', methods=['GET'])
def dashboard_statistics():
    return jsonify({
        'total_data': 12458,
        'products': len(PRODUCTS),
        'regions': len(REGIONS),
        'models': len(MODELS)
    })

@app.route('/api/dashboard/system-status', methods=['GET'])
def dashboard_system_status():
    return jsonify({
        'system_name': '京津冀农产品价格预测及可视化分析系统',
        'version': '1.0.0',
        'database': 'MySQL 8.0',
        'cache': 'Redis 5.0',
        'status': 'running'
    })

# Data routes
@app.route('/api/data/products', methods=['GET'])
def data_products():
    return jsonify(PRODUCTS)

@app.route('/api/data/regions', methods=['GET'])
def data_regions():
    return jsonify(REGIONS)

@app.route('/api/data/prices', methods=['GET'])
def data_prices():
    prices = []
    base_date = datetime.now() - timedelta(days=90)

    for product in PRODUCTS[:3]:
        for region in REGIONS[:3]:
            for day in range(90):
                current_date = base_date + timedelta(days=day)
                base_price = random.uniform(2, 15)
                trend = day * 0.01
                seasonality = 2 * (day % 30) / 30
                noise = random.gauss(0, 0.5)
                price = max(0.5, base_price + trend + seasonality + noise)

                prices.append({
                    'product_id': product['id'],
                    'product_name': product['name'],
                    'region_id': region['id'],
                    'region_name': region['name'],
                    'date': current_date.strftime('%Y-%m-%d'),
                    'price': round(price, 2)
                })

    return jsonify(prices[-30:])

# Model routes
@app.route('/api/model/models', methods=['GET'])
def model_models():
    return jsonify(MODELS)

@app.route('/api/model/metrics/best', methods=['GET'])
def model_metrics_best():
    return jsonify(MODELS[0])

# Prediction routes
@app.route('/api/prediction/predictions', methods=['GET'])
def prediction_predictions():
    predictions = []
    base_date = datetime.now()

    for product in PRODUCTS[:3]:
        for region in REGIONS[:3]:
            for day in range(1, 31):
                future_date = base_date + timedelta(days=day)
                predicted_price = random.uniform(2, 15)

                predictions.append({
                    'product_id': product['id'],
                    'product_name': product['name'],
                    'region_id': region['id'],
                    'region_name': region['name'],
                    'date': future_date.strftime('%Y-%m-%d'),
                    'predicted_price': round(predicted_price, 2),
                    'model_name': 'XGBoost'
                })

    return jsonify(predictions[:30])

if __name__ == '__main__':
    print("\n" + "="*70)
    print("  简单后端服务启动")
    print("="*70)
    print("\n✓ 服务地址: http://localhost:5000")
    print("✓ API地址: http://localhost:5000/api")
    print("✓ 健康检查: http://localhost:5000/api/health")
    print("\n" + "="*70 + "\n")

    app.run(host='0.0.0.0', port=5000, debug=True)

