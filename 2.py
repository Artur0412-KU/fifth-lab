import json

dict_data = {
    "Шевченко": ["Тарас", "Григорович", 1814],
    "Франко": ["Іван", "Якович", 1856],
    "Косач-Квітка": ["Лариса", "Петрівна", 1871],
    "Сковорода": ["Григорій", "Савич", 1722],
    "Хмельницький": ["Богдан", "Михайлович", 1595],
    "Грушевський": ["Михайло", "Сергійович", 1866],
    "Костенко": ["Ліна", "Василівна", 1930],
    "Стус": ["Василь", "Семенович", 1938],
    "Забужко": ["Оксана", "Стефанівна", 1960],
    "Жадан": ["Сергій", "Вікторович", 1974]
}

filtename = 'filename.json'

try:
    with open(filtename, 'w', encoding='utf-8') as f:
        json.dump(dict_data, f, ensure_ascii=False, indent=4)
    print(f"Data successfully written to {filtename}")
except Exception as e:
    print(f"An error occurred while writing to the file: {e}")