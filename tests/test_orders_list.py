import requests
import allure
from urls import Urls

class TestOrdersListGet:

    @allure.title('Проверка получения списка заказов')
    @allure.description('Проверяются код и тело ответа.')
    def test_orders_list_get_success(self):
        with allure.step('Отправить GET запрос для получения списка заказов'):
            response = requests.get(Urls.URL_ORDERS_LIST)
        
        with allure.step('Проверить статус код ответа'):
            assert response.status_code == 200
        
        with allure.step('Проверить структуру ответа'):
            response_data = response.json()
            assert 'orders' in response_data
            assert isinstance(response_data['orders'], list)
            
            if len(response_data['orders']) > 0:
                first_order = response_data['orders'][0]
                assert 'id' in first_order