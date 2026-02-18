from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_add_to_cart(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack()

    badge = inventory.get_cart_badge_count()
    assert badge == "1"

    inventory.go_to_cart()

    cart = CartPage(driver)
    assert cart.is_product_in_cart()


def test_remove_from_cart(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.remove_backpack_item()

    assert "shopping_cart_badge" not in driver.page_source


def test_add_multiple_items(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.add_bike_light()

    assert inventory.get_cart_badge_count() == "2"
