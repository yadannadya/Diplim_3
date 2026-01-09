from selenium.webdriver.common.by import By

class MainLocators:

    link_constructor = (By.XPATH, ".//p[text()='Конструктор']/parent::a")
    link_feed_orders = (By.XPATH, ".//p[text()='Лента Заказов']/parent::a [@class='AppHeader_header__link__3D_hX']")
    button_account = (By.XPATH, ".//p[text()='Личный Кабинет']/parent::a")

    h1_burger_constructor = (By.XPATH, ".//h1[text()='Соберите бургер']")

    ingredient_bun = (By.XPATH, ".//p[text()='Флюоресцентная булка R2-D3']")
    ingredient_sum = (By.XPATH, ".//ul/a/div/p")

    details_ingredient = (By.XPATH, ".//h2[text()='Детали ингредиента']")
    details = (By.XPATH, ".//div[@class='Modal_modal__contentBox__sCy8X pt-10 pb-15']/parent::div")
    close_details = (By.XPATH, ".//div[@class='Modal_modal__contentBox__sCy8X pt-10 pb-15']/following-sibling::button")
    close_num_order = (By.XPATH, ".//div[@class='Modal_modal__contentBox__sCy8X pt-30 pb-30']/following-sibling::button")

    load_order = (By.XPATH, ".//img[@class='Modal_modal__loading__3534A']")
    list_ingredients = (By.XPATH, ".//li[@class='BurgerConstructor_basket__listItem__aWMu1 mr-4']/parent::ul")
    button_order = (By.XPATH, ".//button[text()='Оформить заказ']")
    num_order = (By.XPATH, ".//p[text()='идентификатор заказа']/preceding-sibling::h2")
    order_9999 = (By.XPATH, ".//h2[text()='9999']")
    
class FeedLocators:

    h1_order_feed = (By.XPATH, ".//h1[text()='Лента заказов']")
    orders_for_all_time = (By.XPATH, ".//p[text()='Выполнено за все время:']/following-sibling::p")
    orders_today = (By.XPATH, ".//p[text()='Выполнено за сегодня:']/following-sibling::p")
    order_at_work = (By.XPATH, ".//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/li")
    orders_are_ready = (By.XPATH, ".//li[text()='Все текущие заказы готовы!']")

class LoginLocators:

    button_login = (By.XPATH, ".//button[text()='Войти']") 
    email_input = (By.XPATH, ".//input[@name= 'name']")
    password_input = (By.XPATH, ".//input[@name= 'Пароль']") 





