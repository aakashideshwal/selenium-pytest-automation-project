from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
    bike_light = (By.ID, "add-to-cart-sauce-labs-bike-light")
    remove_backpack = (By.ID, "remove-sauce-labs-backpack")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
    menu_button = (By.ID, "react-burger-menu-btn")
    logout_link = (By.ID, "logout_sidebar_link")
    
    def add_backpack(self):
        self.wait.until(EC.element_to_be_clickable(self.backpack)).click()

    def add_bike_light(self):
        self.wait.until(EC.element_to_be_clickable(self.bike_light)).click()

    def remove_backpack_item(self):
        self.wait.until(EC.element_to_be_clickable(self.remove_backpack)).click()

    def get_cart_badge_count(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.cart_badge)
        ).text

    def go_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.cart_icon)).click()
    
    def logout(self):
        self.wait.until(EC.element_to_be_clickable(self.menu_button)).click()
        self.wait.until(EC.element_to_be_clickable(self.logout_link)).click()