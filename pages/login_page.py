import allure

from data import email
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Переход на стрницу восстановления пароля')
    def go_to_recover_password_page(self):
        self.click_element(LoginPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.click_element(LoginPageLocators.RECOVERY_BUTTON)
        return self.find_element_with_wait(LoginPageLocators.RECOVERY_PLACE)

    @allure.step('Ввод почты и восстановление доступа')
    def enter_email_and_recover(self):
        self.add_text_to_element(LoginPageLocators.EMAIL_FIELD, email())
        self.click_element(LoginPageLocators.RECOVERY_BUTTON_IN_MAIL)
        return self.find_element_with_wait(LoginPageLocators.SAVE_BUTTON)

    @allure.step('Ввод почты и "показать" пароль')
    def enter_email_and_recover_and_enter_password(self):
        self.add_text_to_element(LoginPageLocators.EMAIL_FIELD, email())
        self.click_element(LoginPageLocators.RECOVERY_BUTTON_IN_MAIL)
        self.click_element(LoginPageLocators.SHOW_HIDE_PASSWORD_BUTTON)
        return self.find_element_with_wait(LoginPageLocators.PASSWORD_FIELD_ACTIVE)
