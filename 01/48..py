def table_multiplication(number):
    print('Таблица умножения:')
    table_multi = []
    for num in range(1, number + 1):
        each_number = []
        for n in range(1, number + 1):
            result = num * n
            each_number.append(result)
        table_multi.append(each_number)
    return table_multi


number = input('Введите число:').strip()
if not number:
    print('Пустой ввод')
elif number.isdigit():
    number = int(number)
    table_ = table_multiplication(number)
    for _ in table_:
        print(*_)
else:
    print('Введите число')
