import allure

import urls
from api_support_methods import ApiUser
from data import generating_credentials, ingredients


class TestOrderFeedPage:

    @allure.title('Открытие всплывающего окна с деталями заказа')
    def test_open_card_container(self, driver, order_feed_page):
        order_feed_page.go_to_url(urls.URL_ORDER_FEED_PAGE)
        assert order_feed_page.open_order_container()

    @allure.title('Заказы пользователя из раздела "История заказов" отображаются на странице "Лента заказов"')
    def test_go_to_order_list(self,driver, order_feed_page):
        data = generating_credentials()
        ingredients_data = ingredients()
        response_data, status_code = ApiUser.create_user(data)
        response_number, status_code = ApiUser.create_order_auth_user(response_data['accessToken'], ingredients_data)
        order_feed_page.go_to_url(urls.URL_LOGIN_PAGE)
        assert order_feed_page.compare_order_user_and_order_page(data['email'], data['password']) == f'#0{response_number['order']['number']}'
        assert order_feed_page.compare_order_page() == f'#0{response_number['order']['number']}'
        ApiUser.delete_user(response_data['accessToken'])

    @allure.title('При создании нового заказа счётчик "Выполнено за всё время" и "Выполнено за сегодня" увеличивается')
    def test_counter_order(self,driver, order_feed_page):
        order_feed_page.go_to_url(urls.URL_ORDER_FEED_PAGE)
        original_list = order_feed_page.get_number_order_completed()
        data = generating_credentials()
        ingredients_data = ingredients()
        response_data, status_code = ApiUser.create_user(data)
        ApiUser.create_order_auth_user(response_data['accessToken'], ingredients_data)
        after_create_order_list = order_feed_page.get_number_order_completed()
        assert original_list[0] < after_create_order_list[0] and original_list[1] < after_create_order_list[1]
        ApiUser.delete_user(response_data['accessToken'])

    @allure.title('После оформления заказа его номер появляется в разделе "В работе"')
    def test_order_in_progress(self,driver, order_feed_page):
        order_feed_page.go_to_url(urls.URL_ORDER_FEED_PAGE)
        data = generating_credentials()
        ingredients_data = ingredients()
        response_data, status_code = ApiUser.create_user(data)
        response_number, status_code = ApiUser.create_order_auth_user(response_data['accessToken'], ingredients_data)
        assert order_feed_page.get_number_order_in_progress() == f'0{response_number['order']['number']}'
        ApiUser.delete_user(response_data['accessToken'])
