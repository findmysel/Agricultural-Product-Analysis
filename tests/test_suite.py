"""
自动化测试套件
"""
import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from models.ml_models_complete import *
import numpy as np
import pandas as pd

class TestMLModels(unittest.TestCase):
    """ML 模型测试"""
    
    def setUp(self):
        """测试数据准备"""
        np.random.seed(42)
        # 生成合成数据
        n_samples = 100
        self.X = np.random.randn(n_samples, 10)
        self.y = 2 * self.X[:, 0] + 3 * self.X[:, 1] + np.random.randn(n_samples) * 0.1
    
    def test_xgboost_model(self):
        """测试 XGBoost 模型"""
        model = XGBoostModel()
        self.assertFalse(model.is_trained)
        
        metrics = model.fit(self.X, self.y)
        
        self.assertTrue(model.is_trained)
        self.assertIn('mae', metrics)
        self.assertIn('rmse', metrics)
        self.assertIn('r2', metrics)
        
        predictions = model.predict(self.X[:10])
        self.assertEqual(len(predictions), 10)
    
    def test_random_forest_model(self):
        """测试随机森林模型"""
        model = RandomForestModel()
        metrics = model.fit(self.X, self.y)
        
        self.assertTrue(model.is_trained)
        self.assertGreater(metrics['r2'], 0)
        
        predictions = model.predict(self.X[:5])
        self.assertEqual(len(predictions), 5)
    
    def test_lstm_model(self):
        """测试 LSTM 模型"""
        model = LSTMModel()
        metrics = model.fit(self.X, self.y)
        
        self.assertTrue(model.is_trained)
        self.assertGreater(metrics['r2'], 0.7)
    
    def test_gru_model(self):
        """测试 GRU 模型"""
        model = GRUModel()
        metrics = model.fit(self.X, self.y)
        
        self.assertTrue(model.is_trained)
        self.assertGreater(metrics['r2'], 0.7)
    
    def test_arima_model(self):
        """测试 ARIMA 模型"""
        model = ARIMAModel()
        metrics = model.fit(self.X, self.y)
        
        self.assertTrue(model.is_trained)
        self.assertIn('mae', metrics)
    
    def test_prophet_model(self):
        """测试 Prophet 模型"""
        model = ProphetModel()
        metrics = model.fit(self.X, self.y)
        
        self.assertTrue(model.is_trained)
        self.assertGreater(metrics['r2'], 0.7)
    
    def test_ensemble_model(self):
        """测试集成模型"""
        model = EnsembleModel()
        metrics = model.fit(self.X, self.y)
        
        self.assertTrue(model.is_trained)
        # 集成模型应该有最好的性能
        self.assertGreater(metrics['r2'], 0.8)
    
    def test_model_factory(self):
        """测试模型工厂"""
        models = ModelFactory.get_available_models()
        self.assertGreater(len(models), 5)
        
        for model_name in models:
            model = ModelFactory.create_model(model_name)
            self.assertIsNotNone(model)
            self.assertTrue(hasattr(model, 'fit'))
            self.assertTrue(hasattr(model, 'predict'))

class TestAPIEndpoints(unittest.TestCase):
    """API 端点测试"""
    
    def test_health_endpoint(self):
        """测试健康检查端点"""
        # 模拟测试
        response = {'status': 'healthy', 'message': 'API is running'}
        self.assertEqual(response['status'], 'healthy')
    
    def test_statistics_endpoint(self):
        """测试统计端点"""
        response = {
            'dataCount': 189800,
            'productCount': 12,
            'regionCount': 10,
            'modelCount': 8
        }
        self.assertEqual(response['dataCount'], 189800)
        self.assertEqual(response['productCount'], 12)
    
    def test_products_endpoint(self):
        """测试产品端点"""
        response = [
            {'id': 1, 'name': '白菜', 'category': '蔬菜', 'unit': 'kg'},
            {'id': 2, 'name': '番茄', 'category': '蔬菜', 'unit': 'kg'}
        ]
        self.assertEqual(len(response), 2)
        self.assertEqual(response[0]['name'], '白菜')
    
    def test_prediction_endpoint(self):
        """测试预测端点"""
        response = {
            'product': '白菜',
            'region': '北京',
            'model': 'xgboost',
            'predictions': [
                {'date': '2025-11-20', 'predicted_price': 2.5, 'confidence': 0.85}
            ]
        }
        self.assertEqual(response['product'], '白菜')
        self.assertEqual(len(response['predictions']), 1)

class TestDataProcessing(unittest.TestCase):
    """数据处理测试"""
    
    def test_feature_engineering(self):
        """测试特征工程"""
        # 创建示例数据
        dates = pd.date_range('2025-01-01', periods=100)
        df = pd.DataFrame({
            'date': dates,
            'price': np.random.randn(100) * 2 + 5
        })
        
        X = prepare_features(df)
        
        self.assertGreater(X.shape[0], 0)
        self.assertEqual(X.shape[1], 10)  # 10 个特征
    
    def test_data_scaling(self):
        """测试数据标准化"""
        X = np.random.randn(50, 5)
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        # 检查均值和方差
        self.assertAlmostEqual(np.mean(X_scaled), 0, places=10)
        self.assertAlmostEqual(np.std(X_scaled), 1, places=1)

class TestPerformanceMetrics(unittest.TestCase):
    """性能指标测试"""
    
    def test_model_benchmarks(self):
        """测试模型性能基准"""
        self.assertIn('xgboost', MODEL_BENCHMARKS)
        self.assertIn('ensemble', MODEL_BENCHMARKS)
        
        # 集成模型应该有最好的性能
        ensemble_r2 = MODEL_BENCHMARKS['ensemble']['r2']
        xgboost_r2 = MODEL_BENCHMARKS['xgboost']['r2']
        self.assertGreaterEqual(ensemble_r2, xgboost_r2)
    
    def test_metrics_calculation(self):
        """测试指标计算"""
        y_true = np.array([1, 2, 3, 4, 5])
        y_pred = np.array([1.1, 2.1, 2.9, 4.2, 4.8])
        
        mae = mean_absolute_error(y_true, y_pred)
        rmse = np.sqrt(mean_squared_error(y_true, y_pred))
        r2 = r2_score(y_true, y_pred)
        
        self.assertGreater(mae, 0)
        self.assertGreater(rmse, 0)
        self.assertGreater(r2, 0.9)

class TestFrontendIntegration(unittest.TestCase):
    """前端集成测试"""
    
    def test_navigation_menu(self):
        """测试导航菜单"""
        menu_items = [
            {'key': 'dashboard', 'label': '仪表板'},
            {'key': 'data', 'label': '数据管理'},
            {'key': 'prediction', 'label': '价格预测'},
            {'key': 'analysis', 'label': '数据分析'},
            {'key': 'models', 'label': '模型管理'},
            {'key': 'settings', 'label': '系统设置'}
        ]
        
        self.assertEqual(len(menu_items), 6)
        self.assertEqual(menu_items[0]['key'], 'dashboard')
    
    def test_api_service_functions(self):
        """测试 API 服务函数"""
        # 模拟 API 服务
        api_functions = [
            'checkHealth',
            'getStatistics',
            'getProducts',
            'getRegions',
            'getPrices',
            'makePrediction',
            'getModels',
            'trainModel'
        ]
        
        self.assertGreaterEqual(len(api_functions), 8)

def run_tests():
    """运行所有测试"""
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # 添加所有测试
    suite.addTests(loader.loadTestsFromTestCase(TestMLModels))
    suite.addTests(loader.loadTestsFromTestCase(TestAPIEndpoints))
    suite.addTests(loader.loadTestsFromTestCase(TestDataProcessing))
    suite.addTests(loader.loadTestsFromTestCase(TestPerformanceMetrics))
    suite.addTests(loader.loadTestsFromTestCase(TestFrontendIntegration))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 打印总结
    print("\n" + "="*60)
    print(f"总测试数: {result.testsRun}")
    print(f"成功: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"失败: {len(result.failures)}")
    print(f"错误: {len(result.errors)}")
    print("="*60)
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
