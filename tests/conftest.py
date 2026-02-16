import pytest
from api_client.client import APIClient
from test_data import generate_unique_user

# Сделала api_client фикстурой для удобства и повторного использования в тестах, 
# чтобы не создавать объект вручную в каждом тесте.
@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def delete_user(api_client: APIClient):
    access_tokens = []

    yield access_tokens

    for token in access_tokens:
        api_client.delete_user(token)


@pytest.fixture
def registered_user(api_client: APIClient): 
    user_data = generate_unique_user()
    response = api_client.create_user(payload=user_data)
    access_token = response.json()["accessToken"]

    yield {"user": user_data, "access_token": access_token}

    api_client.delete_user(access_token)


