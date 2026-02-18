from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_logout(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)

    menu_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
    )
    menu_btn.click()

    logout_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
    )
    logout_btn.click()

    wait.until(EC.url_contains("saucedemo.com"))
    assert "saucedemo.com" in driver.current_url
