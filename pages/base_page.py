import allure


from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains


from utils.waiters import DEFAULT_WAIT_TIME


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_WAIT_TIME)

    @allure.step('Ожидание видимости элемента')
    def wait_for_element_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Ожидание кликабельности элемента')
    def wait_for_element_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step('Ожидание исчезновения элемента')
    def wait_for_element_invisible(self, locator):
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step('Ожидание наличия элемента в DOM')
    def wait_for_element_present(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    @allure.step('JS-клик по элементу')
    def click_on_element(self, element):
        self.driver.execute_script(
            'arguments[0].click();',
            element
        )

    @allure.step('Клик по локатору')
    def click(self, locator):
        element = self.wait_for_element_clickable(locator)
        element.click()

    @allure.step('Клик по локатору через JS')
    def click_js(self, locator):
        element = self.wait_for_element_clickable(locator)
        self.click_on_element(element)

    @allure.step('Получение текста элемента')
    def get_text_from_element(self, locator):
        element = self.wait_for_element_visible(locator)
        return element.text

    @allure.step('Ввод текста')
    def enter_text(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Получение текущего URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Перетащить элемент через JS')
    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_element_visible(source_locator)
        target = self.wait_for_element_visible(target_locator)

        self.driver.execute_script("""
            function createCustomEvent(type) {
                const event = new CustomEvent(type, {
                    bubbles: true,
                    cancelable: true
                });
                event.dataTransfer = {
                    data: {},
                    setData: function(key, value) {
                        this.data[key] = value;
                    },
                    getData: function(key) {
                        return this.data[key];
                    }
                };
                return event;
            }
            const source = arguments[0];
            const target = arguments[1];
            const dragStartEvent = createCustomEvent('dragstart');
            source.dispatchEvent(dragStartEvent);
            const dropEvent = createCustomEvent('drop');
            dropEvent.dataTransfer = dragStartEvent.dataTransfer;
            target.dispatchEvent(dropEvent);
            const dragEndEvent = createCustomEvent('dragend');
            dragEndEvent.dataTransfer = dragStartEvent.dataTransfer;
            source.dispatchEvent(dragEndEvent);
        """, source, target)