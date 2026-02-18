from pages.login_page import LoginPage

def test_valid_login(setup):
    driver = setup
    login = LoginPage(driver)

    login.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url


def test_invalid_login(setup):
    driver = setup
    login = LoginPage(driver)

    login.login("wrong_user", "wrong_pass")

    assert "Epic sadface" in login.get_error_message()

def test_empty_login(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("", "")

    assert "Login Successful" in login.get_error_message()

def test_login_username_only(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("standard_user", "")

    assert "Login Successful" in login.get_error_message()

def test_login_password_only(setup):
    driver = setup

    login = LoginPage(driver)
    login.login("", "secret_sauce")

    assert "Login Successful" in login.get_error_message()
