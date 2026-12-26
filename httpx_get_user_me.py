import httpx

BASE_URL = "http://localhost:8000/api/v1"

# Данные для входа в систему
login_payload = {
    "email": "qa.student@example.com",
    "password": "qa-student-pass"
}

# Выполняем запрос на аутентификацию
login_response = httpx.post(
    f"{BASE_URL}/authentication/login",
    json=login_payload
)
login_response.raise_for_status()
login_response_data = login_response.json()

# Передаем полученный accessToken в заголовке запроса
access_token = login_response_data["token"]["accessToken"]
get_user_me_headers = {"Authorization": f"Bearer {access_token}"}

# Выполняем запрос на получение данных о текущем пользователе
get_user_me_response = httpx.get(
    f"{BASE_URL}/users/me",
    headers=get_user_me_headers
)
get_user_me_response_data = get_user_me_response.json()

# Выводим данные пользователя и статус код
print("Get user me response:", get_user_me_response_data)
print("Status Code:", get_user_me_response.status_code)
