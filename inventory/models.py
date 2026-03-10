
class Item:
    def __init__(self, name):
        self.name = name
        self.count = 1
    
    def __repr__(self):
        return f"name: {self.name}, amount: {self.count}"

    def add_stock(self, amount):
        self.count += amount

    def remove_stock(self, amount):
        if amount > self.count:
            return False
        else:
            self.count -= amount
            return True
