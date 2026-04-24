from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        '//a[@href="/"]'
    )
    
    ORDER_FEED_BUTTON = (
        By.XPATH,
        '//a[@href="/feed"]'
    )

    INGREDIENT = (
        By.XPATH,
        '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa6d"]'
    )

    INGREDIENT_MODAL = (
        By.XPATH,
        '//h2[normalize-space()="Детали ингредиента"]'
    )

    CLOSE_MODAL_BUTTON = (
        By.XPATH,
        '//button[@type="button"]'
    )

    CONSTRUCTOR_ELEMENT = (
        By.CSS_SELECTOR,
        'div.constructor-element_pos_top'
    )

    COUNTER = (
        By.XPATH,
        '//p[contains(@class,"counter_counter__num")]'
    )

    CREATE_ORDER = (
        By.XPATH,
        '//button[normalize-space()="Оформить заказ"]'
    )

    ORDER_NUMBER = (
        By.XPATH,
        '//section[contains(@class,"Modal_modal_opened")]//h2[contains(@class,"text_type_digits-large")]'
    )

    CLOSE_ORDER_MODAL_BUTTON = (
    By.XPATH,
    '//section[contains(@class,"Modal_modal_opened")]//button'
    )

    ORDER_MODAL = (
        By.XPATH,
        '//section[contains(@class,"Modal_modal_opened")]'
    )