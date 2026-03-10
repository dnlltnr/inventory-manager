
import json
from .models import Item

class InventoryManager:
    def __init__(self):
        self.items = []

    def save_inventory(self):
        data = []

        for item in self.items:
            item_data = {
                "name": item.name,
                "count": item.count
            }
            data.append(item_data)
        
        with open("inventory.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_inventory(self):
        data = []

        try:
            with open("inventory.json", "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            pass

        for item_data in data:
            item = Item(item_data["name"])
            item.count = item_data["count"]
            self.items.append(item)

    def add_item(self, item):
        new_item = Item(item)
        self.items.append(new_item)
        self.save_inventory()

    def delete_item(self, index):
        index -= 1
        if 0 <= index < len(self.items):
            del self.items[index]
            self.save_inventory()
            return True
        return False

    def show_items(self):
        return self.items.copy()
    
    def add_stock(self, index, amount):
        index -= 1
        if 0 <= index < len(self.items):
            item = self.items[index]
            item.add_stock(amount)
            self.save_inventory()

    def remove_stock(self, index, amount):
        index -= 1
        if 0 <= index < len(self.items):
            item = self.items[index]
            result = item.remove_stock(amount)
            if result:
                self.save_inventory()
                
            return result
