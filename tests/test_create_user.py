import pytest
import allure
from api_client.client import APIClient
from test_data import generate_unique_user


@allure.feature("User")
@allure.story("Создание пользователя")
class TestCreateUser:

    @allure.title("Успешное создание пользователя")
    @allure.description("Проверка успешной регистрации нового пользователя")
    def test_create_user_success(self, api_client: APIClient, delete_user):
        test_data = generate_unique_user()
        response = api_client.create_user(payload=test_data)

        assert response.status_code == 200
        assert response.json().get("success") == True
        assert "accessToken" in response.json() 
        assert "refreshToken" in response.json()

        access_token = response.json().get("accessToken")
        delete_user.append(access_token)


    @allure.title("Создание дубликата пользователя")
    @allure.description("Проверка ошибки при попытке повторной регистрации пользователя")
    def test_create_duplicate_user(self, api_client: APIClient, registered_user):

        user_data = registered_user["user"]

        response = api_client.create_user(payload=user_data)

        assert response.status_code == 403
        assert response.json().get("success") == False
        assert response.json().get("message") == "User already exists"


    @allure.title("Создание пользователя без обязательного поля")
    @allure.description("Проверка ошибки при отсутствии обязательного поля")
    @pytest.mark.parametrize(
            "missing_field", 
            ["email", "password", "name"]
    )
    def test_create_user_missing_required_field(self, api_client: APIClient, registered_user, missing_field):

        user_data = registered_user["user"].copy()

        user_data[missing_field] = "" 

        response = api_client.create_user(payload=user_data)

        assert response.status_code == 403
        assert response.json().get("success") == False
        assert response.json().get("message") == "Email, password and name are required fields"
