import allure

import urls


class TestLoginPage:

    @allure.title('Переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    def test_go_to_recover_password_page(self, driver, login_page):
        login_page.go_to_url(urls.URL_LOGIN_PAGE)
        assert login_page.go_to_recover_password_page()

    @allure.title('Ввод почты и клик по кнопке «Восстановить»')
    def test_enter_email_and_recover(self, driver, login_page):
        login_page.go_to_url(urls.URL_RESET_PASSWORD_PAGE)
        assert login_page.enter_email_and_recover()

    @allure.title('Клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его')
    def test_show_hide_active_password_field(self, driver, login_page):
        login_page.go_to_url(urls.URL_RESET_PASSWORD_PAGE)
        assert login_page.enter_email_and_recover_and_enter_password()
