from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")
    continue_btn = (By.ID, "continue")
    cancel_btn = (By.ID, "cancel")
    error_msg = (By.CSS_SELECTOR, "h3[data-test='error']")

    finish_btn = (By.ID, "finish")

    confirmation_msg = (By.CLASS_NAME, "complete-header")

    def enter_details(self, fname, lname, zip_code):
        self.wait.until(EC.visibility_of_element_located(self.first_name)).send_keys(fname)
        self.wait.until(EC.visibility_of_element_located(self.last_name)).send_keys(lname)
        self.wait.until(EC.visibility_of_element_located(self.postal_code)).send_keys(zip_code)

    def click_continue(self):
        self.wait.until(EC.element_to_be_clickable(self.continue_btn)).click()

    def click_finish(self):
        self.wait.until(EC.element_to_be_clickable(self.finish_btn)).click()

    def click_cancel(self):
        self.wait.until(EC.element_to_be_clickable(self.cancel_btn)).click()

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.error_msg)
        ).text

    def get_confirmation_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.confirmation_msg)
        ).text
