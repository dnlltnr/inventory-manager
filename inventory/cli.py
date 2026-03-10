
from .manager import InventoryManager

def menu():
    print()
    print("=== Inventory Manager ===")
    print()
    print("1 - Add item")
    print("2 - Delete item")
    print("3 - Show items")
    print("4 - Add stock for item")
    print("5 - Remove stock for item")
    print("6 - Exit")
    print()


def print_items(items):
    for i, item in enumerate(items, start=1):
        print(f"{i} - {item}")


def int_validation(number):
    try:
        number = int(number)
    except ValueError:
        return
    return number


def empty_items(items):
    if not len(items):
        return True


def check_and_print_items(inventory_manager):
    items = inventory_manager.show_items()
    if empty_items(items):
        print("\nYour inventory is empty.")
        return None
    print_items(items)
    return items


def add_item_action(inventory_manager):
    item = input("Which item do you wish to add?\n")
    inventory_manager.add_item(item)
    print("\nItem has been successfully added to your inventory.")
    

def delete_item_action(inventory_manager):
    items = check_and_print_items(inventory_manager)
    if items is None:
        return

    number = input("\nWhich item do you wish to remove? (item order)\n")
    index = int_validation(number)
    if index is None:
        print(f"\n'{number}' is not a number.")
        return
    
    if not inventory_manager.delete_item(index):
        print("\nThis item is not in your inventory.")
        return
    print("\nItem has been successfully deleted from your inventory.")


def show_items_action(inventory_manager):
    check_and_print_items(inventory_manager)
    

def add_stock_action(inventory_manager):
    items = check_and_print_items(inventory_manager)
    if items is None:
        return

    number = input("\nFor which item do you wish to add stock? (item order)\n")
    index = int_validation(number)
    if index is None:
        print(f"\n'{number}' is not a number.")
        return

    number = input("How much do you wish to stock?\n")
    amount = int_validation(number)
    if amount is None:
        print(f"\n'{number}' is not a number.")
        return
    
    inventory_manager.add_stock(index, amount)
    print("\nAction successfull")


def remove_stock_action(inventory_manager):
    items = check_and_print_items(inventory_manager)
    if items is None:
        return
    
    number = input("\nFor which item do you wish to remove stock? (item order)\n")
    index = int_validation(number)
    if index is None:
        print(f"\n'{number}' is not a number.")
        return

    number = input("How much do you wish to remove?\n")
    amount = int_validation(number)
    if amount is None:
        print(f"\n'{number}' is not a number.")
        return
    
    if not inventory_manager.remove_stock(index, amount):
        print("\nNot enough items in stock for this action.")
        return
    print("\nItems has been successfully removed.")


actions = {
    "1": add_item_action,
    "2": delete_item_action,
    "3": show_items_action,
    "4": add_stock_action,
    "5": remove_stock_action
}


def handle_choice(choice, inventory_manager):
    action = actions.get(choice)

    if action:
        action(inventory_manager)
    else:
        print("\nInvalid input.")


def main():
    inventory_manager = InventoryManager()
    inventory_manager.load_inventory()

    while True:
        menu()
        choice = input("Choose an option: ")
        if choice == "6":
            print("Exiting the application...")
            break

        handle_choice(choice, inventory_manager)

if __name__ == "__main__":
    main()
