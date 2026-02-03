import requests
import pandas as pd
import os
from typing import Dict, List

class APIDataCollector:
    def __init__(self, api_name: str):
        self.api_name = api_name
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "StudentDataCollector/1.0",
            "Accept": "application/json"
        })
    
    def make_request(self, endpoint: str) -> Dict:
        try:
            url = f"https://www.cbr-xml-daily.ru{endpoint}"
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Ошибка: {e}")
            return {}
    
    def save_to_csv(self, data: List[Dict], filename: str):
        if not data:
            print("Нет данных для сохранения")
            return
        
        df = pd.DataFrame(data)
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        df.to_csv(filename, index=False, encoding="utf-8-sig")
        print(f"Данные сохранены в {filename}")
        print(f"Всего записей: {len(df)}")
        print("\nПервые 5 записей:")
        print(df.head().to_string())

class CurrencyDataCollector(APIDataCollector):
    def __init__(self):
        super().__init__("cbr")
    
    def get_daily_rates(self) -> List[Dict]:
        data = self.make_request("/daily_json.js")
        if not data:
            return []
        
        rates = []
        date = data["Date"][:10]
        
        for code, currency in data["Valute"].items():
            rates.append({
                "date": date,
                "code": code,
                "name": currency["Name"],
                "nominal": currency["Nominal"],
                "value": currency["Value"],
                "previous": currency["Previous"]
            })
        
        return rates
