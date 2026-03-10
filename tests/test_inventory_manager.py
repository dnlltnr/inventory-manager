import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from inventory.manager import InventoryManager


def test_add_item():
    inventory_manager = InventoryManager()
    inventory_manager.add_item("apple")
    
    assert len(inventory_manager.items) == 1
    assert inventory_manager.items[0].count == 1


def test_add_stock():
    inventory_manager = InventoryManager()
    inventory_manager.add_item("apple")
    inventory_manager.add_stock(1, 5)

    assert inventory_manager.items[0].count == 6


def test_delete_item():
    inventory_manager = InventoryManager()
    inventory_manager.add_item("apple")
    inventory_manager.delete_item(1)

    assert len(inventory_manager.items) == 0


def test_remove_stock():
    inventory_manager = InventoryManager()
    inventory_manager.add_item("apple")
    inventory_manager.add_stock(1, 5)
    inventory_manager.remove_stock(1, 5)

    assert inventory_manager.items[0].count == 1
    
