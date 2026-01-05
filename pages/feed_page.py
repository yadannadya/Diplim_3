from selenium import webdriver
from pages.base_page import BasePage
import allure
from locator.locators import FeedLocators, MainLocators


class FeedPage(BasePage):

    @allure.step('Ожидание заголовка страницы "Лента заказов"')
    def wait_h1_order_feed(self):
        return self.wait_for_element(FeedLocators.h1_order_feed)

    @allure.step('Ожидание что текст Все текущие заказы готовы! скроется')
    def wait_for_orders_are_ready_not_clickable(self):
        return self.wait_for_element_not_clickable(FeedLocators.orders_are_ready)

    @allure.step('Получить число заказов за сегодня')
    def get_sum_orders_today(self):
        text = self.get_text_on_element(FeedLocators.orders_today)
        return text

    @allure.step('Получить число заказов за все время')
    def get_sum_orders_for_all_time(self):
        text = self.get_text_on_element(FeedLocators.orders_for_all_time)
        return text
    
    @allure.step('Получить все заказы в работе')
    def get_text_order_at_work(self):
        text = self.get_text_on_element(FeedLocators.order_at_work)
        return text