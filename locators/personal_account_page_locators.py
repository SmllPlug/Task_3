from selenium.webdriver.common.by import By


class PersonalAccountLocators:
    PERSONAL_ACCOUNT_BUTTON = (
        By.XPATH,
        '//a[@href="/account"]'
    )

    ORDER_HISTORY_BUTTON = (
        By.XPATH,
        '//a[@href="/account/order-history"]'
    )

    EXIT_BUTTON = (
        By.XPATH,
        '//button[normalize-space()="Выход"]'
    )

    EMAIL_INPUT = (
        By.XPATH,
        '//input[@name="name"]'
    )

    LOGIN_BUTTON = (
        By.XPATH,
        '//button[normalize-space()="Войти"]'
    )

  
    PASSWORD_INPUT = (
        By.XPATH,
        '//input[@name="Пароль"]'
    )