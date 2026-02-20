import allure

from locators.login_page_locators import LoginPageLocators
from locators.profile_page_locators import ProfilePageLocators
from pages.base_page import BasePage


class ProfilePage(BasePage):

    @allure.step('Заполнение почты и пароля')
    def enter_email_and_password(self, email, password):
        self.add_text_to_element(LoginPageLocators.EMAIL_FIELD, email)
        self.add_text_to_element(LoginPageLocators.PASSWORD_FIELD, password)
        self.click_element(LoginPageLocators.ENTER_BUTTON)
        self.click_element(LoginPageLocators.PERSONAL_ACCOUNT_BUTTON)
        locator_q_formatted = self.format_locators(
            ProfilePageLocators.LOGIN_PLACE, email)
        return locator_q_formatted

    @allure.step('Переход к списку заказов авторизованного пользователя')
    def go_to_order_list_auth_user_with_order(self, email, password):
        self.add_text_to_element(LoginPageLocators.EMAIL_FIELD, email)
        self.add_text_to_element(LoginPageLocators.PASSWORD_FIELD, password)
        self.click_element(LoginPageLocators.ENTER_BUTTON)
        self.click_element(LoginPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.click_element(ProfilePageLocators.ORDER_LIST_BUTTON)
        return self.find_element_with_wait(ProfilePageLocators.ORDER_LIST_PLACE)

    @allure.step('Переход к выходу из аккаунта')
    def exite_of_personal_account(self, email, password):
        self.add_text_to_element(LoginPageLocators.EMAIL_FIELD, email)
        self.add_text_to_element(LoginPageLocators.PASSWORD_FIELD, password)
        self.click_element(LoginPageLocators.ENTER_BUTTON)
        self.click_element(LoginPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.click_element(ProfilePageLocators.EXITE_BUTTON)
        return self.find_element_with_wait(LoginPageLocators.ENTER_PAGE)
