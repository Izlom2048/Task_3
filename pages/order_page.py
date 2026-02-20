import allure

from locators.login_page_locators import LoginPageLocators
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Переход к конструктору')
    def go_to_constructor_page(self):
        self.click_element(OrderPageLocators.CONSTRUCTOR_BUTTON)
        return self.find_element_with_wait(OrderPageLocators.ASSEMBLE_THE_BURGER_PLACE)

    @allure.step('Переход к ленте заказов')
    def go_to_order_feed_page(self):
        self.click_element(OrderPageLocators.ORDER_FEED_BUTTON)
        return self.find_element_with_wait(OrderPageLocators.ORDER_FEED_PLACE)

    @allure.step('Переход к детальной информации по ингредиенту')
    def view_detail_ingredient_popup(self):
        self.click_element(OrderPageLocators.BUN_PLACE_BUTTON)
        return self.find_element_with_wait(OrderPageLocators.DETAIL_INGREDIENTS)

    @allure.step('Закрытие детальной информации по ингредиенту')
    def close_ingredient_popup(self):
        self.click_element(OrderPageLocators.BUN_PLACE_BUTTON)
        self.click_element(OrderPageLocators.CLOSE_INFO_BUTTON)
        return self.check_element_is_invisible(OrderPageLocators.DETAIL_INGREDIENTS)

    @allure.step('Добавление ингредиента в заказ')
    def counter_ingredient_after_add_him_to_order(self):
        self.drag_and_drop(OrderPageLocators.BUN_PLACE_BUTTON, OrderPageLocators.DRAG_AND_DROP_PLACE)
        return self.get_text_from_element(OrderPageLocators.BUN_COUNTER)

    @allure.step('Создание заказа')
    def auth_user_can_create_order(self, email, password):
        self.add_text_to_element(LoginPageLocators.EMAIL_FIELD, email)
        self.add_text_to_element(LoginPageLocators.PASSWORD_FIELD, password)
        self.click_element(LoginPageLocators.ENTER_BUTTON)
        return self.find_element_with_wait(OrderPageLocators.PLACE_AND_ORDER_BUTTON)
