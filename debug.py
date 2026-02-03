import sys
import os

print("ОТЛАДКА")
print("Текущая папка:", os.getcwd())
print("\nPython пути:")
for p in sys.path:
    print(" ", p)

print("\nПроверка структуры...")
folders = ['collecting_from_api', 'utils']
for folder in folders:
    if os.path.exists(folder):
        print(f"Папка {folder}/ существует")
        files = os.listdir(folder)
        print(f"Файлы: {files}")
    else:
        print(f"Папка {folder}/ НЕ существует")

print("\nПроверка импорта...")
try:
    from utils import config
    print("utils.config импортирован")
    print(f"API_CONFIG keys: {list(config.API_CONFIG.keys())}")
except ImportError as e:
    print(f"Ошибка импорта utils.config: {e}")

print("\nПроверка api_collector...")
try:
    from collecting_from_api import api_collector
    print("collecting_from_api.api_collector импортирован")
    
    if hasattr(api_collector, 'CurrencyDataCollector'):
        print("Класс CurrencyDataCollector найден")
    else:
        print("Класс CurrencyDataCollector НЕ найден")
        print("Доступные атрибуты:", dir(api_collector))
        
except ImportError as e:
    print(f"Ошибка импорта api_collector: {e}")