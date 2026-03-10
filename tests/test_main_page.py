import allure


from utils.urls import Urls
from pages.main_page import MainPage


class TestMainPage:
    @allure.title('переход по клику на "Конструктор"')
    def test_open_conctructor_page(self, driver):
        driver.get(Urls.FEED_URL)
        page = MainPage(driver)
        page.click_on_constructor_button()
        assert page.wait_for_constructor_button_visible()

    @allure.title('переход по клику на "Ленту заказов"')
    def test_open_order_feed_page(self, driver):
        driver.get(Urls.BASE_URL)
        page = MainPage(driver)
        page.click_on_order_feed_button()
        assert page.wait_for_order_feed_button_visible()

    @allure.title('Проверка открытия модального окна при нажатии на ингредиент')
    def test_open_ingredient_modal(self, driver):
        driver.get(Urls.BASE_URL)
        page = MainPage(driver)
        page.click_on_ingredient()
        assert page.wait_for_ingredient_modal_visible()
        
    @allure.title('Проверка закрытия модального окна при нажатии на крестик')
    def test_close_ingredient_modal(self, driver):
        driver.get(Urls.BASE_URL)
        page = MainPage(driver)
        page.click_on_ingredient()
        page.wait_for_cross_button_visible()
        page.close_ingredient_modal()
        assert page.wait_for_ingredient_modal_closed()

    @allure.title('Проверка, что каунтер ингредиента увеличивается, при добавлении его в заказ')
    def test_counter_increasing_after_add_ingredient_to_order(self, driver):
        driver.get(Urls.BASE_URL)
        page = MainPage(driver)
        counter_without_ingredient = page.get_count_value()
        page.add_ingredient_to_order()
        page.wait_for_counter_changed(counter_without_ingredient)
        counter_with_ingredient = page.get_count_value()
        assert counter_with_ingredient > counter_without_ingredient
        
    @allure.title('Проверка создания заказа авторизованным пользователем')
    def test_create_order_autorized_user(self, driver, authorized_user):
        driver.get(Urls.BASE_URL)
        page = MainPage(driver)
        page.add_ingredient_to_order()
        page.click_on_create_order_button()
        assert page.wait_for_order_number_visible()