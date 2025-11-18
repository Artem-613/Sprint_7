import requests
import allure
import pytest
from urls import Urls
from helpers import create_random_login, create_random_password, create_random_firstname
from data import Data

class TestCourierCreate:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self):
        payload = {
            'login': create_random_login(),
            'password': create_random_password(),
            'firstName': create_random_firstname()
        }
        response = requests.post(Urls.URL_COURIER_CREATE, data=payload)
        
        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Ошибка при создании дубликата курьера')
    def test_create_duplicate_courier_error(self):
        # Сначала создаем курьера
        payload = {
            'login': Data.EXISTING_LOGIN,
            'password': Data.EXISTING_PASSWORD,
            'firstName': Data.EXISTING_FIRSTNAME
        }
        requests.post(Urls.URL_COURIER_CREATE, data=payload)
        
        # Пытаемся создать такого же еще раз
        response = requests.post(Urls.URL_COURIER_CREATE, data=payload)
        
        assert response.status_code == 409
        assert response.json() == {'code': 409, 'message': 'Этот логин уже используется. Попробуйте другой.'}

    @allure.title('Ошибка при создании курьера без обязательных полей')
    @pytest.mark.parametrize('payload', [
    {'login': '', 'password': create_random_password(), 'firstName': create_random_firstname()},
    {'login': create_random_login(), 'password': '', 'firstName': create_random_firstname()}
    ])
    def test_create_courier_missing_required_fields(self, payload):
        response = requests.post(Urls.URL_COURIER_CREATE, data=payload)
        assert response.status_code == 400