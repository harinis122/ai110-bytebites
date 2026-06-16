import pytest
from models import FoodItem, Menu, Order, Customer


# --- FoodItem ---

def test_fooditem_stores_attributes():
    item = FoodItem("Spicy Burger", 8.99, "Burgers", 4.5)
    assert item.name == "Spicy Burger"
    assert item.price == 8.99
    assert item.category == "Burgers"
    assert item.popularity_rating == 4.5


# --- Menu ---

def test_menu_empty_by_default():
    menu = Menu()
    assert menu.items == []


def test_menu_filter_by_category_returns_matches():
    burger = FoodItem("Spicy Burger", 8.99, "Burgers", 4.5)
    soda = FoodItem("Large Soda", 2.49, "Drinks", 3.8)
    menu = Menu([burger, soda])
    result = menu.filter_by_category("Burgers")
    assert result == [burger]


def test_menu_filter_by_category_case_insensitive():
    item = FoodItem("Lemonade", 3.00, "Drinks", 4.0)
    menu = Menu([item])
    assert menu.filter_by_category("drinks") == [item]
    assert menu.filter_by_category("DRINKS") == [item]
    assert menu.filter_by_category("Drinks") == [item]


def test_menu_filter_returns_empty_for_missing_category():
    item = FoodItem("Brownie", 4.00, "Desserts", 4.9)
    menu = Menu([item])
    assert menu.filter_by_category("Burgers") == []


def test_menu_filter_returns_multiple_matches():
    a = FoodItem("Coke", 2.00, "Drinks", 4.0)
    b = FoodItem("Juice", 3.00, "Drinks", 3.5)
    c = FoodItem("Cookie", 1.50, "Desserts", 4.2)
    menu = Menu([a, b, c])
    assert menu.filter_by_category("Drinks") == [a, b]


def test_menu_does_not_alias_passed_list():
    original = [FoodItem("Fries", 2.00, "Sides", 4.0)]
    menu = Menu(original)
    original.append(FoodItem("Onion Rings", 3.00, "Sides", 3.5))
    assert len(menu.items) == 1


# --- Order ---

def test_order_empty_total_is_zero():
    order = Order()
    assert order.total_cost == 0.0


def test_order_total_cost_sums_items():
    a = FoodItem("Burger", 8.99, "Burgers", 4.0)
    b = FoodItem("Soda", 2.49, "Drinks", 3.5)
    order = Order([a, b])
    assert order.total_cost == pytest.approx(11.48)


def test_order_total_cost_updates_after_append():
    item = FoodItem("Fries", 2.50, "Sides", 4.0)
    order = Order()
    order.items.append(item)
    assert order.total_cost == pytest.approx(2.50)


def test_order_compute_total_matches_total_cost():
    a = FoodItem("Burger", 5.00, "Burgers", 4.0)
    b = FoodItem("Shake", 4.00, "Drinks", 4.5)
    order = Order([a, b])
    assert order.compute_total() == order.total_cost


def test_order_does_not_alias_passed_list():
    original = [FoodItem("Fries", 2.50, "Sides", 4.0)]
    order = Order(original)
    original.append(FoodItem("Onion Rings", 3.00, "Sides", 3.5))
    assert len(order.items) == 1


def test_order_single_item():
    item = FoodItem("Salad", 6.00, "Mains", 3.8)
    order = Order([item])
    assert order.total_cost == pytest.approx(6.00)


# --- Customer ---

def test_customer_stores_name():
    customer = Customer("Alice")
    assert customer.name == "Alice"


def test_customer_empty_purchase_history_by_default():
    customer = Customer("Bob")
    assert customer.purchase_history == []


def test_customer_stores_purchase_history():
    order = Order([FoodItem("Burger", 8.99, "Burgers", 4.0)])
    customer = Customer("Alice", [order])
    assert len(customer.purchase_history) == 1
    assert customer.purchase_history[0] is order


def test_customer_does_not_alias_passed_history():
    order1 = Order([FoodItem("Burger", 8.99, "Burgers", 4.0)])
    history = [order1]
    customer = Customer("Alice", history)
    history.append(Order())
    assert len(customer.purchase_history) == 1


def test_customer_purchase_history_can_grow():
    customer = Customer("Alice")
    customer.purchase_history.append(Order([FoodItem("Fries", 2.50, "Sides", 4.0)]))
    customer.purchase_history.append(Order([FoodItem("Soda", 1.99, "Drinks", 3.5)]))
    assert len(customer.purchase_history) == 2
