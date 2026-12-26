summa = input('Введите суму:').strip().replace(',', '.')
parts_summa = summa.split('.')
correct = True
for _ in parts_summa:
    if not _.isdigit():
        correct = False
        break
if len(parts_summa) > 2 or not correct or summa in ('', '.'):
    print('Введите корректную сумму')
else:
    banknotes = [500, 200, 100, 50, 20, 10, 5]
    evro = [2, 1]
    coins = [50, 20, 10, 5, 2, 1]
    evros = int(parts_summa[0])
    banknote_count = 0
    evro_count = 0
    coin_count = 0
    result = []
    if len(parts_summa) > 1:
        remainder = parts_summa[1]
        if len(remainder) == 1:
            cents = int(remainder) * 10
        else:
            cents = int(remainder[:2])  # убираем хвост
    else:
        cents = 0
    end_evro = evros

    for banknote in banknotes:
        count, end_evro = divmod(end_evro, banknote)
        if count > 0:
            banknote_count += count
            result.append(f'{count} * {banknote}')
            end_evro = end_evro

    for banknote in evro:
        count, end_evro = divmod(end_evro, banknote)
        if count > 0:
            evro_count += count
            result.append(f'{count} * {banknote}')
            end_evro = end_evro

    for coin in coins:
        count, cents = divmod(cents, coin)
        if count > 0:
            coin_count += count
            result.append(f'{count} * {coin / 100}')
            cents = cents
    print(f'Количество купюр: {banknote_count}')
    print(f'Количество монет eвро: {evro_count}')
    print(f'Количество монет центов: {coin_count}')
    for _ in result:
        print(_)
