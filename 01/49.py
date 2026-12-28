sentence = input('Введите предложение:').strip()
if sentence:
    words = sentence.split()
    words.reverse()
    words[-1] = words[-1].lower()
    words[0] = words[0].title()
    new_sentence = ''
    for word in words:
        new_sentence = new_sentence + word + ' '
    print(new_sentence.strip())
else:
    print('Введите строку:')
