import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage

class TestOrder:

    @allure.title('Число заказов за сегодня увеличивается после заказа')
    def test_check_orders_today(self, driver, auth):
        auth
        main = MainPage(driver)
        feed = FeedPage(driver)
        main.wait_h1_burger_constructor()
        main.click_link_feed_orders()
        sum = int(feed.get_sum_orders_today())
        main.click_link_constructor()
        main.drag_and_drop_ingredient(driver)
        main.click_on_button_order()
        main.wait_for_order_9999_not_clickable()
        main.click_on_close_num_order()
        main.click_link_feed_orders()
        assert (sum+1) == int(feed.get_sum_orders_today())
       
    @allure.title('Число заказов за все время увеличивается после заказа')
    def test_check_orders_for_all_time(self, driver, auth):
        auth
        main = MainPage(driver)
        feed = FeedPage(driver)
        main.wait_h1_burger_constructor()
        main.click_link_feed_orders()
        sum = int(feed.get_sum_orders_for_all_time())
        main.click_link_constructor()
        main.drag_and_drop_ingredient(driver)
        main.click_on_button_order()
        main.wait_for_order_9999_not_clickable()
        main.click_on_close_num_order()
        main.click_link_feed_orders()
        assert (sum+1) == int(feed.get_sum_orders_for_all_time())

    @allure.title('После оформления заказа его номер появляется в разделе «В работе»')
    def test_check_num_order_at_work(self, driver, auth):
        auth
        main = MainPage(driver)
        feed = FeedPage(driver)
        main.wait_h1_burger_constructor()
        main.drag_and_drop_ingredient(driver)
        main.click_on_button_order()
        main.wait_for_order_9999_not_clickable()
        text = main.get_text_num_order()
        main.click_on_close_num_order()
        main.click_link_feed_orders()
        feed.wait_h1_order_feed()
        feed.wait_for_orders_are_ready_not_clickable()
        assert text in feed.get_text_order_at_work()

