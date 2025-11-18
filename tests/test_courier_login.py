import requests
import allure
import pytest
from urls import Urls
from helpers import create_random_login, create_random_password, create_random_firstname
from data import Data

class TestCourierLogin:

    @allure.title('Успешный логин курьера')
    def test_courier_login_success(self):
        with allure.step('Сгенерировать учетные данные курьера'):
            login = create_random_login()
            password = create_random_password()
        
        with allure.step('Подготовить данные для регистрации'):
            create_payload = {
                'login': login,
                'password': password,
                'firstName': create_random_firstname()
            }
        
        with allure.step('Зарегистрировать нового курьера'):
            requests.post(Urls.URL_COURIER_CREATE, data=create_payload)
        
        with allure.step('Подготовить данные для авторизации'):
            login_payload = {
                'login': login,
                'password': password
            }
        
        with allure.step('Выполнить логин курьера'):
            response = requests.post(Urls.URL_COURIER_LOGIN, data=login_payload)
        
        with allure.step('Проверить успешную авторизацию'):
            assert response.status_code == 200
            response_data = response.json()
            assert 'id' in response_data
            assert isinstance(response_data['id'], int)

    @allure.title('Ошибка при логине с неверными данными')
    @pytest.mark.parametrize('login_data, expected_error', [
        (
            {'login': create_random_login(), 'password': Data.WRONG_PASSWORD},
            Data.ERROR_ACCOUNT_NOT_FOUND
        ),
        (
            {'login': Data.NONEXISTENT_LOGIN, 'password': create_random_password()},
            Data.ERROR_ACCOUNT_NOT_FOUND
        )
    ])
    def test_courier_login_invalid_credentials(self, login_data, expected_error):
        # Для первого случая создаем курьера
        if login_data['password'] == Data.WRONG_PASSWORD:
            with allure.step('Зарегистрировать курьера'):
                create_payload = {
                    'login': login_data['login'],
                    'password': create_random_password(),  # правильный пароль
                    'firstName': create_random_firstname()
                }
                requests.post(Urls.URL_COURIER_CREATE, data=create_payload)
        
        with allure.step('Попытаться войти с неверными данными'):
            response = requests.post(Urls.URL_COURIER_LOGIN, data=login_data)
        
        with allure.step('Проверить ошибку авторизации'):
            assert response.status_code == 404
            assert response.json() == expected_error

    @allure.title('Ошибка при логине без обязательных полей')
    @pytest.mark.parametrize('payload', [
        {'login': '', 'password': create_random_password()},
        {'login': create_random_login(), 'password': ''}
    ])
    def test_courier_login_missing_required_fields(self, payload):
        with allure.step('Отправить запрос логина без обязательного поля'):
            response = requests.post(Urls.URL_COURIER_LOGIN, data=payload)
        
        with allure.step('Проверить ошибку валидации'):
            assert response.status_code == 400
            assert response.json() == Data.ERROR_MISSING_FIELDS_LOGIN