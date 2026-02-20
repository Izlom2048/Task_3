import requests

from urls import URL_API_REGISTER, URL_API_AUTH_USER, URL_API_ORDERS


class ApiUser:

    @staticmethod
    def create_user(params):
        response = requests.post(URL_API_REGISTER, json=params)
        return response.json(), response.status_code

    @staticmethod
    def delete_user(params):
        headers = {'Authorization': params}
        requests.delete(URL_API_AUTH_USER, headers=headers)

    @staticmethod
    def create_order_auth_user(token, params):
        headers = {'Authorization': token}
        response = requests.post(URL_API_ORDERS, headers=headers, json=params)
        return response.json(), response.status_code
