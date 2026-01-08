import pytest
from selenium import webdriver
import curl
from pages.main_page import MainPage
from pages.login_page import LoginPage
from method.methods import Methods
import helpers




@pytest.fixture(params=["Chrome", "Firefox"])
def driver(request):
    if (request.param) == "Chrome":
        driver = webdriver.Chrome()
    elif (request.param) == "Firefox":
        driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get(curl.main_url)
    yield driver
    
    driver.quit()


@pytest.fixture
def register_user_and_delete():
    user = helpers.faker_user()
    accessToken = Methods.register_user(user).json()["accessToken"]

    yield user

    Methods.delete_user(accessToken)

@pytest.fixture
def auth(driver, register_user_and_delete):
    main = MainPage(driver)
    login = LoginPage(driver)
    main.click_button_account()
    login.auth(register_user_and_delete["email"], register_user_and_delete["password"])

    return driver