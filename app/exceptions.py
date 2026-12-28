"""Власні винятки програми."""


class StockError(Exception):
    """База: спільний «предок» усіх помилок нашої програми."""


class DataFileError(StockError):
    """Файла з даними немає або в ньому немає жодного придатного рядка."""


class InvalidRowError(StockError):
    """Рядок у файлі містить неправильні дані."""
