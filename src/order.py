from enum import Enum
from item import Item


class OrderStatus(Enum):
    """
    Enum representing the possible states of an order.
    """
    CREATED = "created"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"


class Order:
    """
    Represents a customer order.

    Attributes
    ----------
    order_id : str
        Unique identifier for the order.
    items : list[Item]
        List of items added to the order.
    status : OrderStatus
        Current status of the order.
    """

    def __init__(self, order_id: str):
        """
        Initialize an Order object.

        Parameters
        ----------
        order_id : str
            Unique identifier for the order.
        """
        self.order_id = order_id
        self.items = []
        self.status = OrderStatus.CREATED

    def add_item(self, item: Item):
        """
        Add an item to the order.

        Parameters
        ----------
        item : Item
            Item to be added.

        Raises
        ------
        ValueError
            If the order is already confirmed or cancelled.
        """
        if self.status != OrderStatus.CREATED:
            raise ValueError("Cannot modify confirmed or cancelled order")

        self.items.append(item)

    def remove_item(self, item: Item):
        """
        Remove an item from the order.

        Parameters
        ----------
        item : Item
            Item to be removed.

        Raises
        ------
        ValueError
            If the item is not present in the order.
        """
        if item not in self.items:
            raise ValueError("Item not in order")

        self.items.remove(item)

    def total_price(self) -> float:
        """
        Calculate the total price of the order.

        Returns
        -------
        float
            Sum of prices of all items in the order.
        """
        return sum(item.price for item in self.items)

    def confirm(self):
        """
        Confirm the order.

        Raises
        ------
        ValueError
            If the order has no items.
        """
        if not self.items:
            raise ValueError("Cannot confirm empty order")

        self.status = OrderStatus.CONFIRMED

    def cancel(self):
        """
        Cancel the order.

        Once cancelled, the order cannot be modified.
        """
        self.status = OrderStatus.CANCELLED
