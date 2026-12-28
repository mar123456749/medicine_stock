"""Шар логіки: лише розрахунки. Тут немає print, open та input."""


def days_left(quantity, daily_use):
    """На скільки повних днів вистачить запасу. None, якщо ліки не витрачають."""
    try:
        return quantity // daily_use
    except ZeroDivisionError:
        return None


def get_status(days, low_stock_days):
    """Словесна оцінка запасу."""
    if days is None:
        return "не витрачається"
    if days < low_stock_days:
        return "ЗАМОВИТИ"
    return "достатньо"


def analyze_stock(items, low_stock_days):
    """Додає до кожного запису кількість днів і статус."""
    result = []
    for item in items:
        days = days_left(item["quantity"], item["daily_use"])
        result.append({
            "name": item["name"],
            "quantity": item["quantity"],
            "days": days,
            "status": get_status(days, low_stock_days),
        })
    return result


def count_to_order(result):
    """Скільки позицій треба замовити."""
    return sum(1 for item in result if item["status"] == "ЗАМОВИТИ")
