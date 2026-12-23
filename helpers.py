import requests
import random
import string
from urls import PAGE_URL


# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def register_new_courier_and_return_login_password():
    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier', data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    # возвращаем список
    return login_pass

def generate_courier_data():
    return {
        "login": ''.join(random.choices(string.ascii_lowercase, k=10)),
        "password": ''.join(random.choices(string.ascii_lowercase, k=10)),
        "firstName": ''.join(random.choices(string.ascii_lowercase, k=10))
    }

def delete_courier(login, password):
    payload = {
        'login': login,
        'password': password
    }

    response = requests.post(f'{PAGE_URL}api/v1/courier/login', data=payload)

    assert response.status_code == 200, response.text

    courier_id = response.json()['id']

    delete_response = requests.delete(f'{PAGE_URL}api/v1/courier/{courier_id}')

    assert delete_response.status_code == 200, delete_response.text
