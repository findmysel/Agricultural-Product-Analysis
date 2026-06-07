#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generate large-scale realistic virtual data for the agricultural price prediction system
生成大规模真实虚拟数据
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import mysql.connector
from mysql.connector import errorcode
import random

# Load environment variables
env_path = Path(__file__).parent / '.env'
if env_path.exists():
    load_dotenv(env_path)

# Random seed for reproducibility
np.random.seed(42)
random.seed(42)

class DataGenerator:
    """Generate realistic agricultural price data"""
    
    def __init__(self):
        self.config = {
            'host': os.getenv('DB_HOST', 'localhost'),
            'port': int(os.getenv('DB_PORT', 3306)),
            'user': os.getenv('DB_USER', 'root'),
            'password': os.getenv('DB_PASSWORD', 'password'),
            'database': os.getenv('DB_NAME', 'agricultural_price_prediction')
        }
        
        # Product base prices
        self.base_prices = {
            '白菜': 1.5, '番茄': 3.5, '黄瓜': 2.5, '辣椒': 4.0,
            '豆角': 3.0, '苹果': 4.5, '梨': 3.8, '香蕉': 2.8,
            '葡萄': 8.5, '橙子': 3.2, '土豆': 1.8, '洋葱': 2.0
        }
        
        # Region coordinates
        self.regions = {
            '北京': (39.9042, 116.4074),
            '天津': (39.0842, 117.2010),
            '石家庄': (37.8706, 114.5149),
            '保定': (38.8671, 115.4826),
            '邯郸': (36.6171, 114.8853),
            '唐山': (39.6326, 118.1889),
            '廊坊': (39.5289, 116.6832),
            '沧州': (38.3274, 116.8659),
            '衡水': (37.7473, 115.6720),
            '邢台': (37.0625, 114.5149)
        }
    
    def generate_prices(self, product_name, region_name, days=1460):
        """Generate 4 years of realistic price data with trends and seasonality"""
        prices = []
        base_price = self.base_prices.get(product_name, 5.0)
        
        for i in range(days):
            date = datetime.now() - timedelta(days=days-i)
            
            # Seasonal factor (higher in winter)
            month = date.month
            if month in [11, 12, 1, 2]:
                seasonal_factor = np.random.normal(1.3, 0.15)
            elif month in [5, 6, 7, 8]:
                seasonal_factor = np.random.normal(0.85, 0.1)
            else:
                seasonal_factor = np.random.normal(1.0, 0.1)
            
            # Trend (slight upward trend)
            trend_factor = 1 + (i / days) * 0.2
            
            # Random walk component
            noise = np.random.normal(0, 0.1)
            
            # Calculate final price
            price = base_price * seasonal_factor * trend_factor * (1 + noise)
            price = max(price * 0.5, min(price * 2.0, price))  # Limit range
            price = round(max(0.5, price), 2)
            
            prices.append({
                'product': product_name,
                'region': region_name,
                'date': date.date(),
                'price': price,
                'source': 'generated'
            })
        
        return prices
    
    def generate_weather(self, region_name, days=1460):
        """Generate realistic weather data"""
        weather = []
        lat, lon = self.regions.get(region_name, (39.9, 116.4))
        
        for i in range(days):
            date = datetime.now() - timedelta(days=days-i)
            month = date.month
            
            # Temperature based on season
            if month in [12, 1, 2]:
                base_temp = -5
            elif month in [3, 4, 5]:
                base_temp = 15
            elif month in [6, 7, 8]:
                base_temp = 28
            else:
                base_temp = 12
            
            temperature = base_temp + np.random.normal(0, 3)
            humidity = 50 + np.random.normal(0, 15)
            humidity = max(10, min(100, humidity))
            
            # More rain in summer
            if month in [6, 7, 8, 9]:
                precipitation = np.random.gamma(2, 2)
            else:
                precipitation = np.random.gamma(1, 1)
            
            wind_speed = np.random.gamma(2, 1.5)
            
            weather.append({
                'region': region_name,
                'date': date.date(),
                'temperature': round(temperature, 2),
                'humidity': round(humidity, 2),
                'precipitation': round(precipitation, 2),
                'wind_speed': round(wind_speed, 2)
            })
        
        return weather
    
    def insert_prices(self, prices_data):
        """Insert price data into database"""
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor()
            
            print(f"Inserting {len(prices_data)} price records...")
            
            # First get product and region IDs
            cursor.execute("SELECT id, name FROM products")
            products_map = {row[1]: row[0] for row in cursor.fetchall()}
            
            cursor.execute("SELECT id, name FROM regions")
            regions_map = {row[1]: row[0] for row in cursor.fetchall()}
            
            query = """
            INSERT INTO prices (product_id, region_id, price, date, source)
            VALUES (%s, %s, %s, %s, %s)
            """
            
            inserted = 0
            for price in prices_data:
                try:
                    product_id = products_map.get(price['product'])
                    region_id = regions_map.get(price['region'])
                    if product_id and region_id:
                        cursor.execute(query, (
                            product_id,
                            region_id,
                            price['price'],
                            price['date'],
                            price['source']
                        ))
                        inserted += 1
                except mysql.connector.Error:
                    # Skip duplicate entries
                    pass
            
            conn.commit()
            print(f"[OK] Successfully inserted {inserted} price records")
            cursor.close()
            conn.close()
            return True
            
        except mysql.connector.Error as err:
            print(f"[ERROR] Error: {err}")
            return False
    
    def insert_weather(self, weather_data):
        """Insert weather data into database"""
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor()
            
            print(f"Inserting {len(weather_data)} weather records...")
            
            # First get region IDs
            cursor.execute("SELECT id, name FROM regions")
            regions_map = {row[1]: row[0] for row in cursor.fetchall()}
            
            query = """
            INSERT INTO weather (region_id, date, temperature, humidity, precipitation, wind_speed)
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            
            inserted = 0
            for w in weather_data:
                try:
                    region_id = regions_map.get(w['region'])
                    if region_id:
                        cursor.execute(query, (
                            region_id,
                            w['date'],
                            w['temperature'],
                            w['humidity'],
                            w['precipitation'],
                            w['wind_speed']
                        ))
                        inserted += 1
                except mysql.connector.Error:
                    pass
            
            conn.commit()
            print(f"[OK] Successfully inserted {inserted} weather records")
            cursor.close()
            conn.close()
            return True
            
        except mysql.connector.Error as err:
            print(f"[ERROR] Error: {err}")
            return False
    
    def generate_all_data(self):
        """Generate all price and weather data"""
        print("\n" + "="*60)
        print("  数据生成系统 - Data Generation System")
        print("="*60 + "\n")
        
        all_prices = []
        all_weather = []
        
        # Generate data for all products and regions
        products = list(self.base_prices.keys())
        regions = list(self.regions.keys())
        
        print(f"生成 {len(products)} 种农产品 × {len(regions)} 个地区 × 4 年数据\n")
        
        for product in products:
            for region in regions:
                print(f"  生成 {product} - {region} 数据...")
                prices = self.generate_prices(product, region, days=1460)
                all_prices.extend(prices)
        
        print(f"\n[OK] 生成 {len(all_prices)} 条价格数据")
        
        for region in regions:
            print(f"  生成 {region} 气象数据...")
            weather = self.generate_weather(region, days=1460)
            all_weather.extend(weather)
        
        print(f"[OK] 生成 {len(all_weather)} 条气象数据\n")
        
        # Insert into database
        print("[1/2] 插入价格数据...")
        self.insert_prices(all_prices)
        
        print("\n[2/2] 插入气象数据...")
        self.insert_weather(all_weather)
        
        print("\n" + "="*60)
        print("[OK] 数据生成完成!")
        print("="*60 + "\n")
        print(f"总记录数: {len(all_prices) + len(all_weather)}")
        print(f"  - 价格数据: {len(all_prices)}")
        print(f"  - 气象数据: {len(all_weather)}\n")

if __name__ == '__main__':
    generator = DataGenerator()
    generator.generate_all_data()
