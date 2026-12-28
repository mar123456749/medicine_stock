"""Налаштування: шляхи й константи. Більше нічого."""
from pathlib import Path

# config.py лежить в app/, тому до кореня проєкту піднімаємось двічі
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "stock.csv"

# Якщо запасу менше ніж на стільки днів, час замовляти
LOW_STOCK_DAYS = 14
