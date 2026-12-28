"""Шар даних: читає CSV і перевіряє кожен рядок."""
import csv

from app.exceptions import DataFileError, InvalidRowError


def parse_row(row):
    """Перетворює рядок CSV на словник з числами або піднімає InvalidRowError."""
    try:
        name = row["name"]
        quantity = int(row["quantity"])
        daily_use = int(row["daily_use"])
    except KeyError as error:
        raise InvalidRowError(f"немає стовпця {error}") from error
    except (ValueError, TypeError) as error:
        raise InvalidRowError("кількість або витрата не є цілим числом") from error

    # Для Python -5 це нормальне число. Помилку бачимо лише ми, тому raise
    if quantity < 0 or daily_use < 0:
        raise InvalidRowError("від'ємне число")

    return {"name": name, "quantity": quantity, "daily_use": daily_use}


def load_stock(path):
    """Повертає два списки: придатні записи й попередження про погані рядки."""
    items = []
    warnings = []

    try:
        with open(path, encoding="utf-8-sig", newline="") as file:
            # start=2, бо перший рядок файла займають заголовки
            for number, row in enumerate(csv.DictReader(file), start=2):
                try:
                    items.append(parse_row(row))
                except InvalidRowError as error:
                    warnings.append(f"рядок {number} пропущено: {error}")
    except FileNotFoundError as error:
        raise DataFileError(f"Файл не знайдено: {path.name}") from error

    if not items:
        raise DataFileError(f"У файлі {path.name} немає придатних рядків")

    return items, warnings
