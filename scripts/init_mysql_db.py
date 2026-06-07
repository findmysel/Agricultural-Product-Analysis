#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Database initialization script with MySQL support
Initialize database tables and sample data
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import errorcode

# Load environment variables
env_path = Path(__file__).parent / '.env'
if env_path.exists():
    load_dotenv(env_path)

def get_db_config():
    """Get database configuration from environment variables"""
    return {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', 3306)),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', 'password'),
        'database': os.getenv('DB_NAME', 'agricultural_price_prediction')
    }

def create_database():
    """Create database if it doesn't exist"""
    config = get_db_config()
    db_name = config.pop('database')
    
    try:
        conn = mysql.connector.connect(**config)
        cursor = conn.cursor()
        
        # Create database
        create_db_query = f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
        cursor.execute(create_db_query)
        print(f"✓ 数据库 '{db_name}' 创建成功或已存在")
        
        cursor.close()
        conn.close()
        return True
        
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("✗ 用户名或密码错误")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("✗ 数据库不存在")
        else:
            print(f"✗ 错误: {err}")
        return False

def init_tables():
    """Initialize database tables using Flask app"""
    try:
        # Set up Flask app context
        from app import create_app, db
        
        app = create_app()
        
        with app.app_context():
            # Create all tables
            db.create_all()
            print("✓ 数据库表创建成功")
            
            # Initialize basic data
            init_sample_data(db)
            print("✓ 示例数据插入成功")
            
        return True
        
    except Exception as e:
        print(f"✗ 初始化表时出错: {e}")
        return False

def init_sample_data(db):
    """Initialize sample data"""
    from models.database import Product, Region
    from datetime import datetime
    
    # Products
    products_data = [
        {'name': '白菜', 'category': '蔬菜', 'unit': 'kg'},
        {'name': '番茄', 'category': '蔬菜', 'unit': 'kg'},
        {'name': '黄瓜', 'category': '蔬菜', 'unit': 'kg'},
        {'name': '辣椒', 'category': '蔬菜', 'unit': 'kg'},
        {'name': '豆角', 'category': '蔬菜', 'unit': 'kg'},
        {'name': '苹果', 'category': '水果', 'unit': 'kg'},
        {'name': '梨', 'category': '水果', 'unit': 'kg'},
        {'name': '香蕉', 'category': '水果', 'unit': 'kg'},
        {'name': '葡萄', 'category': '水果', 'unit': 'kg'},
        {'name': '橙子', 'category': '水果', 'unit': 'kg'},
        {'name': '土豆', 'category': '其他', 'unit': 'kg'},
        {'name': '洋葱', 'category': '其他', 'unit': 'kg'},
    ]
    
    # Regions
    regions_data = [
        {'name': '北京', 'province': '北京'},
        {'name': '天津', 'province': '天津'},
        {'name': '石家庄', 'province': '河北'},
        {'name': '保定', 'province': '河北'},
        {'name': '邯郸', 'province': '河北'},
        {'name': '唐山', 'province': '河北'},
        {'name': '廊坊', 'province': '河北'},
        {'name': '沧州', 'province': '河北'},
        {'name': '衡水', 'province': '河北'},
        {'name': '邢台', 'province': '河北'},
    ]
    
    # Insert products
    for prod in products_data:
        if not Product.query.filter_by(name=prod['name']).first():
            product = Product(**prod)
            db.session.add(product)
    
    # Insert regions
    for region in regions_data:
        if not Region.query.filter_by(name=region['name']).first():
            reg = Region(**region)
            db.session.add(reg)
    
    # Commit changes
    db.session.commit()

def main():
    """Main initialization function"""
    print("\n" + "="*60)
    print("  京津冀农产品价格预测系统 - 数据库初始化")
    print("  Agricultural Price Prediction System - DB Initialization")
    print("="*60 + "\n")
    
    # Get configuration
    config = get_db_config()
    print(f"数据库配置:")
    print(f"  主机: {config['host']}")
    print(f"  端口: {config['port']}")
    print(f"  用户: {config['user']}")
    print(f"  数据库: {config['database']}")
    print()
    
    # Step 1: Create database
    print("[1/2] 创建数据库...")
    if not create_database():
        print("✗ 数据库创建失败")
        sys.exit(1)
    
    # Step 2: Initialize tables
    print("\n[2/2] 初始化表和数据...")
    if not init_tables():
        print("✗ 表初始化失败")
        sys.exit(1)
    
    print("\n" + "="*60)
    print("✓ 数据库初始化完成!")
    print("="*60)
    print("\n现在可以启动系统:")
    print("  后端: python app.py")
    print("  前端: cd frontend && npm run dev\n")

if __name__ == '__main__':
    main()
