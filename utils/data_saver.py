# utils/data_saver.py
import pandas as pd
import os
from typing import List, Dict

class DataSaver:
    @staticmethod
    def save_to_csv(data: List[Dict], filename: str):
        if not data:
            print("Нет данных")
            return False
        try:
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            df = pd.DataFrame(data)
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            print(f"✓ CSV: {filename} ({len(df)} записей)")
            return True
        except Exception as e:
            print(f"✗ Ошибка: {e}")
            return False
