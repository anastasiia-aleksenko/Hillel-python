class Pungein:
    def __init__(self):
        self.lines = ['   _~_   ',
        '  (o o)  ',
        '  / V \\  ',
        ' /( _ )\\ ',
        '  ^^ ^^  ']

    def creat_pungeins(self, n):
        for line in self.lines:
            count = ''
            for _ in range(n):
                count = count + line
            print (count)

n = input('Введите количество пингвинов:').strip()
if n.isdigit():
    n = int(n)
    if n > 9:
        print('Введите число от 1 до 9')
    elif n < 1:
        print('Число должно быть от 1 до 9')
    else:
        pungein_0 = Pungein()
        pungein_0.creat_pungeins(n)
else:
    print('Введите число')



