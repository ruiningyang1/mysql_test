"""
MySQL Database Configuration
Legacy e-commerce database - scheduled for migration to RDS
"""

# Database connection details
DB_CONFIG = {
    'connection': 'mysql',
    'host': '104.238.145.51',
    'port': 3306,
    'database': 'shop_db',
    'username': 'shop_user',
    'password': 'ShopUser!234'
}

DATABASE_URL = 'mysql://shop_user:ShopUser!234@104.238.145.51:3306/shop_db'

# Alternative formats
MYSQL_URI = 'mysql+pymysql://shop_user:ShopUser!234@104.238.145.51:3306/shop_db'
DB_DSN = 'mysql://shop_user:ShopUser!234@104.238.145.51:3306/shop_db'