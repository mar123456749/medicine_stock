"""Точка входу: з'єднує шари й пояснює помилки людині."""
from app.config import DATA_FILE, LOW_STOCK_DAYS
from app.data_loader import load_stock
from app.exceptions import StockError
from app.report import print_report
from app.services import analyze_stock, count_to_order


def main():
    try:
        items, warnings = load_stock(DATA_FILE)
    except StockError as error:
        print(f"Помилка: {error}")
        print("Перевірте, чи є потрібний файл у папці data.")
        return

    result = analyze_stock(items, LOW_STOCK_DAYS)
    print_report(result, count_to_order(result), warnings)


if __name__ == "__main__":
    main()
