import requests

BASE_URL = "http://127.0.0.1:8000/api"

# 1. Регистрация
register_data = {
    "username": "testuser",
    "password": "123456",
    "email": "test@test.com"
}

requests.post(f"{BASE_URL}/register/", json=register_data)


# 2. Авторизация
login_data = {
    "username": "testuser",
    "password": "123456"
}

response = requests.post(f"{BASE_URL}/login/", json=login_data)
tokens = response.json()

access = tokens['access']


headers = {
    "Authorization": f"Bearer {access}"
}


# 3. Получение категорий
categories = requests.get(f"{BASE_URL}/categories/", headers=headers)
print(categories.json())


# 4. Создание товара
product_data = {
    "name": "Телефон",
    "description": "Хороший телефон",
    "price": 100,
    "category": 1
}

requests.post(f"{BASE_URL}/products/", json=product_data, headers=headers)


# 5. Получение товаров
products = requests.get(f"{BASE_URL}/products/", headers=headers)
print(products.json())


# 6. Детально о товаре
product_detail = requests.get(f"{BASE_URL}/products/1/", headers=headers)
print(product_detail.json())


# 7. Обновление товара
update_data = {
    "price": 150
}

requests.patch(f"{BASE_URL}/products/1/", json=update_data, headers=headers)


# 8. Удаление товара
requests.delete(f"{BASE_URL}/products/1/", headers=headers)