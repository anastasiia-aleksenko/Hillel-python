def is_even(number: int):
    last_num = int(str(number)[-1])
    list_1 = [0, 2, 4, 6, 8]
    if last_num in list_1:
        return True
    else:
        return False
