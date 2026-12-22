name = input('Введите предложение:')
name = name.replace(' ', '').lower()
double = []
for char in name:
    if name.count(char) > 1 and char not in double:
        double.append(char)

if not double:
    print('Все символы уникальны')
else:
        formated = [f"'{char}'" for char in double]
        print('Cимволы', *formated, sep=',' , end= ' повторяются\n')
