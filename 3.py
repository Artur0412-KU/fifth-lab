import json

filename = 'filename.json'

try:
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for surname, details in data.items():
        first_name, patronymic, birth_year = details
        print(f"{surname} {first_name} {patronymic} народився(лася) в {birth_year} році.")  
except FileNotFoundError:
    print(f"ПОМИЛКА: Файл '{filename}' не знайдено.")
    print("Будь ласка, переконайтеся, що цей скрипт знаходиться")
    print("в тій самій папці, що і файл 'users.json'.")
except json.JSONDecodeError:
    print(f"ПОМИЛКА: Файл '{filename}' не є коректним JSON-файлом.")
except Exception as e:
    print(f"Виникла неочікувана помилка: {e}")