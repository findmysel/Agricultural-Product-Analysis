"""
Database models for Agricultural Price Prediction System
"""
from datetime import datetime

def get_db():
    """获取数据库实例，避免循环导入"""
    from app import db
    return db

# 为了避免导入时的循环依赖，我们延迟导入db
# 这些模型会在routes中使用时动态绑定到db实例

class BaseModel:
    """基础模型类"""
    pass

class Product(BaseModel):
    """Agricultural product model"""
    __tablename__ = 'products'
    
    def __init__(self):
        db = get_db()
        self.id = db.Column(db.Integer, primary_key=True)
        self.name = db.Column(db.String(100), nullable=False, unique=True)
        self.category = db.Column(db.String(50), nullable=False)
        self.unit = db.Column(db.String(20), default='kg')
        self.description = db.Column(db.Text)
        self.created_at = db.Column(db.DateTime, default=datetime.utcnow)
        self.updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
        
        self.prices = db.relationship('Price', backref='product', lazy=True, cascade='all, delete-orphan')
        self.predictions = db.relationship('Prediction', backref='product', lazy=True, cascade='all, delete-orphan')

class Region(BaseModel):
    """Region model for Beijing-Tianjin-Hebei area"""
    __tablename__ = 'regions'
    
    def __init__(self):
        db = get_db()
        self.id = db.Column(db.Integer, primary_key=True)
        self.name = db.Column(db.String(100), nullable=False, unique=True)
        self.province = db.Column(db.String(50), nullable=False)
        self.latitude = db.Column(db.Float)
        self.longitude = db.Column(db.Float)
        self.created_at = db.Column(db.DateTime, default=datetime.utcnow)
        
        self.prices = db.relationship('Price', backref='region', lazy=True, cascade='all, delete-orphan')
        self.weather = db.relationship('Weather', backref='region', lazy=True, cascade='all, delete-orphan')

class Price(BaseModel):
    """Historical price data"""
    __tablename__ = 'prices'
    
    def __init__(self):
        db = get_db()
        self.id = db.Column(db.Integer, primary_key=True)
        self.product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
        self.region_id = db.Column(db.Integer, db.ForeignKey('regions.id'), nullable=False)
        self.price = db.Column(db.Float, nullable=False)
        self.date = db.Column(db.Date, nullable=False)
        self.source = db.Column(db.String(50))
        self.created_at = db.Column(db.DateTime, default=datetime.utcnow)
        
        self.__table_args__ = (db.UniqueConstraint('product_id', 'region_id', 'date', name='unique_price'),)

class Weather(BaseModel):
    """Weather data"""
    __tablename__ = 'weather'
    
    def __init__(self):
        db = get_db()
        self.id = db.Column(db.Integer, primary_key=True)
        self.region_id = db.Column(db.Integer, db.ForeignKey('regions.id'), nullable=False)
        self.date = db.Column(db.Date, nullable=False)
        self.temperature = db.Column(db.Float)
        self.humidity = db.Column(db.Float)
        self.precipitation = db.Column(db.Float)
        self.wind_speed = db.Column(db.Float)
        self.created_at = db.Column(db.DateTime, default=datetime.utcnow)
        
        self.__table_args__ = (db.UniqueConstraint('region_id', 'date', name='unique_weather'),)

class Prediction(BaseModel):
    """Price predictions"""
    __tablename__ = 'predictions'
    
    def __init__(self):
        db = get_db()
        self.id = db.Column(db.Integer, primary_key=True)
        self.product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
        self.region_id = db.Column(db.Integer, db.ForeignKey('regions.id'), nullable=False)
        self.predicted_price = db.Column(db.Float, nullable=False)
        self.actual_price = db.Column(db.Float)
        self.prediction_date = db.Column(db.Date, nullable=False)
        self.model_name = db.Column(db.String(50), nullable=False)
        self.confidence = db.Column(db.Float)
        self.created_at = db.Column(db.DateTime, default=datetime.utcnow)

class ModelMetrics(BaseModel):
    """Model performance metrics"""
    __tablename__ = 'model_metrics'
    
    def __init__(self):
        db = get_db()
        self.id = db.Column(db.Integer, primary_key=True)
        self.model_name = db.Column(db.String(50), nullable=False)
        self.product_id = db.Column(db.Integer, db.ForeignKey('products.id'))
        self.mape = db.Column(db.Float)
        self.rmse = db.Column(db.Float)
        self.mae = db.Column(db.Float)
        self.r2_score = db.Column(db.Float)
        self.evaluation_date = db.Column(db.DateTime, default=datetime.utcnow)
