
class Item:
    def __init__(self, name):
        self.name = name
        self.count = 0
    
    def __repr__(self):
        return f"name: {self.name}, amount: {self.count}"

    def add_stock(self, amount):
        self.count += amount

    def remove_stock(self, amount):
        self.count -= amount
        if self.count < 0:
            self.count = 0

class InventoryManager:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_items(self):
        return self.items.copy()
    

def menu():
    print()
    print("=== Inventory Manager ===")
    print()
    print("1 - Add item")
    print("2 - Show items")
    print("3 - Exit")
    print()

def handle_choice(choice, inventory_manager):
    if choice == "1":
        item = input("Which item do you wish to add?\n")
        inventory_manager.add_item(item)
        print("\nItem has been successfully added to your inventory.")

    elif choice == "2":
        items = inventory_manager.show_items()
        print(items)

    else:
        print("\nInvalid input.")

def main():
    inventory_manager = InventoryManager()

    while True:
        menu()
        choice = input("Choose an option: ")
        if choice == "3":
            print("Exiting the application...")
            break

        handle_choice(choice, inventory_manager)

if __name__ == "__main__":
    main()

