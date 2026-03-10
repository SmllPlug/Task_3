import allure


from pages.base_page import BasePage
from locators.reset_password_page_locators import ResetPasswordButtonLocators, ResetPasswordFormLocators


class ResetPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    @allure.step('Нажатие на кнопку "Восстановить пароль"')
    def click_on_reset_password_button(self):
        self.click_js(ResetPasswordButtonLocators.RESET_PASSWORD_BUTTON)

    @allure.step('Ввод почты')
    def enter_email(self, mail):
        self.enter_text(ResetPasswordFormLocators.MAIL_FORM, mail)

    @allure.step('Нажатие на кнопку "Восстановить"')
    def click_on_reset_button(self):
        self.click_js(ResetPasswordFormLocators.RESET_BUTTON)

    @allure.step('Нажатие на кнопку "показать/скрыть пароль"')
    def click_on_show_hide_password_button(self):
        self.click_js(ResetPasswordFormLocators.PASSWORD_VISIBLE_BUTTON)

    @allure.step('Проверка видимости поля пароль')
    def is_password_field_visible(self):
        return  self.wait_for_element_visible(ResetPasswordFormLocators.PASSWORD_VISIBLE_BUTTON)

    @allure.step('Проверка видимости пароля')
    def is_password_field_active(self):
        return self.wait_for_element_visible(ResetPasswordFormLocators.PASSWORD_INPUT_VISIBLE)