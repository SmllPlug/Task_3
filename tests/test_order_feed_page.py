import allure


from utils.urls import Urls
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.personal_account_page import PersonalAccountPage


class TestOrderFeedPage:
    @allure.title('Проверка, что при нажатии на заказ открывается всплывающее окно с деталями')
    def test_open_order_modal(self, driver):
        driver.get(Urls.FEED_URL)
        page = OrderFeedPage(driver)
        page.click_on_order()
        assert 'Выполнен' in page.get_completed_order_status()

    @allure.title('Проверка, что заказы пользователя из истории заказов отображаются в ленте заказов')
    def test_user_orders_from_history_are_displayed_in_feed(self, driver, authorized_user):
        driver.get(Urls.BASE_URL)

        main_page = MainPage(driver)
        main_page.add_ingredient_to_order()
        main_page.click_on_create_order_button()
        main_page.wait_for_order_number_visible()
        order_number = main_page.get_actual_order_number()
        main_page.close_order_modal()
        main_page.wait_for_order_modal_closed()
        personal_account_page = PersonalAccountPage(driver)
        personal_account_page.click_on_personal_account_button()
        personal_account_page.click_on_order_history_button()
        order_feed_page = OrderFeedPage(driver)
        history_order_number = order_feed_page.get_order_info_from_order_history().strip()
        driver.get(Urls.FEED_URL)
        feed_order_number = order_feed_page.get_first_order_number_in_feed().strip()
        assert order_number in history_order_number and order_number in feed_order_number

    @allure.title('Проверка, что при создании нового заказа счётчик "Выполнено за всё время" увеличивается')
    def test_total_order_counter_increases_after_create_order(self, driver, authorized_user):
        driver.get(Urls.FEED_URL)
        order_feed_page = OrderFeedPage(driver)
        total_before = order_feed_page.get_total_order_counter()
        driver.get(Urls.BASE_URL)
        main_page = MainPage(driver)
        main_page.add_ingredient_to_order()
        main_page.click_on_create_order_button()
        main_page.wait_for_order_number_visible()
        main_page.close_order_modal()
        main_page.wait_for_order_modal_closed()
        driver.get(Urls.FEED_URL)
        total_after = order_feed_page.get_total_order_counter()
        assert total_after > total_before

    @allure.title('Проверка, что при создании нового заказа счётчик "Выполнено за сегодня" увеличивается')
    def test_daily_order_counter_increases_after_create_order(self, driver, authorized_user):
        driver.get(Urls.FEED_URL)
        order_feed_page = OrderFeedPage(driver)
        daily_before = order_feed_page.get_daily_order_counter()
        driver.get(Urls.BASE_URL)
        main_page = MainPage(driver)
        main_page.add_ingredient_to_order()
        main_page.click_on_create_order_button()
        main_page.wait_for_order_number_visible()
        main_page.close_order_modal()
        main_page.wait_for_order_modal_closed()
        driver.get(Urls.FEED_URL)
        daily_after = order_feed_page.get_daily_order_counter()
        assert daily_after > daily_before

    @allure.title('Проверка, что после оформления заказа его номер появляется в разделе "В работе"')
    def test_order_number_appears_in_work_section(self, driver, authorized_user):
        driver.get(Urls.BASE_URL)
        main_page = MainPage(driver)
        main_page.add_ingredient_to_order()
        main_page.click_on_create_order_button()
        main_page.wait_for_order_number_visible()
        order_number = main_page.get_actual_order_number()
        main_page.close_order_modal()
        main_page.wait_for_order_modal_closed()
        driver.get(Urls.FEED_URL)
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.wait_for_order_number_in_work(order_number)
        in_work_text = order_feed_page.get_in_work_order().strip()
        assert order_number in in_work_text