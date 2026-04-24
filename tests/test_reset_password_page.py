import allure


from utils.urls import Urls
from pages.reset_password_page import ResetPasswordPage


class TestResetPasswordPage:
    @allure.title('Проверка перехода на страницу восстановления по кнопку "Востановить пароль"')
    def test_open_forgot_password_page(self, driver):
        driver.get(Urls.LOGIN_URL)
        page = ResetPasswordPage(driver)
        page.click_on_reset_password_button()
        assert page.get_current_url() == Urls.FORGOT_PASSWORD_URL

    @allure.title('Проверка ввода почты и клика по кнопку восстановить')
    def test_enter_email_and_click_reset(self, driver):
        driver.get(Urls.FORGOT_PASSWORD_URL)
        page = ResetPasswordPage(driver)
        page.enter_email('mail')
        page.click_on_reset_button()
        assert page.is_password_field_visible()

    @allure.title('Проверка, что клик по кнопке показать/скрыть пароль делает поле активным')
    def test_visible_password_by_click_on_visible_button(sefl, driver):
        driver.get(Urls.FORGOT_PASSWORD_URL)
        page = ResetPasswordPage(driver)
        page.enter_email('mail')
        page.click_on_reset_button()
        page.click_on_show_hide_password_button()
        assert page.is_password_field_active()