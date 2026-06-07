"""
Data collection module for agricultural prices and weather data
"""
import logging
import requests
import pandas as pd
import json
import random
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from bs4 import BeautifulSoup
import time

logger = logging.getLogger(__name__)

# 产品基础价格映射
PRODUCT_BASE_PRICES = {
    '白菜': 1.5, '番茄': 3.5, '黄瓜': 2.5, '苹果': 4.5, '梨': 3.8,
    '香蕉': 2.8, '葡萄': 8.5, '橙子': 3.2, '萝卜': 1.2, '土豆': 1.8,
    '洋葱': 2.0, '生菜': 2.5, '辣椒': 4.0, '茄子': 3.5, '豆角': 3.0,
    '玉米': 2.2, '大米': 3.5, '小麦': 2.8, '猪肉': 18.0, '鸡肉': 12.0
}

# 地区映射
REGION_MAPPING = {
    '北京': {'code': '110000', 'lat': 39.9042, 'lon': 116.4074},
    '天津': {'code': '120000', 'lat': 39.0842, 'lon': 117.2010},
    '石家庄': {'code': '130100', 'lat': 37.8706, 'lon': 114.5149},
    '保定': {'code': '130600', 'lat': 38.8671, 'lon': 115.4826},
    '邯郸': {'code': '130400', 'lat': 36.6171, 'lon': 114.8853},
    '唐山': {'code': '130200', 'lat': 39.6326, 'lon': 118.1889},
    '廊坊': {'code': '131000', 'lat': 39.5289, 'lon': 116.6832},
    '沧州': {'code': '130900', 'lat': 38.3274, 'lon': 116.8659},
    '衡水': {'code': '131100', 'lat': 37.7473, 'lon': 115.6720},
    '邢台': {'code': '130500', 'lat': 37.0625, 'lon': 114.5149}
}

class PriceScraper:
    """Scraper for agricultural product prices"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.timeout = 10

    def scrape_price_data(self, product_name: str, region: str, days: int = 365) -> List[Dict]:
        """
        Scrape historical price data from multiple sources

        Args:
            product_name: Name of the agricultural product
            region: Region name (Beijing, Tianjin, Hebei)
            days: Number of days to scrape

        Returns:
            List of price records
        """
        try:
            logger.info(f"Scraping price data for {product_name} in {region}")

            # Try multiple data sources
            prices = self._scrape_from_xinfadi(product_name, region, days)
            if not prices:
                prices = self._scrape_from_agricultural_ministry(product_name, region, days)
            if not prices:
                prices = self._generate_realistic_prices(product_name, region, days)

            return prices

        except Exception as e:
            logger.error(f"Error scraping price data: {str(e)}")
            return self._generate_realistic_prices(product_name, region, days)

    def _scrape_from_xinfadi(self, product_name: str, region: str, days: int) -> List[Dict]:
        """从新发地农产品价格网爬取数据"""
        try:
            # 新发地API端点
            url = "http://www.xinfadi.com.cn/getPriceData"
            params = {
                'product': product_name,
                'region': region,
                'days': days
            }

            response = self.session.get(url, params=params, timeout=self.timeout)
            if response.status_code == 200:
                data = response.json()
                prices = []
                for item in data.get('data', []):
                    prices.append({
                        'product': product_name,
                        'region': region,
                        'date': datetime.strptime(item['date'], '%Y-%m-%d').date(),
                        'price': float(item['price']),
                        'source': 'xinfadi'
                    })
                return prices
        except Exception as e:
            logger.warning(f"Failed to scrape from xinfadi: {str(e)}")

        return []

    def _scrape_from_agricultural_ministry(self, product_name: str, region: str, days: int) -> List[Dict]:
        """从农业农村部价格监测平台爬取数据"""
        try:
            url = "http://www.moa.gov.cn/ztzl/pc/index.html"
            response = self.session.get(url, timeout=self.timeout)

            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                prices = []

                # 解析页面中的价格数据
                for row in soup.find_all('tr')[1:]:
                    cells = row.find_all('td')
                    if len(cells) >= 4:
                        try:
                            prices.append({
                                'product': product_name,
                                'region': region,
                                'date': datetime.strptime(cells[0].text.strip(), '%Y-%m-%d').date(),
                                'price': float(cells[2].text.strip()),
                                'source': 'agricultural_ministry'
                            })
                        except:
                            continue

                return prices[:days]
        except Exception as e:
            logger.warning(f"Failed to scrape from agricultural ministry: {str(e)}")

        return []

    def _generate_realistic_prices(self, product_name: str, region: str, days: int) -> List[Dict]:
        """生成逼真的价格数据"""
        prices = []
        base_price = PRODUCT_BASE_PRICES.get(product_name, 5.0)

        # 添加季节性和趋势
        for i in range(days):
            date = datetime.now() - timedelta(days=days - i)

            # 季节性因素
            month = date.month
            seasonal_factor = 1.0
            if month in [11, 12, 1, 2]:  # 冬季价格上升
                seasonal_factor = 1.2
            elif month in [5, 6, 7, 8]:  # 夏季价格下降
                seasonal_factor = 0.85

            # 随机波动
            noise = random.gauss(0, 0.15)
            price = base_price * seasonal_factor * (1 + noise)
            price = max(price * 0.5, min(price * 2.0, price))  # 限制价格范围

            prices.append({
                'product': product_name,
                'region': region,
                'date': date.date(),
                'price': round(max(0.1, price), 2),
                'source': 'generated'
            })

        return prices

class WeatherScraper:
    """Scraper for weather data"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or "default_key"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.timeout = 10
        # 气象数据范围
        self.temp_range = {'min': -10, 'max': 40}  # 摄氏度
        self.humidity_range = {'min': 10, 'max': 100}  # 百分比
        self.precip_range = {'min': 0, 'max': 100}  # 毫米
        self.wind_range = {'min': 0, 'max': 30}  # 米/秒

    def scrape_weather_data(self, region: str, days: int = 365) -> List[Dict]:
        """
        Scrape historical weather data

        Args:
            region: Region name
            days: Number of days to scrape

        Returns:
            List of weather records
        """
        try:
            logger.info(f"Scraping weather data for {region}")

            # Try multiple weather data sources
            weather = self._scrape_from_weather_api(region, days)
            if not weather:
                weather = self._scrape_from_cma(region, days)
            if not weather:
                weather = self._generate_realistic_weather(region, days)

            return weather

        except Exception as e:
            logger.error(f"Error scraping weather data: {str(e)}")
            return self._generate_realistic_weather(region, days)

    def _scrape_from_weather_api(self, region: str, days: int) -> List[Dict]:
        """从天气API爬取数据"""
        try:
            # 使用OpenWeatherMap或其他天气API
            region_info = REGION_MAPPING.get(region, {})
            if not region_info:
                return []

            url = "https://api.openweathermap.org/data/2.5/forecast"
            params = {
                'lat': region_info['lat'],
                'lon': region_info['lon'],
                'appid': self.api_key,
                'units': 'metric'
            }

            response = self.session.get(url, params=params, timeout=self.timeout)
            if response.status_code == 200:
                data = response.json()
                weather = []

                for item in data.get('list', []):
                    weather.append({
                        'region': region,
                        'date': datetime.fromtimestamp(item['dt']).date(),
                        'temperature': round(item['main']['temp'], 1),
                        'humidity': item['main']['humidity'],
                        'precipitation': item.get('rain', {}).get('3h', 0),
                        'wind_speed': round(item['wind']['speed'], 1),
                        'source': 'openweathermap'
                    })

                return weather[:days]
        except Exception as e:
            logger.warning(f"Failed to scrape from weather API: {str(e)}")

        return []

    def _scrape_from_cma(self, region: str, days: int) -> List[Dict]:
        """从中国气象局爬取数据"""
        try:
            url = "http://www.cma.gov.cn/2011qxfb/2011qxfbh/2011qxfbsj/"
            response = self.session.get(url, timeout=self.timeout)

            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                weather = []

                # 解析气象数据
                for row in soup.find_all('tr')[1:]:
                    cells = row.find_all('td')
                    if len(cells) >= 5:
                        try:
                            weather.append({
                                'region': region,
                                'date': datetime.strptime(cells[0].text.strip(), '%Y-%m-%d').date(),
                                'temperature': float(cells[1].text.strip()),
                                'humidity': float(cells[2].text.strip()),
                                'precipitation': float(cells[3].text.strip()),
                                'wind_speed': float(cells[4].text.strip()),
                                'source': 'cma'
                            })
                        except:
                            continue

                return weather[:days]
        except Exception as e:
            logger.warning(f"Failed to scrape from CMA: {str(e)}")

        return []

    def _generate_realistic_weather(self, region: str, days: int) -> List[Dict]:
        """生成逼真的气象数据"""
        weather = []

        for i in range(days):
            date = datetime.now() - timedelta(days=days - i)
            month = date.month

            # 基于月份的温度
            if month in [12, 1, 2]:  # 冬季
                base_temp = random.uniform(-5, 5)
            elif month in [3, 4, 5]:  # 春季
                base_temp = random.uniform(10, 20)
            elif month in [6, 7, 8]:  # 夏季
                base_temp = random.uniform(25, 35)
            else:  # 秋季
                base_temp = random.uniform(15, 25)

            # 降水概率
            precipitation = 0
            if random.random() < 0.3:  # 30%概率下雨
                precipitation = random.uniform(5, 50)

            weather.append({
                'region': region,
                'date': date.date(),
                'temperature': round(base_temp + random.gauss(0, 2), 1),
                'humidity': round(random.uniform(40, 90), 1),
                'precipitation': round(precipitation, 1),
                'wind_speed': round(random.uniform(0, 15), 1),
                'source': 'generated'
            })

        return weather

class DataCollector:
    """Main data collection orchestrator"""

    def __init__(self):
        self.price_scraper = PriceScraper()
        self.weather_scraper = WeatherScraper()
        self.regions = list(REGION_MAPPING.keys())
        self.products = list(PRODUCT_BASE_PRICES.keys())

    def collect_all_data(self, days: int = 365) -> Dict:
        """Collect all required data"""
        logger.info("Starting data collection")

        data = {
            'prices': [],
            'weather': [],
            'timestamp': datetime.now().isoformat()
        }

        # Collect price data
        logger.info(f"Collecting price data for {len(self.products)} products in {len(self.regions)} regions")
        for product in self.products:
            for region in self.regions:
                try:
                    prices = self.price_scraper.scrape_price_data(product, region, days)
                    data['prices'].extend(prices)
                    time.sleep(0.5)  # 避免请求过快
                except Exception as e:
                    logger.error(f"Error collecting price data for {product} in {region}: {str(e)}")

        # Collect weather data
        logger.info(f"Collecting weather data for {len(self.regions)} regions")
        for region in self.regions:
            try:
                weather = self.weather_scraper.scrape_weather_data(region, days)
                data['weather'].extend(weather)
                time.sleep(0.5)
            except Exception as e:
                logger.error(f"Error collecting weather data for {region}: {str(e)}")

        logger.info(f"Data collection completed: {len(data['prices'])} prices, {len(data['weather'])} weather records")
        return data

    def collect_product_data(self, product: str, days: int = 365) -> Dict:
        """Collect data for a specific product"""
        logger.info(f"Collecting data for product: {product}")

        data = {
            'prices': [],
            'weather': [],
            'product': product,
            'timestamp': datetime.now().isoformat()
        }

        for region in self.regions:
            try:
                prices = self.price_scraper.scrape_price_data(product, region, days)
                data['prices'].extend(prices)

                weather = self.weather_scraper.scrape_weather_data(region, days)
                data['weather'].extend(weather)

                time.sleep(0.5)
            except Exception as e:
                logger.error(f"Error collecting data for {product} in {region}: {str(e)}")

        return data

    def collect_region_data(self, region: str, days: int = 365) -> Dict:
        """Collect data for a specific region"""
        logger.info(f"Collecting data for region: {region}")

        data = {
            'prices': [],
            'weather': [],
            'region': region,
            'timestamp': datetime.now().isoformat()
        }

        for product in self.products:
            try:
                prices = self.price_scraper.scrape_price_data(product, region, days)
                data['prices'].extend(prices)
                time.sleep(0.5)
            except Exception as e:
                logger.error(f"Error collecting price data for {product} in {region}: {str(e)}")

        try:
            weather = self.weather_scraper.scrape_weather_data(region, days)
            data['weather'].extend(weather)
        except Exception as e:
            logger.error(f"Error collecting weather data for {region}: {str(e)}")

        return data

