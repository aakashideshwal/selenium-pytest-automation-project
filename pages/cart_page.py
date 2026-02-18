from selenium.webdriver.common.by import By

class CartPage:

    checkout_btn = (By.ID, "checkout")
    cart_item = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver

    def is_product_in_cart(self):
        return self.driver.find_element(*self.cart_item).is_displayed()

    def click_checkout(self):
        self.driver.find_element(*self.checkout_btn).click()
