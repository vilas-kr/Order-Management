import pytest
from order import Order, OrderStatus
from item import Item


def test_order_creation():
    """
    Test that a new order is created with correct initial state.
    """
    order = Order("ORD1")
    assert order.status == OrderStatus.CREATED
    assert order.items == []


def test_add_item():
    """
    Test adding an item to an order.
    """
    order = Order("ORD2")
    item = Item("Pen", 10)

    order.add_item(item)

    assert item in order.items


def test_confirm_empty_order():
    """
    Test that confirming an empty order raises an error.
    """
    order = Order("ORD3")

    with pytest.raises(ValueError, match="empty order"):
        order.confirm()


def test_total_price():
    """
    Test total price calculation for multiple items.
    """
    order = Order("ORD4")
    order.add_item(Item("Book", 100))
    order.add_item(Item("Notebook", 50))

    assert order.total_price() == 150
