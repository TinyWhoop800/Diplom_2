import pytest
from helpers.api_client import ApiClient
from helpers.data_generator import DataGenerator


@pytest.fixture
def api_client():
    """Фикстура для API клиента"""
    return ApiClient()


@pytest.fixture
def data_generator():
    """Фикстура для генератора данных"""
    return DataGenerator()


@pytest.fixture
def setup_user(api_client, data_generator):
    """Фикстура для создания пользователя с автоматическим удалением после теста"""
    created_users = []

    def _create_user(user_data=None):
        """Создает пользователя и возвращает данные"""
        if user_data is None:
            user_data = data_generator.generate_user_data()

        response, status_code = api_client.create_user(user_data)
        if status_code == 200:
            # Сохраняем данные для cleanup
            created_users.append((user_data, response.accessToken))
            return user_data, response, status_code
        return user_data, response, status_code

    yield _create_user

    # Cleanup: удаляем всех созданных пользователей после теста
    for user_data, access_token in created_users:
        if access_token:
            api_client.delete_user(access_token)


@pytest.fixture
def authenticated_user(setup_user):
    """Фикстура для создания и авторизации пользователя"""
    user_data, response, status_code = setup_user()

    if status_code == 200:
        return user_data, response.accessToken
    else:
        pytest.fail(f"Не удалось создать пользователя для теста: {status_code}")


@pytest.fixture
def valid_ingredients(api_client):
    """Фикстура для получения валидных ингредиентов с API"""
    response = api_client.get_ingredients()
    assert response.status_code == 200, f"Не удалось получить ингредиенты: {response.status_code}"

    data = response.json()
    assert data["success"] == True, "API должно вернуть success: true"
    assert "data" in data, "В ответе должен быть ключ 'data'"

    # Берем ID первых 2 валидных ингредиентов
    ingredients = [ingredient["_id"] for ingredient in data["data"][:2]]
    print(f"Используем ингредиенты: {ingredients}")
    return ingredients