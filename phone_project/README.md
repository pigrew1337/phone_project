1. после комита:
cd ~/phone_project/phone_project
2.запуск:
uv run python main.py
3: работа:
from phone import Phone
phone = Phone("Apple", "iPhone 17", 91500, "черный", 256, True)
print(phone1)                     # вывод
phone1.get_full_name()            # "Apple iPhone 17"
phone1.check_availability()       # "В наличии"
phone1.apply_discount(25)         # уменьшит цену на 25%
phone1.price                      # новая цена