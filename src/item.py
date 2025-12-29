class Item:
    """
    Represents a purchasable item in an order.

    Attributes
    ----------
    name : str
        Name of the item.
    price : float
        Price of the item. Must be positive.
    """

    def __init__(self, name: str, price: float):
        """
        Initialize an Item object.

        Parameters
        ----------
        name : str
            Name of the item.
        price : float
            Price of the item.

        Raises
        ------
        ValueError
            If price is less than or equal to zero.
        """
        if price <= 0:
            raise ValueError("Price must be positive")

        self.name = name
        self.price = price
