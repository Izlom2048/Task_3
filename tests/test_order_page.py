import allure

import urls
from api_support_methods import ApiUser
from data import generating_credentials


class TestOrderPage:

    @allure.title('Переход по клику на "Конструктор"')
    def test_go_to_constructor_page(self, driver, order_page):
        order_page.go_to_url(urls.URL_LOGIN_PAGE)
        assert order_page.go_to_constructor_page()

    @allure.title('Переход по клику на "Лента заказов"')
    def test_go_to_order_feed_page(self, order_page):
        order_page.go_to_url(urls.URL_LOGIN_PAGE)
        assert order_page.go_to_order_feed_page()

    @allure.title('Если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_view_detail_ingredient_popup(self, order_page):
        order_page.go_to_url(urls.URL_ORDER_PAGE)
        assert order_page.view_detail_ingredient_popup()

    @allure.title('Всплывающее окно закрывается кликом по крестику')
    def test_close_ingredient_popup(self, order_page):
        order_page.go_to_url(urls.URL_ORDER_PAGE)
        assert order_page.close_ingredient_popup()

    @allure.title('При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента')
    def test_counter_ingredient_after_add_him_to_order(self, order_page):
        order_page.go_to_url(urls.URL_ORDER_PAGE)
        assert order_page.counter_ingredient_after_add_him_to_order() == '2'

    @allure.title('Залогиненный пользователь может оформить заказ')
    def test_auth_user_can_create_order(self, order_page):
        data = generating_credentials()
        response_data, status_code = ApiUser.create_user(data)
        order_page.go_to_url(urls.URL_LOGIN_PAGE)
        assert order_page.auth_user_can_create_order(data['email'], data['password'])
        ApiUser.delete_user(response_data['accessToken'])
