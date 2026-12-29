class Item:
    def __init__(self, name, price, description, dimensions):
        self.name = name
        self.price = price
        self.description = description
        self.dimensions = dimensions

    def __str__(self):
        return (f'{self.name}, price: {self.price}')


class User:
    def __init__(self, name, surname, numberphone):
        self.name = name
        self.surname = surname
        self.numberphone = numberphone

    def __str__(self):
        return (f'{self.name} {self.surname}')


class Purchase:
    def __init__(self, user):
        self.products = {}
        self.user = user
        self.total = 0

    def add_item(self, item, cnt):
        self.products[item] = cnt

    def get_total(self):
        self.total = sum(item.price * cnt for item, cnt in self.products.items())
        return self.total

    def __str__(self):
        items_line = ''
        for item, cnt in self.products.items():
            items_line += (f'\n{item.name}: {cnt} pcs.')
        return (f'User: {self.user}\nItems:{items_line}')


lemon = Item('lemon', 5, "yellow", "small")
print(lemon)
apple = Item('apple', 2, "red", "middle", )
buyer = User("Ivan", "Ivanov", "02628162")
print(buyer)
cart = Purchase(buyer)
cart.add_item(lemon, 4)
cart.add_item(apple, 20)
print(cart)
cart = Purchase(buyer)
cart.add_item(lemon, 4)
cart.add_item(apple, 20)
print(cart)
assert isinstance(cart.user, User) is True, 'Екземпляр класу User'
assert cart.get_total() == 60, "Всього 60"
assert cart.get_total() == 60, 'Повинно залишатися 60!'
cart.add_item(apple, 10)
print(cart)
assert cart.get_total() == 40
