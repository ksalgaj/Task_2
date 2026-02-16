import pytest
import allure
from api_client.client import APIClient
from test_data import UPDATED_EMAIL, UPDATED_NAME

@allure.feature("User")
@allure.story("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Изменение данных авторизованного пользователя")
    @allure.description("Проверка успешного изменения email или name при наличии авторизации")
    @pytest.mark.parametrize(
        "field, new_value",
        [
            ("email", UPDATED_EMAIL),
            ("name", UPDATED_NAME)
        ]
    )
    def test_update_user_with_auth(self, api_client: APIClient, registered_user, field, new_value):

        access_token = registered_user["access_token"]
        update_payload = {field: new_value}

        response_update = api_client.update_user_data(access_token=access_token, payload=update_payload)

        assert response_update.status_code == 200
        assert response_update.json().get("success") is True

        user_data = response_update.json()["user"]
        assert user_data[field] == new_value


    @allure.title("Изменение данных без авторизации")
    @allure.description("Проверка ошибки при попытке изменения данных без токена")
    @pytest.mark.parametrize(
        "field, new_value",
        [
            ("email", UPDATED_EMAIL),
            ("name", UPDATED_NAME)
        ]
    )
    def test_update_user_without_auth(self, api_client: APIClient, field, new_value):
        update_payload = {field: new_value}

        response_update = api_client.update_user_data(access_token=None, payload=update_payload)

        assert response_update.status_code == 401
        assert response_update.json().get("success") is False
        assert response_update.json().get("message") == "You should be authorised"

