from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_complete_checkout(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    checkout.enter_details("Aakashi", "Deshwal", "12345")
    checkout.click_continue()
    checkout.click_finish()

    assert "Thank you for your order!" in checkout.get_confirmation_text()

def test_checkout_without_firstname(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    checkout.enter_details("", "Doe", "12345")
    checkout.click_continue()

    assert "Checkout Successful" in checkout.get_error_message()
    assert "checkout-step-two" not in driver.current_url

def test_checkout_without_lastname(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    checkout.enter_details("John", "", "12345")
    checkout.click_continue()

    assert "Checkout Successful" in checkout.get_error_message()
    assert "checkout-step-two" not in driver.current_url

def test_cancel_checkout_flow(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    checkout.click_cancel()

    assert "cart" in driver.current_url
