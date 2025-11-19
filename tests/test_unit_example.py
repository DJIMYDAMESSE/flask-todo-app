import pytest
from app import app, items


def test_add_item():
    """Test adding an item to the list"""
    items.clear()
    items.append("Test Item")
    assert len(items) == 1
    assert items[0] == "Test Item"


def test_delete_item():
    """Test deleting an item from the list"""
    items.clear()
    items.append("Item 1")
    items.append("Item 2")
    items.pop(0)
    assert len(items) == 1
    assert items[0] == "Item 2"


def test_update_item():
    """Test updating an item in the list"""
    items.clear()
    items.append("Old Item")
    items[0] = "New Item"
    assert items[0] == "New Item"