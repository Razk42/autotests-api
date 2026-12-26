import httpx

from tools.fakers import get_random_email

BASE_URL = "http://localhost:8000/api/v1"

# Создаем пользователя
create_user_payload = {
    "email": get_random_email(),
    "password": "string",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string"
}
create_user_response = httpx.post(
    f"{BASE_URL}/users",
    json=create_user_payload
)
create_user_response.raise_for_status()
create_user_response_data = create_user_response.json()
print("Create user data:", create_user_response_data)
print("Status Code:", create_user_response.status_code)

# Проходим аутентификацию
login_payload = {
    "email": create_user_payload["email"],
    "password": create_user_payload["password"]
}
login_response = httpx.post(
    f"{BASE_URL}/authentication/login",
    json=login_payload
)
login_response.raise_for_status()
login_response_data = login_response.json()
print("Login data:", login_response_data)
print("Status Code:", login_response.status_code)

# Обновляем данные пользователя
user_id = create_user_response_data["user"]["id"]
access_token = login_response_data["token"]["accessToken"]
update_user_headers = {"Authorization": f"Bearer {access_token}"}
update_user_payload = {
    "email": get_random_email(),
    "lastName": "updated last name",
    "firstName": "updated first name",
    "middleName": "updated middle name"
}
update_user_response = httpx.patch(
    f"{BASE_URL}/users/{user_id}",
    headers=update_user_headers,
    json=update_user_payload
)
update_user_response.raise_for_status()
update_user_response_data = update_user_response.json()
print("Update user data:", update_user_response_data)
print("Status Code:", update_user_response.status_code)
