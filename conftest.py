import pytest


from selenium import webdriver


from utils.urls import Urls
from utils.data import UserData
from utils.generator import register_user, delete_user, login_user
from pages.login_page import LoginPage


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    if request.param == 'chrome':
        options = webdriver.ChromeOptions()
        driver = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(options=options)
    driver.set_window_size(1920, 1080)
    yield driver
    driver.quit()


@pytest.fixture
def created_user():
    user = UserData.get_user_for_register()
    register_response = register_user(user)
    api_login_response = login_user(user['email'], user['password'])
    access_token = register_response.json().get('accessToken')
    yield user
    if access_token:
        delete_user(access_token)


@pytest.fixture
def authorized_user(driver, created_user):
    driver.get(Urls.LOGIN_URL)
    login_page = LoginPage(driver)
    login_page.enter_email(created_user['email'])
    login_page.enter_password(created_user['password'])
    login_page.click_login_button()
    login_page.wait_for_success_login()
    yield