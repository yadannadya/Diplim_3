from pages.base_page import BasePage
import allure
from locator.locators import MainLocators
from seletools.actions import drag_and_drop


class MainPage(BasePage):
    
    @allure.step('Клик на Лента заказов')
    def click_link_feed_orders(self):
        self.click_on_element(MainLocators.link_feed_orders)
    
    @allure.step('Клик на Конструктор')
    def click_link_constructor(self):
        self.click_on_element(MainLocators.link_constructor) 
    
    @allure.step('Клик на Личный кабинет')
    def click_button_account(self):
        self.click_on_element(MainLocators.button_account)

    @allure.step('Ожидание заголовка страницы "Соберите бургер"')
    def wait_h1_burger_constructor(self):
        return self.wait_for_element(MainLocators.h1_burger_constructor)
    
    @allure.step('Ожидание что кнопка закрыть детали скроется')
    def wait_for_close_details_not_clickable(self):
        return self.wait_for_element_not_clickable(MainLocators.close_details)
    
    @allure.step('Ожидание что номер заказа 9999 скроется')
    def wait_for_order_9999_not_clickable(self):
        self.wait_for_element(MainLocators.order_9999)
        return self.wait_for_element_not_clickable(MainLocators.order_9999)

    @allure.step('Получить счетчик ингридиентов')
    def get_text_ingredient_sum(self):
        return self.get_text_on_element(MainLocators.ingredient_sum)

    @allure.step('Открыть детали ингридиента')
    def click_on_ingredient(self):
        self.scroll_for_element(MainLocators.ingredient_bun)
        self.click_on_element(MainLocators.ingredient_bun)

    @allure.step('Ожидание окна Детали заказа')
    def wait_details(self):
        return self.wait_for_element(MainLocators.details_ingredient)

    @allure.step("Закрыть ингридиент")
    def click_close_details(self):
        self.click_on_element(MainLocators.close_details)
        
    @allure.step('Клик на оформить заказ')
    def click_on_button_order(self):
        self.click_on_element(MainLocators.button_order)

    @allure.step('Получить номер заказа')
    def get_text_num_order(self):
        text = self.get_text_on_element(MainLocators.num_order)
        return text

    @allure.step('Закрыть окно с номером заказа')
    def click_on_close_num_order(self):
        self.click_on_element(MainLocators.close_num_order)

    @allure.step('Перетащить элемента')
    def drag_and_drop_ingredient(self, driver):
        source = self.wait_for_element(MainLocators.ingredient_bun)
        target = self.wait_for_element(MainLocators.list_ingredients)
        drag_and_drop(driver, source, target)


    