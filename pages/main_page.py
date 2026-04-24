import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Нажатие на кнопку "Конструктор"')
    def click_on_constructor_button(self):
        self.click_js(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Ожидание видимости кнопки "Конструктор"')
    def wait_for_constructor_button_visible(self):
        return self.wait_for_element_visible(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Нажатие на кнопку "Лента заказов"')
    def click_on_order_feed_button(self):
        self.click_js(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Ожидание видимости кнопки "Лента заказов"')
    def wait_for_order_feed_button_visible(self):
        return self.wait_for_element_visible(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Ожидание видимости кнопки крестик')
    def wait_for_cross_button_visible(self):
        return self.wait_for_element_visible(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step('Нажатие на ингредиент')
    def click_on_ingredient(self):
        self.click(MainPageLocators.INGREDIENT)

    @allure.step('Закрытие модального окна ингредиента')
    def close_ingredient_modal(self):
        self.click(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step('Добавление ингредиента в заказ')
    def add_ingredient_to_order(self):
        self.wait_for_element_visible(MainPageLocators.INGREDIENT)
        self.drag_and_drop(
            MainPageLocators.INGREDIENT,
            MainPageLocators.CONSTRUCTOR_ELEMENT
        )

    @allure.step('Получение значения счетчика ингредиента')
    def get_count_value(self):
        element = self.wait_for_element_visible(MainPageLocators.COUNTER)
        value = element.text
        if not value:
            value = '0'
        return int(value)

    @allure.step('Ожидание изменения счетчика ингредиента')
    def wait_for_counter_changed(self, old_value):
        self.wait.until(
            lambda driver: int(self.get_count_value()) > old_value
        )

    @allure.step('Нажатие на кнопку "Оформить заказ"')
    def click_on_create_order_button(self):
        self.wait_for_element_clickable(MainPageLocators.CREATE_ORDER)
        self.click_js(MainPageLocators.CREATE_ORDER)

    @allure.step('Проверка, что модальное окно ингредиента отображается')
    def wait_for_ingredient_modal_visible(self):
        return self.wait_for_element_visible(MainPageLocators.INGREDIENT_MODAL)

    @allure.step('Ожидание закрытия модального окна ингредиента')
    def wait_for_ingredient_modal_closed(self):
        return self.wait_for_element_invisible(MainPageLocators.INGREDIENT_MODAL)

    @allure.step('Ожидание появления номера заказа')
    def wait_for_order_number_visible(self):
        return self.wait_for_element_visible(MainPageLocators.ORDER_NUMBER)

    @allure.step('Получение номера заказа')
    def get_order_number(self):
        return self.get_text_from_element(MainPageLocators.ORDER_NUMBER)

    @allure.step('Закрытие модального окна заказа')
    def close_order_modal(self):
        self.click_js(MainPageLocators.CLOSE_ORDER_MODAL_BUTTON)

    @allure.step('Ожидание закрытия модального окна заказа')
    def wait_for_order_modal_closed(self):
        return self.wait_for_element_invisible(MainPageLocators.ORDER_MODAL)

    @allure.step('Получение реального номера заказа')
    def get_actual_order_number(self):
        self.wait.until(
            lambda driver: self.get_order_number().strip().isdigit()
            and self.get_order_number().strip() != '9999'
        )
        return self.get_order_number().strip()