import allure
import pytest
from pages.main_page import MainPage
from pages.feed_page import FeedPage


class TestFunctionality:

    @allure.title('Ссылка в шапке "Конструктор" открывает страницу "Соберите бургер"')
    def test_click_on_link_constructor(self, driver):
        main = MainPage(driver)
        main.click_link_feed_orders()
        main.click_link_constructor()      
        assert main.wait_h1_burger_constructor()

    @allure.title('Ссылка в шапке "Лента Заказов" открывает страницу "Лента Заказов"')
    def test_click_on_link_feed_orders(self, driver):
        main = MainPage(driver)
        feed = FeedPage(driver)
        main.click_link_feed_orders()
        assert feed.wait_h1_order_feed()

    @allure.title('Ингридиенты открываются и появляются детали')
    def test_click_on_ingrid(self, driver):
        main = MainPage(driver)
        main.click_on_ingredient()
        assert main.wait_details 

    @allure.title('Детали Ингридиентов закрываются на крестик')
    def test_close_details_on_close_button(self, driver):
        main = MainPage(driver)
        main.click_on_ingredient()
        main.click_close_details()
        assert main.wait_for_close_details_not_clickable

    @allure.title('После добавления ингридиента в заказ его счетчик увеличивается')
    def test_add_ingredient(self, driver):
        main = MainPage(driver)
        main.drag_and_drop_ingredient(driver)
        assert int(main.get_text_ingredient_sum()) == 2
        