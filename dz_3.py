class Bakery:
    def sell(self, item):
        return f"Продано товар: {item}"


class Customer:
    def __init__(self, name):
        self.name = name
        self.shop = Bakery()

    def buy(self, item):
        return self.shop.sell(item)


customer = Customer("Anna")
print(customer.buy("Хліб"))