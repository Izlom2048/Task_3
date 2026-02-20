import allure

import urls
from api_support_methods import ApiUser
from data import generating_credentials, ingredients


class TestProfilePage:

    @allure.title('Переход по клику на "Личный кабинет"')
    def test_go_to_personal_account(self, driver, profile_page):
        data = generating_credentials()
        response_data, status_code = ApiUser.create_user(data)
        profile_page.go_to_url(urls.URL_LOGIN_PAGE)
        assert profile_page.enter_email_and_password(data['email'], data['password'])
        ApiUser.delete_user(response_data['accessToken'])

    @allure.title('Переход в раздел "История заказов"')
    def test_go_to_order_list(self, driver, profile_page):
        data = generating_credentials()
        ingredients_data = ingredients()
        response_data, status_code = ApiUser.create_user(data)
        ApiUser.create_order_auth_user(response_data['accessToken'], ingredients_data)
        profile_page.go_to_url(urls.URL_LOGIN_PAGE)
        assert profile_page.go_to_order_list_auth_user_with_order(data['email'], data['password'])
        ApiUser.delete_user(response_data['accessToken'])

    @allure.title('Выход из аккаунта')
    def test_exite_of_personal_account(self, driver, profile_page):
        data = generating_credentials()
        response_data, status_code = ApiUser.create_user(data)
        profile_page.go_to_url(urls.URL_LOGIN_PAGE)
        assert profile_page.exite_of_personal_account(data['email'], data['password'])
        ApiUser.delete_user(response_data['accessToken'])
