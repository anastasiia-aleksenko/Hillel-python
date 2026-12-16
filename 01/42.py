def first_word(text):
    text = text.replace(',', ' ')
    text = text.replace('.', ' ')
    text = text.strip()
    text = text.split()
    return text[0]



