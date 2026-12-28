"""Шар показу: тільки тут вирішуємо, як результат виглядає на екрані."""


def print_report(result, to_order, warnings):
    print("ЗАЛИШКИ ЛІКІВ НА СКЛАДІ")
    print(f"{'Назва':<20}{'Кількість':>10}{'Днів':>7}  Статус")
    print("-" * 55)
    for item in result:
        days = "-" if item["days"] is None else item["days"]
        print(f"{item['name']:<20}{item['quantity']:>10}{days:>7}  {item['status']}")
    print("-" * 55)
    print(f"Усього позицій: {len(result)}, треба замовити: {to_order}")

    if warnings:
        print("\nПопередження:")
        for warning in warnings:
            print(f"  - {warning}")
