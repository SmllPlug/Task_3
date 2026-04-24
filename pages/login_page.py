import allure


from selenium.webdriver.support import expected_conditions as EC


from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from utils.urls import Urls


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Ввод email')
    def enter_email(self, email):
        self.enter_text(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step('Ввод пароля')
    def enter_password(self, password):
        self.enter_text(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step('Нажатие на кнопку "Войти"')
    def click_login_button(self):
        self.click_js(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Ожидание успешного логина')
    def wait_for_success_login(self):
        self.wait.until(EC.url_to_be(Urls.BASE_URL))