from pprint import pprint
import csv
import re

# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ
# ваш код
header = contacts_list[0]
data = contacts_list[1:]

# 1. Приводим ФИО
for row in data:
    full_name = " ".join(row[:3])
    parts = full_name.split()
    row[0] = parts[0] if len(parts) > 0 else ""
    row[1] = parts[1] if len(parts) > 1 else ""
    row[2] = parts[2] if len(parts) > 2 else ""

# 2. Приводим телефоны
for row in data:
    phone = row[5]
    if phone:
        # Отделяем добавочный номер
        parts = re.split(r'\s*доб\.?\s*:?\s*', phone, maxsplit=1, flags=re.IGNORECASE)
        main_str = parts[0]
        ext = re.sub(r'\D', '', parts[1]) if len(parts) > 1 else None
        
        # Оставляем только цифры
        digits = re.sub(r'\D', '', main_str)
        
        # Нормализуем код страны
        if len(digits) == 11 and digits.startswith('8'):
            digits = '7' + digits[1:]
        elif len(digits) == 10:
            digits = '7' + digits
            
        # Собираем формат +7(999)999-99-99
        if len(digits) == 11:
            row[5] = re.sub(r'(\d)(\d{3})(\d{3})(\d{2})(\d{2})', r'+\1(\2)\3-\4-\5', digits)
            if ext:
                row[5] += f' доб.{ext}'

# 3. Убираем дубли по ФИ
contacts_dict = {}
for row in data:
    key = (row[0], row[1])
    if key not in contacts_dict:
        contacts_dict[key] = row
    else:
        existing = contacts_dict[key]
        for i in range(len(row)):
            if not existing[i] and row[i]:
                existing[i] = row[i]

contacts_list = [header] + list(contacts_dict.values())

# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=',')
    # Вместо contacts_list подставьте свой список
    datawriter.writerows(contacts_list)

print("\n✅ Готово! Проверь файл phonebook.csv в папке с проектом.")
pprint(contacts_list)