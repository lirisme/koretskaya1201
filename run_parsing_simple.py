print("ПАРСИНГ HABR")

try:
    from parsing.web_parser import HabrParser
    parser = HabrParser(headless=True)
    articles = parser.parse_articles(pages=2)
    
    if articles:
        parser.save_csv(articles, 'parsing/data/habr_articles.csv')
        print("Готово!")
        
        import pandas as pd
        df = pd.DataFrame(articles)
        print(f"\nПервые 3 записи:")
        print(df.head(3).to_string())
    else:
        print("Нет данных")
        
except Exception as e:
    print(f"Ошибка: {e}")
    import traceback
    traceback.print_exc()
