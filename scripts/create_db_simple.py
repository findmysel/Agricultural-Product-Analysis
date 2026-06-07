"""
Simple database creation script
"""
import mysql.connector
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_database():
    """Create database if not exists"""
    try:
        # Connect without database
        conn = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            port=int(os.getenv('DB_PORT', '3306')),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', '')
        )
        
        cursor = conn.cursor()
        
        # Create database
        db_name = os.getenv('DB_NAME', 'agricultural_price_prediction')
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        
        print(f"✓ Database '{db_name}' created successfully!")
        
        # Show databases
        cursor.execute("SHOW DATABASES")
        print("\n📋 Available databases:")
        for (db,) in cursor:
            print(f"  - {db}")
        
        cursor.close()
        conn.close()
        
        return True
        
    except mysql.connector.Error as err:
        print(f"✗ Error: {err}")
        return False

if __name__ == '__main__':
    create_database()
