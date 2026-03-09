
from inventory_manager import InventoryManager


def test_add_item():
    inventory_manager = InventoryManager()
    inventory_manager.add_item("apple")

    assert len(inventory_manager.items) == 1
