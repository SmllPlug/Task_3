from selenium.webdriver.common.by import By


class ResetPasswordButtonLocators:
    RESET_PASSWORD_BUTTON = (
        By.XPATH,
        '//a[@href="/forgot-password"]'
    )


class ResetPasswordFormLocators:
    MAIL_FORM = (
        By.XPATH,
        '//input[@name="name"]'
    )

    RESET_BUTTON = (
        By.XPATH,
        '//button[normalize-space()="Восстановить"]'
    )

    PASSWORD_VISIBLE_BUTTON = (
        By.CSS_SELECTOR,
        '.input__icon-action'
    )

    PASSWORD_INPUT_INVISIBLE = (
        By.XPATH,
        '//div[contains(@class,"input_type_password")]'
    )

    PASSWORD_INPUT_VISIBLE = (
        By.XPATH,
        '//div[contains(@class,"input_type_text")]'
        )