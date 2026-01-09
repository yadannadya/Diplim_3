from pages.base_page import BasePage
import allure
from locator.locators import LoginLocators



class LoginPage(BasePage):
    
    @allure.step('Авторизовать пользователя')
    def auth(self, email, password):
        self.send_keys_to_input(LoginLocators.email_input, email)
        self.send_keys_to_input(LoginLocators.password_input, password)
        self.click_on_element(LoginLocators.button_login)
        
