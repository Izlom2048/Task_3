import allure

from locators.login_page_locators import LoginPageLocators
from locators.order_feed_page_locators import OrderFeedPageLocators
from locators.order_page_locators import OrderPageLocators
from locators.profile_page_locators import ProfilePageLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    @allure.step('Открытие карточки заказа')
    def open_order_container(self):
        self.click_element(OrderFeedPageLocators.ORDER_CARD)
        return self.find_element_with_wait(OrderFeedPageLocators.ORDER_CONTAINER)

    @allure.step('Получение номера заказа из истории профиля')
    def compare_order_user_and_order_page(self, email, password):
        self.add_text_to_element(LoginPageLocators.EMAIL_FIELD, email)
        self.add_text_to_element(LoginPageLocators.PASSWORD_FIELD, password)
        self.click_element(LoginPageLocators.ENTER_BUTTON)
        self.click_element(LoginPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.click_element(ProfilePageLocators.ORDER_LIST_BUTTON)
        return self.get_text_from_element(OrderFeedPageLocators.NUMBER_ORDER_PLACE)

    @allure.step('Получение номера заказа из общей истории заказов')
    def compare_order_page(self):
        self.click_element(OrderPageLocators.ORDER_FEED_BUTTON)
        return self.get_text_from_element(OrderFeedPageLocators.NUMBER_ORDER_PLACE)

    @allure.step('Получение номера заказа в работе')
    def get_number_order_in_progress(self):
        self.driver.refresh()
        return self.get_text_from_element(OrderFeedPageLocators.NUMBER_ORDER_IN_PROGRESS_PLACE)

    @allure.step('Получение счетчиков элементов')
    def get_number_order_completed(self):
        self.driver.refresh()
        return self.find_elements_text(OrderFeedPageLocators.NUMBER_ORDER_COMPLETED_PLACE)
