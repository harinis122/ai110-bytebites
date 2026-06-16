class FoodItem:
    def __init__(self, name: str, price: float, category: str, popularity_rating: float):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Menu:
    def __init__(self, items: list = None):
        self.items = list(items) if items is not None else []

    def filter_by_category(self, category: str) -> list:
        return [item for item in self.items if item.category.lower() == category.lower()]


class Order:
    def __init__(self, items: list = None):
        self.items = list(items) if items is not None else []

    def compute_total(self) -> float:
        return sum(item.price for item in self.items)

    @property
    def total_cost(self) -> float:
        return self.compute_total()


class Customer:
    def __init__(self, name: str, purchase_history: list = None):
        self.name = name
        self.purchase_history = list(purchase_history) if purchase_history is not None else []
