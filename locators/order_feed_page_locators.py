from selenium.webdriver.common.by import By


class OrderFeedLocators:
    FIRST_ORDER = (
    By.XPATH,
    '(//ul[contains(@class,"OrderFeed_list")]//a[contains(@class,"OrderHistory_link")])[1]'
    )

    MODAL_ORDER = (
        By.XPATH,
        '//section[contains(@class,"Modal_modal_opened")]//p[normalize-space()="Выполнен"]'
    )

    ORDER_NUMBER_HISTORY = (
        By.XPATH,
        '//p[contains(@class,"text_type_digits-default")]'
    )

    TOTAL_ORDER_COUNT = (
        By.XPATH,
        '//p[normalize-space()="Выполнено за все время:"]/following-sibling::p'
    )

    DAILY_ORDER_COUNT = (
        By.XPATH,
        '//p[normalize-space()="Выполнено за сегодня:"]/following-sibling::p'
    )

    IN_WORK = (
    By.CSS_SELECTOR,
        'ul[class*="OrderFeed_orderListReady"]'
    )

    FIRST_ORDER_IN_FEED = (
        By.XPATH,
        '(//ul[contains(@class,"OrderFeed_list")]//p[contains(@class,"text_type_digits-default")])[1]'
    )