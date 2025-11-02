list = ['English', 'інформація', 'android', 'Windows', 'Добрий день', 'матриця', 'актова зала', 'біоресурси', 'єдиний', 'кава'] 

print('Заданий список:', list)

def filter_list(input_list):
    UKR_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"

    def get_sort_key(s):
        s_lower = s.lower()
        
        #  0 для українських, 1 для латинських
        group = 0
        if not s_lower or s_lower[0] not in UKR_ALPHABET:
            group = 1 # латинські символи
        return (group, s_lower)

    # вбудована функцію sorted() з нашим ключем
    return sorted(input_list, key=get_sort_key)
        
result = filter_list(list)

print('Відфільтрований список:', result)
