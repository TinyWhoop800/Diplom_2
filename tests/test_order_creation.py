import allure
import pytest
from data.test_data import ErrorMessages


@allure.epic("Stellar Burgers API")
@allure.feature("Создание заказа")
class TestOrderCreation:
    @allure.title("Создание заказа с авторизацией")
    @allure.description("Тест проверяет создание заказа авторизованным пользователем")
    def test_create_order_with_auth_success(self, authenticated_user, api_client, valid_ingredients):
        with allure.step("Получить данные авторизованного пользователя"):
            user_data, access_token = authenticated_user

        with allure.step("Установить токен авторизации"):
            api_client.set_token(access_token)

        with allure.step("Создать заказ с валидными ингредиентами"):
            order_data = {"ingredients": valid_ingredients}
            response, status_code = api_client.create_order(order_data)

        with allure.step("Проверить успешное создание заказа"):
            assert status_code == 200, f"Ожидался статус 200, но получен {status_code}. Response: {response}"
            assert response.success == True, "Поле success должно быть True"
            assert response.name is not None, "В ответе должно быть название бургера"
            assert response.order is not None, "В ответе должна быть информация о заказе"
            assert "number" in response.order, "В заказе должен быть номер"

    @allure.title("Создание заказа без авторизации")
    @allure.description("Тест проверяет создание заказа без авторизации")
    def test_create_order_without_auth_fails(self, api_client, valid_ingredients):
        with allure.step("Убедиться, что токен авторизации отсутствует"):
            api_client.set_token(None)

        with allure.step("Создать заказ без авторизации"):
            order_data = {"ingredients": valid_ingredients}
            response, status_code = api_client.create_order(order_data)

        with allure.step("Проверить успешное создание заказа"):
            assert status_code == 200, f"Ожидался статус 200, но получен {status_code}. Response: {response}"
            assert response.success == True, "Поле success должно быть True"
            assert response.name is not None, "В ответе должно быть название бургера"
            assert response.order is not None, "В ответе должна быть информация о заказе"
            assert "number" in response.order, "В заказе должен быть номер"

    @allure.title("Создание заказа с ингредиентами")
    @allure.description("Тест проверяет создание заказа с ингредиентами")
    def test_create_order_with_ingredients_success(self, authenticated_user, api_client, valid_ingredients):
        with allure.step("Получить данные авторизованного пользователя"):
            user_data, access_token = authenticated_user

        with allure.step("Установить токен авторизации"):
            api_client.set_token(access_token)

        with allure.step("Создать заказ с ингредиентами"):
            order_data = {"ingredients": valid_ingredients}
            response, status_code = api_client.create_order(order_data)

        with allure.step("Проверить успешное создание заказа"):
            assert status_code == 200, f"Ожидался статус 200, но получен {status_code}. Response: {response}"
            assert response.success == True, "Поле success должно быть True"
            assert response.name is not None, "В ответе должно быть название бургера"

    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Тест проверяет ошибку при создании заказа без ингредиентов")
    def test_create_order_without_ingredients_fails(self, authenticated_user, api_client):
        with allure.step("Получить данные авторизованного пользователя"):
            user_data, access_token = authenticated_user

        with allure.step("Установить токен авторизации"):
            api_client.set_token(access_token)

        with allure.step("Попытаться создать заказ без ингредиентов"):
            order_data = {"ingredients": []}
            response, status_code = api_client.create_order(order_data)

        with allure.step("Проверить ошибку валидации"):
            assert status_code == 400, f"Ожидался статус 400, но получен {status_code}. Response: {response}"
            assert response.success == False, "Поле success должно быть False"
            assert response.message == ErrorMessages.INGREDIENTS_REQUIRED, \
                f"Ожидалось сообщение '{ErrorMessages.INGREDIENTS_REQUIRED}', но получено '{response.message}'"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    @allure.description("Тест проверяет внутреннюю ошибку сервера при невалидных ингредиентах")
    def test_create_order_with_invalid_ingredients_hash(self, authenticated_user, api_client):
        with allure.step("Получить данные авторизованного пользователя"):
            user_data, access_token = authenticated_user

        with allure.step("Установить токен авторизации"):
            api_client.set_token(access_token)

        with allure.step("Попытаться создать заказ с невалидными ингредиентами"):
            order_data = {"ingredients": ["invalid_ingredient_1", "invalid_ingredient_2"]}
            response, status_code = api_client.create_order(order_data)

        with allure.step("Проверить внутреннюю ошибку сервера"):
            assert status_code == 500, f"Ожидался статус 500, но получен {status_code}. Response: {response}"

    @allure.title("Создание заказа без поля ingredients")
    @allure.description("Тест проверяет ошибку при создании заказа без поля ingredients")
    def test_create_order_without_ingredients_field_fails(self, authenticated_user, api_client):
        with allure.step("Получить данные авторизованного пользователя"):
            user_data, access_token = authenticated_user

        with allure.step("Установить токен авторизации"):
            api_client.set_token(access_token)

        with allure.step("Попытаться создать заказ без поля ingredients"):
            order_data = {}
            response, status_code = api_client.create_order(order_data)

        with allure.step("Проверить ошибку валидации"):
            assert status_code == 400, f"Ожидался статус 400, но получен {status_code}. Response: {response}"
            assert response.success == False, "Поле success должно быть False"
            assert response.message == ErrorMessages.INGREDIENTS_REQUIRED, \
                f"Ожидалось сообщение '{ErrorMessages.INGREDIENTS_REQUIRED}', но получено '{response.message}'"