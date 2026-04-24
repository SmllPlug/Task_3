import allure


from selenium.webdriver.support import expected_conditions as EC


from pages.base_page import BasePage
from locators.personal_account_page_locators import PersonalAccountLocators
from utils.urls import Urls


class PersonalAccountPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    @allure.step('Нажатие на кнопку "Личный кабинет"')
    def click_on_personal_account_button(self):
        self.click_js(PersonalAccountLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step('Проверка видимости кнопки "История заказов"')
    def is_history_button_visible(self):
        return self.wait_for_element_visible(PersonalAccountLocators.ORDER_HISTORY_BUTTON)

    @allure.step('Нажатие на кнопку "История заказов"')
    def click_on_order_history_button(self):
        self.click_js(PersonalAccountLocators.ORDER_HISTORY_BUTTON)

    @allure.step('Нажатие на кнопку "Выход"')
    def click_on_exit_button(self):
        self.click_js(PersonalAccountLocators.EXIT_BUTTON)

    @allure.step('Ожидание выхода из аккаунта')
    def wait_for_logout(self):
        self.wait.until(EC.url_to_be(Urls.LOGIN_URL))