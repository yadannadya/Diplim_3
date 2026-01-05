import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options
import curl
from pages.main_page import MainPage
from pages.login_page import LoginPage
import requests
import data





@pytest.fixture(params=["Chrome", "Firefox"])
def driver(request):
    if (request.param) == "Chrome":
        driver = webdriver.Chrome()
    elif (request.param) == "Firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument('--headless')
        driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    driver.get(curl.main_url)
    yield driver
    
    driver.quit()

@pytest.fixture
def auth(driver):
    main = MainPage(driver)
    login = LoginPage(driver)
    main.click_button_account()
    login.auth(data.email_for_login, data.password_for_login)

    return driver




