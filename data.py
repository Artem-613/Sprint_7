class Data:
    EXISTING_LOGIN = "test_user_123"
    EXISTING_PASSWORD = "password123" 
    EXISTING_FIRSTNAME = "ivan"
    
    # Ожидаемые ответы ошибок
    ERROR_DUPLICATE_COURIER = {'code': 409, 'message': 'Этот логин уже используется. Попробуйте другой.'}
    ERROR_MISSING_FIELDS_CREATE = {'code': 400, 'message': 'Недостаточно данных для создания учетной записи'}
    ERROR_MISSING_FIELDS_LOGIN = {'code': 400, 'message': 'Недостаточно данных для входа'}
    ERROR_ACCOUNT_NOT_FOUND = {'code': 404, 'message': 'Учетная запись не найдена'}
    
    # Данные для тестов логина
    WRONG_PASSWORD = "wrong_password"
    NONEXISTENT_LOGIN = "nonexistent_user"

class OrderData:
    order_data_grey_1 = {
        "firstName": "Иван",
        "lastName": "Иванов",
        "address": "Москва, ул. Ленина, 1",
        "metroStation": 4,
        "phone": "+79991234567",
        "rentTime": 3,
        "deliveryDate": "2024-12-12",
        "comment": "Тестовый заказ",
        "color": ["GREY"]
    }
    
    order_data_black_2 = {
        "firstName": "Петр",
        "lastName": "Петров", 
        "address": "Санкт-Петербург, Невский пр., 10",
        "metroStation": 5,
        "phone": "+79997654321",
        "rentTime": 2,
        "deliveryDate": "2024-12-13",
        "comment": "Второй тестовый заказ",
        "color": ["BLACK"]
    }
    
    order_data_two_colors_3 = {
        "firstName": "Сергей",
        "lastName": "Сергеев",
        "address": "Казань, ул. Баумана, 15", 
        "metroStation": 6,
        "phone": "+79995554433",
        "rentTime": 1,
        "deliveryDate": "2024-12-14",
        "comment": "Заказ с двумя цветами",
        "color": ["BLACK", "GREY"]
    }
    
    order_data_no_colors_4 = {
        "firstName": "Анна",
        "lastName": "Аннова",
        "address": "Екатеринбург, ул. Мира, 20",
        "metroStation": 7,
        "phone": "+79993332211", 
        "rentTime": 4,
        "deliveryDate": "2024-12-15",
        "comment": "Заказ без цвета"
    }