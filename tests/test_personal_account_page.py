import allure


from utils.urls import Urls
from pages.personal_account_page import PersonalAccountPage


class TestPersonalAccountPage:
    @allure.title('Проверка перехода по клику на "Личный кабинет"')
    def test_open_personal_account_page(self, driver, authorized_user):
        driver.get(Urls.BASE_URL)
        page = PersonalAccountPage(driver)
        page.click_on_personal_account_button()
        assert page.is_history_button_visible()

    @allure.title('Проверка перехода в раздел "История заказов"')
    def test_open_order_history_page(self, driver, authorized_user):
        driver.get(Urls.BASE_URL)
        page = PersonalAccountPage(driver)
        page.click_on_personal_account_button()
        page.click_on_order_history_button()
        assert page.get_current_url() == Urls.ORDER_HISTORY_URL

    @allure.title('Проверка выхода из аккаунта')
    def test_exit_account(self, driver, authorized_user):
        driver.get(Urls.BASE_URL)
        page = PersonalAccountPage(driver)
        page.click_on_personal_account_button()
        page.click_on_exit_button()
        page.wait_for_logout()
        assert page.get_current_url() == Urls.LOGIN_URL