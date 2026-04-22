class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.items.append(price)

    def total(self):
        return sum(self.items)

    def item_count(self):
        return len(self.items)