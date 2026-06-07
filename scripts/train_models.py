#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
模型训练脚本 - 使用真实数据训练所有模型
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import numpy as np
import pandas as pd
from datetime import datetime
import mysql.connector
import logging
import pickle

# 加载环境变量
env_path = Path(__file__).parent / '.env'
if env_path.exists():
    load_dotenv(env_path)

# 导入模型
from models.ml_models_complete import (
    ModelFactory, prepare_features, MODEL_BENCHMARKS
)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('model_training.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class ModelTrainer:
    """模型训练器"""
    
    def __init__(self):
        self.config = {
            'host': os.getenv('DB_HOST', 'localhost'),
            'port': int(os.getenv('DB_PORT', 3306)),
            'user': os.getenv('DB_USER', 'root'),
            'password': os.getenv('DB_PASSWORD', 'password'),
            'database': os.getenv('DB_NAME', 'agricultural_price_prediction')
        }
        self.trained_models = {}
        self.training_results = {}
        
    def get_training_data(self, product_id, region_id):
        """从数据库获取训练数据"""
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor(dictionary=True)
            
            # 获取价格数据
            query = """
            SELECT p.date, p.price, w.temperature, w.humidity, w.precipitation, w.wind_speed
            FROM prices p
            LEFT JOIN weather w ON DATE(p.date) = DATE(w.date) AND p.region_id = w.region_id
            WHERE p.product_id = %s AND p.region_id = %s
            ORDER BY p.date
            """
            cursor.execute(query, (product_id, region_id))
            rows = cursor.fetchall()
            
            cursor.close()
            conn.close()
            
            if not rows:
                logger.warning(f"产品 {product_id} 地区 {region_id} 无数据")
                return None
            
            # 转换为DataFrame
            df = pd.DataFrame(rows)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date')
            
            # 填充缺失的气象数据
            df['temperature'].fillna(20, inplace=True)
            df['humidity'].fillna(60, inplace=True)
            df['precipitation'].fillna(0, inplace=True)
            df['wind_speed'].fillna(2, inplace=True)
            
            logger.info(f"获取数据: 产品 {product_id}, 地区 {region_id}, 记录数 {len(df)}")
            return df
            
        except Exception as e:
            logger.error(f"获取数据失败: {str(e)}")
            return None
    
    def train_all_models(self, product_id=1, region_id=1):
        """训练所有模型"""
        logger.info(f"开始训练所有模型 - 产品: {product_id}, 地区: {region_id}")
        
        # 获取训练数据
        data = self.get_training_data(product_id, region_id)
        if data is None or len(data) < 30:
            logger.error("数据不足，无法训练")
            return False
        
        # 准备特征
        X = prepare_features(data)
        y = data['price'].values
        
        if len(X) < 30:
            logger.error("特征不足，无法训练")
            return False
        
        # 同步维度 - X可能因为dropna而更少
        min_len = min(len(X), len(y))
        X = X[:min_len]
        y = y[:min_len]
        
        logger.info(f"特征维度: {X.shape}, 目标变量维度: {y.shape}")
        
        # 训练每个模型
        models = ModelFactory.get_available_models()
        for model_name in models:
            try:
                logger.info(f"开始训练模型: {model_name}")
                model = ModelFactory.create_model(model_name)
                metrics = model.fit(X, y)
                
                self.trained_models[model_name] = model
                self.training_results[model_name] = {
                    'metrics': metrics,
                    'product_id': product_id,
                    'region_id': region_id,
                    'training_date': datetime.now().isoformat(),
                    'data_size': len(X)
                }
                
                logger.info(f"✓ {model_name} 训练完成 - R²: {metrics['r2']:.4f}, MAPE: {metrics['mape']:.2f}%")
                
            except Exception as e:
                logger.error(f"✗ {model_name} 训练失败: {str(e)}")
                continue
        
        return len(self.trained_models) > 0
    
    def save_models(self, output_dir="trained_models"):
        """保存训练好的模型"""
        os.makedirs(output_dir, exist_ok=True)
        
        for model_name, model in self.trained_models.items():
            try:
                filepath = os.path.join(output_dir, f"{model_name}_model.pkl")
                with open(filepath, 'wb') as f:
                    pickle.dump(model, f)
                logger.info(f"✓ 模型已保存: {filepath}")
            except Exception as e:
                logger.error(f"✗ 保存模型失败 {model_name}: {str(e)}")
    
    def print_summary(self):
        """打印训练总结"""
        print("\n" + "="*70)
        print("  模型训练完成总结")
        print("="*70 + "\n")
        
        print(f"训练模型数: {len(self.trained_models)}\n")
        print(f"{'模型名':<15} {'R²':<10} {'RMSE':<10} {'MAPE':<10} {'状态':<10}")
        print("-"*70)
        
        for model_name, result in self.training_results.items():
            metrics = result['metrics']
            r2 = metrics.get('r2', 0)
            rmse = metrics.get('rmse', 0)
            mape = metrics.get('mape', 0)
            status = "✓" if r2 > 0.7 else "△"
            
            print(f"{model_name:<15} {r2:<10.4f} {rmse:<10.4f} {mape:<10.2f}% {status:<10}")
        
        print("\n" + "="*70)
        
        # 找出最佳模型
        best_model = max(self.training_results.items(), 
                        key=lambda x: x[1]['metrics'].get('r2', 0))
        print(f"\n🏆 最佳模型: {best_model[0]}")
        print(f"   R² = {best_model[1]['metrics']['r2']:.4f}")
        print(f"   MAPE = {best_model[1]['metrics']['mape']:.2f}%")
        
        print("\n" + "="*70 + "\n")

def main():
    """主函数"""
    print("\n" + "="*70)
    print("  农产品价格预测系统 - 模型训练脚本")
    print("="*70 + "\n")
    
    trainer = ModelTrainer()
    
    # 训练模型 (使用第一个产品和第一个地区)
    success = trainer.train_all_models(product_id=1, region_id=1)
    
    if success:
        # 保存模型
        trainer.save_models()
        
        # 打印总结
        trainer.print_summary()
        
        logger.info("✓ 模型训练完成!")
        return 0
    else:
        logger.error("✗ 模型训练失败")
        return 1

if __name__ == '__main__':
    sys.exit(main())
