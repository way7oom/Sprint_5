import pytest
from selenium import webdriver
import random

#Открыть браузер и зайти на сайт:
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    
    yield driver
    driver.quit()

#Генерация данных:
@pytest.fixture
def user_data():
    random_number = random.randint(1000, 9999)
    return {
        "name": "Victor",
        "email": f"victor{random_number}@yandex.ru",
        "password": f"Pass{random_number}"
    }

@pytest.fixture
def user_error_password():
    random_number = random.randint(100, 999)
    return {
        "name": "Victor",
        "email": f"victor{random_number}@yandex.ru",
        "password": f"PW{random_number}"
    }

#Логин и пароль зарегистрированного пользователя:
@pytest.fixture
def reg_user():
    return {
        "email": f"rivan12345@yandex.ru",
        "password": f"A123456"
    }