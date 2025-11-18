import requests
import allure
import pytest
from urls import Urls
from helpers import create_random_login, create_random_password, create_random_firstname
from data import Data

class TestCourierLogin:

    @allure.title('Успешный логин курьера')
    def test_courier_login_success(self):
        # Сначала создаем курьера
        login = create_random_login()
        password = create_random_password()
        first_name = create_random_firstname()
        
        create_payload = {
            'login': login,
            'password': password,
            'firstName': first_name
        }
        requests.post(Urls.URL_COURIER_CREATE, data=create_payload)
        
        # Логинимся
        login_payload = {
            'login': login,
            'password': password
        }
        response = requests.post(Urls.URL_COURIER_LOGIN, data=login_payload)
        
        # Проверяем ответ
        assert response.status_code == 200
        response_data = response.json()
        assert 'id' in response_data
        assert isinstance(response_data['id'], int)

    @allure.title('Ошибка при логине с неправильным паролем')
    def test_courier_login_wrong_password(self):
        # Создаем курьера
        login = create_random_login()
        password = create_random_password()
        
        create_payload = {
            'login': login,
            'password': password,
            'firstName': create_random_firstname()
        }
        requests.post(Urls.URL_COURIER_CREATE, data=create_payload)
        
        # Пытаемся войти с неправильным паролем
        login_payload = {
            'login': login,
            'password': 'wrong_password'
        }
        response = requests.post(Urls.URL_COURIER_LOGIN, data=login_payload)
        
        assert response.status_code == 404
        assert response.json() == {'code': 404,'message': 'Учетная запись не найдена'}

    @allure.title('Ошибка при логине с неправильным логином')
    def test_courier_login_wrong_login(self):
        login_payload = {
            'login': 'nonexistent_user',
            'password': create_random_password()
        }
        response = requests.post(Urls.URL_COURIER_LOGIN, data=login_payload)
        
        assert response.status_code == 404
        assert response.json() == {'code': 404,'message': 'Учетная запись не найдена'}

    @allure.title('Ошибка при логине без обязательных полей')
    @pytest.mark.parametrize('payload', [
        {'login': '', 'password': create_random_password()},
        {'login': create_random_login(), 'password': ''}
    ])
    def test_courier_login_missing_required_fields(self, payload):
        response = requests.post(Urls.URL_COURIER_LOGIN, data=payload)
        assert response.status_code == 400
        assert response.json() == {'code': 400,'message': 'Недостаточно данных для входа'}