import requests
import allure


class APIClient:
    BASE_URL = "https://stellarburgers.education-services.ru/api"

    @allure.step("Создание пользователя")
    def create_user(self, payload):
        return requests.post(f"{self.BASE_URL}/auth/register", data=payload)
    
    @allure.step("Авторизация пользователя")
    def login_user(self, payload):
        return requests.post(f"{self.BASE_URL}/auth/login", data=payload)
    
    @allure.step("Удаление пользователя")
    def delete_user(self, access_token: str):
        headers = {
            "Authorization": access_token
        }

        return requests.delete(f"{self.BASE_URL}/auth/user", headers=headers)
    
    @allure.step("Обновление данных пользователя")
    def update_user_data(self, access_token: str, payload):
        
        headers = {}
        if access_token:
            headers["Authorization"] = access_token

        return requests.patch(f"{self.BASE_URL}/auth/user", headers=headers, data=payload)
    
    @allure.step("Создание заказа")
    def create_order(self, access_token: str, payload):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token

        return requests.post(f"{self.BASE_URL}/orders", headers=headers, data=payload)
    
    @allure.step("Получение заказов пользователя")
    def get_user_orders(self, access_token):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        
        return requests.get(f"{self.BASE_URL}/orders", headers=headers)

        
        


