def prime_generator(last_number):
    for number in range(2, last_number + 1):
        valid = True
        for num in range(2, number):
            if number % num == 0:
                valid = False
                break
        if valid:
                yield number

print(list(prime_generator(10)))

from inspect import isgenerator

gen = prime_generator(1)
assert isgenerator(gen) == True, 'Test0'
assert list(prime_generator(10)) == [2, 3, 5, 7], 'Test1'
assert list(prime_generator(15)) == [2, 3, 5, 7, 11, 13], 'Test2'
assert list(prime_generator(29)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], 'Test3'
print('Ok')

