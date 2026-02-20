from selenium.webdriver.common.by import By


class ProfilePageLocators:
    LOGIN_PLACE = (By.XPATH, "//input[@value='{}']")
    ORDER_LIST_BUTTON = (By.XPATH, "//a[text()='История заказов']")
    ORDER_LIST_PLACE = (By.XPATH, "//div[contains(@class, 'OrderHistory_orderHistory')]")
    EXITE_BUTTON = (By.XPATH, "//button[text()='Выход']")
