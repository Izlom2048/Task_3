import pytest
from selenium import webdriver

from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage
from pages.order_page import OrderPage
from pages.profile_page import ProfilePage


@pytest.fixture(params=['Chrome', 'Firefox'])
def driver(request):
    if request.param == 'Chrome':
        browser_name = 'Chrome'
        driver = webdriver.Chrome()
    else:
        browser_name = 'Firefox'
        driver = webdriver.Firefox()
        driver.set_window_size(1920, 1080)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def login_page(driver):
    page = LoginPage(driver)
    return page

@pytest.fixture(scope="function")
def profile_page(driver):
    page = ProfilePage(driver)
    return page

@pytest.fixture(scope="function")
def order_page(driver):
    page = OrderPage(driver)
    return page

@pytest.fixture(scope="function")
def order_feed_page(driver):
    page = OrderFeedPage(driver)
    return page
