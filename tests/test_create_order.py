import pytest
import allure
from api_client.client import APIClient
from test_data import VALID_INGREDIENTS, INVALID_INGREDIENTS, EMPTY_INGREDIENTS, EMPTY_PAYLOAD


@allure.feature("Order")
@allure.story("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и валидными ингредиентами")
    @allure.description("Проверка успешного создания заказа авторизованным пользователем")
    def test_create_order_with_auth_and_ingredients(self, api_client: APIClient, registered_user):

        access_token = registered_user["access_token"]

        payload_ingredients = {
            "ingredients": VALID_INGREDIENTS
        }

        response_create = api_client.create_order(access_token=access_token, payload=payload_ingredients)

        assert response_create.status_code == 200
        assert response_create.json().get("success") == True
        assert "order" in response_create.json()


    @allure.title("Создание заказа с авторизацией без ингредиентов")
    @allure.description("Проверка ошибки при попытке создать заказ без ингредиентов")
    def test_create_order_with_auth_and_not_ingredients(self, api_client: APIClient, registered_user):

        access_token = registered_user["access_token"]

        payload_ingredients = {
            "ingredients": EMPTY_INGREDIENTS
        }

        response_create = api_client.create_order(access_token=access_token, payload=payload_ingredients)

        assert response_create.status_code == 400
        assert response_create.json().get("success") == False
        assert response_create.json().get("message") == "Ingredient ids must be provided"


    @allure.title("Создание заказа без авторизации с валидными ингредиентами")
    @allure.description("Проверка создания заказа без токена авторизации")
    def test_create_order_without_auth_and_ingredients(self, api_client: APIClient):

        payload = {
            "ingredients": VALID_INGREDIENTS
        }

        response = api_client.create_order(access_token=None, payload=payload)

        assert response.status_code == 200
        assert response.json().get("success") == True
        assert "order" in response.json()


    @allure.title("Создание заказа без ингредиентов и без авторизации")
    @allure.description("Проверка ошибки при создании заказа без ингредиентов")
    def test_create_order_without_ingredients(self, api_client: APIClient):

        response = api_client.create_order(access_token=None, payload=EMPTY_PAYLOAD)

        assert response.status_code == 400
        assert response.json().get("success") == False
        assert response.json().get("message") == "Ingredient ids must be provided"


    @allure.title("Создание заказа с неверным хешем ингредиентами")
    @allure.description("Проверка ошибки сервера при передаче невалидных хэшей ингредиентов")
    def test_create_order_with_invalid_ingredients  (self, api_client: APIClient, registered_user):

        access_token = registered_user["access_token"]
        
        payload = {
            "ingredients": INVALID_INGREDIENTS
        }

        response = api_client.create_order(access_token=access_token, payload=payload)

        assert response.status_code == 500
        assert "Internal Server Error" in response.text
