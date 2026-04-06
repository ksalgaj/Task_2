import time

# Константы 
INVALID_EMAIL = "wrong_user@mail.com"
INVALID_PASSWORD = "wrong_password"

UPDATED_EMAIL = "updated_email@mail.ru"
UPDATED_NAME = "Updated Name"

VALID_INGREDIENTS = [
    "61c0c5a71d1f82001bdaaa72",
    "61c0c5a71d1f82001bdaaa70"
]

INVALID_INGREDIENTS = [
    "invalid_hash_123"
]

EMPTY_INGREDIENTS = []
EMPTY_PAYLOAD = {}

# Функция генерации уникального пользователя
def generate_unique_user():
    data = time.time_ns()
    return {
        "email": f"user_{data}@mail.ru",
        "password": f"password_{data}",
        "name": f"user_name_{data}"
    }
