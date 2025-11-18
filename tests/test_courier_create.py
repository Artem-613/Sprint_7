import requests
import allure
import pytest
from urls import Urls
from helpers import create_random_login, create_random_password, create_random_firstname
from data import Data

class TestCourierCreate:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self):
        with allure.step('Сгенерировать данные для нового курьера'):
            payload = {
                'login': create_random_login(),
                'password': create_random_password(),
                'firstName': create_random_firstname()
            }
        
        with allure.step('Отправить POST запрос для создания курьера'):
            response = requests.post(Urls.URL_COURIER_CREATE, data=payload)
        
        with allure.step('Проверить статус код и тело ответа'):
            assert response.status_code == 201
            assert response.json() == {'ok': True}

    @allure.title('Ошибка при создании дубликата курьера')
    def test_create_duplicate_courier_error(self):
        with allure.step('Подготовить данные курьера'):
            payload = {
                'login': Data.EXISTING_LOGIN,
                'password': Data.EXISTING_PASSWORD,
                'firstName': Data.EXISTING_FIRSTNAME
            }
        
        with allure.step('Создать первого курьера'):
            requests.post(Urls.URL_COURIER_CREATE, data=payload)
        
        with allure.step('Попытаться создать дубликат курьера'):
            response = requests.post(Urls.URL_COURIER_CREATE, data=payload)
        
        with allure.step('Проверить ошибку конфликта'):
            assert response.status_code == 409
            assert response.json() == Data.ERROR_DUPLICATE_COURIER

    @allure.title('Ошибка при создании курьера без обязательных полей')
    @pytest.mark.parametrize('payload', [
        {'login': '', 'password': create_random_password(), 'firstName': create_random_firstname()},
        {'login': create_random_login(), 'password': '', 'firstName': create_random_firstname()}
    ])
    def test_create_courier_missing_required_fields(self, payload):
        with allure.step('Отправить запрос с отсутствующим обязательным полем'):
            response = requests.post(Urls.URL_COURIER_CREATE, data=payload)
        
        with allure.step('Проверить ошибку валидации'):
            assert response.status_code == 400
            assert response.json() == Data.ERROR_MISSING_FIELDS_CREATE