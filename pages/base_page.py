import time
import allure

from selenium.common import ElementClickInterceptedException
from selenium.webdriver import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators.login_page_locators import LoginPageLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step('Открытие страницы по URL: {url}')
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step('Поиск элемента')
    def find_element_with_wait(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Ввод текста в элемент')
    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    @allure.step('Получение текста из элемента')
    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    @allure.step('Форматирование локаторов')
    def format_locators(self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)
        return method, locator

    @allure.step('Прокрутка к обозначенному последнему элементу')
    def find_elements_text(self, locator):
        wait = WebDriverWait(self.driver, self.timeout)
        elements = wait.until(EC.presence_of_all_elements_located(locator))
        return [el.text for el in elements]

    def is_firefox(self) -> bool:
        return (self.driver.capabilities.get("browserName") or "").lower() == "firefox"

    def overlay_visible(self) -> bool:
        return any(el.is_displayed() for el in self.driver.find_elements(*LoginPageLocators.OVERLAY))

    def prepare_for_click_firefox(self):
        if not self.is_firefox():
            return
        if self.overlay_visible():
            self.driver.switch_to.active_element.send_keys(Keys.ESCAPE)

    @allure.step('Переход по кнопке')
    def click_element(self, locator, retries: int = 3):
        for i in range(retries):
            self.prepare_for_click_firefox()
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
                return
            except ElementClickInterceptedException:
                time.sleep(0.1)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step('Ожидание отображения элемента')
    def check_element_is_invisible(self, locator):
        element = WebDriverWait(self.driver, 5).until(EC.invisibility_of_element(locator))
        return not element.is_displayed()

    @allure.step('Перетаскивание элемента')
    def drag_and_drop(self, locator_from, locator_to):
        element_from = self.driver.find_element(*locator_from)
        element_to = self.driver.find_element(*locator_to)
        self.driver.execute_script("""
                   var source = arguments[0];
                   var target = arguments[1];
                   var evt = document.createEvent("DragEvent");
                   evt.initMouseEvent("dragstart", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                   source.dispatchEvent(evt);
                   evt = document.createEvent("DragEvent");
                   evt.initMouseEvent("dragenter", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                   target.dispatchEvent(evt);
                   evt = document.createEvent("DragEvent");
                   evt.initMouseEvent("dragover", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                   target.dispatchEvent(evt);
                   evt = document.createEvent("DragEvent");
                   evt.initMouseEvent("drop", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                   target.dispatchEvent(evt);
                   evt = document.createEvent("DragEvent");
                   evt.initMouseEvent("dragend", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                   source.dispatchEvent(evt);
               """, element_from, element_to)
