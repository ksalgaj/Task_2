import pytest
import allure
from api_client.client import APIClient
from test_data import VALID_INGREDIENTS

@allure.feature("Order")
@allure.story("Получение заказов пользователя")
class TestGetUserOrders:

    @allure.title("Получение заказов без авторизации")
    @allure.description("Проверка ошибки при попытке получения заказов без токена")
    def test_get_user_orders_without_auth(self, api_client: APIClient):

        response = api_client.get_user_orders(access_token=None)

        assert response.status_code == 401 
        assert response.json().get("success") == False
        assert response.json().get("message") == "You should be authorised"


    @allure.title("Получение заказов авторизованного пользователя")
    @allure.description("Проверка успешного получения списка заказов пользователя")
    def test_get_user_orders_with_auth(self, api_client: APIClient, registered_user):

        access_token = registered_user["access_token"]

        payload = {
            "ingredients": VALID_INGREDIENTS
        }

        create_response = api_client.create_order(access_token=access_token, payload=payload)

        assert create_response.status_code == 200

        response = api_client.get_user_orders(access_token=access_token)

        assert response.status_code == 200
        assert response.json().get("success") == True
        assert "orders" in response.json()
        assert len(response.json()["orders"]) > 0

