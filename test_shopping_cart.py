import pytest
from shopping_cart import ShoppingCart
@pytest.fixture

#without paramameterization:

def shoppingCart():
    """Provides a ShoppingCart instance."""
    return ShoppingCart()

def test_new_cart_is_empty(shoppingCart):
    assert shoppingCart.item_count() == 0

def test_total_of_empty_cart_is_zero(shoppingCart):
    assert shoppingCart.total() == 0

def test_adding_items_increases_item_count(shoppingCart):
    shoppingCart.add_item(5)
    shoppingCart.add_item(25)
    assert shoppingCart.item_count() == 2

def test_total_calculation(shoppingCart):
    shoppingCart.add_item(5)
    shoppingCart.add_item(25)
    assert shoppingCart.total() == 30

#with parameterization:
@pytest.mark.parametrize(
    "price, total", 
    [
    ([5, 25], 30),
    ([10, 20, 30], 60),
    ([0, 0, 0], 0),
    ([15], 15)
],
)

def test_total_calculation(shoppingCart, price, total):
    for i in price:
        shoppingCart.add_item(i)
    assert shoppingCart.total() == total