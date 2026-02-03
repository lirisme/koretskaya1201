from collecting_from_api.api_collector import CurrencyDataCollector

collector = CurrencyDataCollector()
print("Получаю курсы валют...")
rates = collector.get_daily_rates()
print(f"Получено {len(rates)} записей")
collector.save_to_csv(rates, "collecting_from_api/data/currency_rates.csv")
