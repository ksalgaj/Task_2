import pytest
import allure
from api_client.client import APIClient
import test_data 

@allure.feature("User")
@allure.story("Авторизация пользователя")
class TestLoginUser:

    @allure.title("Успешная авторизация пользователя")
    @allure.description("Проверка успешного входа зарегистрированного пользователя")
    def test_login_user_success(self, api_client: APIClient, registered_user):

        user_data = registered_user["user"]

        payload = {
            "email": user_data["email"],
            "password": user_data["password"],
            "name": user_data["name"]
        }

        response = api_client.login_user(payload)

        assert response.status_code == 200
        assert response.json().get("success") == True
        assert "accessToken" in response.json() 
        assert "refreshToken" in response.json()


    @allure.title("Авторизация с неверным email и паролем")
    @allure.description("Проверка ошибки при попытке входа с некорректными данными")
    def test_login_with_invalid_login_and_password(self, api_client: APIClient):
        payload = {
            "email": test_data.INVALID_EMAIL,
            "password": test_data.INVALID_PASSWORD
        }

        response = api_client.login_user(payload)

        assert response.status_code == 401
        assert response.json().get("success") == False
        assert response.json().get("message") == "email or password are incorrect"
