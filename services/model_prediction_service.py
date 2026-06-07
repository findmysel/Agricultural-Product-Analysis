"""
模型预测服务 - 使用训练好的模型进行预测
"""
import os
import pickle
import numpy as np
import pandas as pd
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class ModelPredictionService:
    """模型预测服务"""
    
    def __init__(self, model_dir="trained_models"):
        self.model_dir = model_dir
        self.models = {}
        self.load_all_models()
    
    def load_all_models(self):
        """加载所有训练好的模型"""
        if not os.path.exists(self.model_dir):
            logger.warning(f"模型目录不存在: {self.model_dir}")
            return
        
        model_files = [f for f in os.listdir(self.model_dir) if f.endswith('.pkl')]
        
        for model_file in model_files:
            try:
                model_name = model_file.replace('_model.pkl', '')
                model_path = os.path.join(self.model_dir, model_file)
                
                with open(model_path, 'rb') as f:
                    model = pickle.load(f)
                
                self.models[model_name] = model
                logger.info(f"[OK] 模型已加载: {model_name}")
            except Exception as e:
                logger.error(f"[ERROR] 加载模型失败 {model_file}: {str(e)}")
    
    def predict(self, model_name, features):
        """使用指定模型进行预测
        
        Args:
            model_name: 模型名称 (xgboost, lstm, etc.)
            features: 特征数组 (n_samples, n_features)
        
        Returns:
            预测结果数组
        """
        if model_name not in self.models:
            raise ValueError(f"模型不存在: {model_name}")
        
        try:
            model = self.models[model_name]
            predictions = model.predict(features)
            return predictions
        except Exception as e:
            logger.error(f"预测失败: {str(e)}")
            raise
    
    def predict_ensemble(self, features):
        """使用所有模型进行预测，返回平均结果"""
        if not self.models:
            raise ValueError("没有可用的模型")
        
        predictions = []
        for model_name, model in self.models.items():
            try:
                pred = model.predict(features)
                predictions.append(pred)
            except Exception as e:
                logger.warning(f"模型 {model_name} 预测失败: {str(e)}")
        
        if not predictions:
            raise ValueError("所有模型预测都失败")
        
        # 返回平均预测
        return np.mean(predictions, axis=0)
    
    def get_model_list(self):
        """获取已加载模型列表"""
        return list(self.models.keys())
    
    def get_model_info(self):
        """获取模型信息"""
        info = []
        for model_name in self.models.keys():
            info.append({
                'name': model_name,
                'status': 'ready',
                'type': self._get_model_type(model_name)
            })
        return info
    
    def _get_model_type(self, model_name):
        """获取模型类型"""
        types = {
            'xgboost': 'ensemble',
            'lightgbm': 'ensemble',
            'random_forest': 'ensemble',
            'lstm': 'deep_learning',
            'gru': 'deep_learning',
            'arima': 'statistical',
            'prophet': 'statistical'
        }
        return types.get(model_name, 'unknown')

# 全局预测服务实例
_prediction_service = None

def get_prediction_service():
    """获取全局预测服务实例"""
    global _prediction_service
    if _prediction_service is None:
        _prediction_service = ModelPredictionService()
    return _prediction_service

def predict(model_name, features):
    """便捷预测函数"""
    service = get_prediction_service()
    return service.predict(model_name, features)

def predict_ensemble(features):
    """便捷集成预测函数"""
    service = get_prediction_service()
    return service.predict_ensemble(features)

def get_available_models():
    """获取可用模型列表"""
    service = get_prediction_service()
    return service.get_model_list()
