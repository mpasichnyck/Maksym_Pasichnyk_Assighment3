sales_data = [
    {"product": "Смартфон", "category": "Електроніка", "quantity": 1, "price": 15000},
    {"product": "Книга 'Python для всіх'", "category": "Книги", "quantity": 2, "price": 700},
    {"product": "Навушники", "category": "Електроніка", "quantity": 2, "price": 2500},
    {"product": "Чайник", "category": "Побутова техніка", "quantity": 1, "price": 1200},
    {"product": "Книга 'Алгоритми'", "category": "Книги", "quantity": 1, "price": 900},
    {"product": "Ноутбук", "category": "Електроніка", "quantity": 1, "price": 32000},
    {"product": "Худі", "category": "Одяг", "quantity": 12, "price": 1819},
    {"product": "Джинси", "category": "Одяг", "quantity": 6, "price": 2215}
]
category_report={}
for sales in sales_data:
    if sales["category"] in category_report:
        continue
    else:
        category_report[sales["category"]]={"total_revenue": 0, "total_items_sold": 0}
for sales in sales_data:
    for category in category_report:
        if sales["category"] == category:
            category_report[category]["total_revenue"] += sales["price"]*sales["quantity"]
            category_report[category]["total_items_sold"] += sales["quantity"]
max=0
most_profitable="none"
for category, revenue in category_report.items():
    if revenue["total_revenue"] > max:
        max=revenue["total_revenue"]
        most_profitable = category
print(category_report)
print(f"Найбільший заробіток прийшов з категорії {most_profitable} - {max}")
