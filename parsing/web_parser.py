# parsing/web_parser.py - УПРОЩЕННАЯ РАБОЧАЯ ВЕРСИЯ
import time
import pandas as pd
from typing import List, Dict
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import os

class DynamicWebParser:
    def __init__(self, headless=True):
        chrome_options = Options()
        if headless:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        print("Браузер запущен")
    
    def get_page(self, url):
        self.driver.get(url)
        time.sleep(2)
        return self.driver.page_source
    
    def close(self):
        self.driver.quit()
        print("Браузер закрыт")

class HabrParser(DynamicWebParser):
    def parse_articles(self, pages=2):
        all_articles = []
        
        for page in range(1, pages + 1):
            print(f"Страница {page}/{pages}")
            url = f"https://habr.com/ru/all/page{page}/"
            html = self.get_page(url)
            soup = BeautifulSoup(html, 'html.parser')
            
            # Ищем статьи
            articles = soup.find_all('article')
            print(f"  Найдено статей: {len(articles)}")
            
            for art in articles[:5]:  # Берем первые 5
                try:
                    title_elem = art.find(['h2', 'h3', 'a'], class_=lambda x: x and 'title' in str(x))
                    title = title_elem.text.strip() if title_elem else "Нет заголовка"
                    
                    link_elem = art.find('a', href=True)
                    link = link_elem['href'] if link_elem else ""
                    if link and not link.startswith('http'):
                        link = f"https://habr.com{link}"
                    
                    all_articles.append({
                        'title': title[:100],
                        'link': link,
                        'page': page,
                        'time': time.strftime('%Y-%m-%d %H:%M:%S')
                    })
                except:
                    continue
            
            time.sleep(1)
        
        self.close()
        print(f"Всего собрано: {len(all_articles)} статей")
        return all_articles
    
    def save_csv(self, data, filename):
        if data:
            df = pd.DataFrame(data)
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            print(f"Сохранено в {filename}")
            return True
        return False
