import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from parsing.web_parser import HabrParser
from utils.data_saver import DataSaver

def parse_habr_articles():
    """Парсинг статей с Habr"""
    print("=" * 60)
    print("ЧАСТЬ 2: ПАРСИНГ ДИНАМИЧЕСКОГО САЙТА")
    print("Сайт: Habr.com")
    print("=" * 60)
    
    with HabrParser(headless=True) as parser:
        print("\nНачинаю парсинг...")
        articles = parser.parse_articles(page_count=2)
        
        if articles:
            DataSaver.save_to_csv(
                articles,
                'parsing/data/habr_articles.csv'
            )
            
            DataSaver.print_data_summary(articles, "статей с Habr")
        else:
            print("Не удалось получить статьи")
        
        return articles

def main():
    habr_data = parse_habr_articles()
    
    if habr_data:
        print("\n" + "=" * 60)
        print("Парсинг успешно завершен!")
        print(f"Собрано {len(habr_data)} статей")
        print(f"Файл: parsing/data/habr_articles.csv")
        print("=" * 60)

if __name__ == "__main__":
    main()