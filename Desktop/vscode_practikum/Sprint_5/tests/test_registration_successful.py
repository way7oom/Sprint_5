from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
class TestRegistrationSuccsess:
    #Перейди на сайт
    def test_user_data(self, driver, user_data):

        #Найти кнопку "Войти в аккаунт" и кликнуть по ней
        driver.find_element(*Locators.LOGIN_MAIN_BTN).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_FORM_HEADER))

        #Найти кнопку "Зарегистрироваться" и кликнуть по ней
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(Locators.REG_BTN_TRANSITION)).click()
        
        #Заполнить поля регистрации:
        driver.find_element(*Locators.REG_NAME_INPUT).send_keys(user_data["name"])
        driver.find_element(*Locators.REG_EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*Locators.REG_PASSWORD_INPUT).send_keys(user_data["password"])

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.REG_SUBMIT_BTN)).click()
        login_header = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_FORM_HEADER))

        assert 'Вход' in login_header.text
        print(f"Регистрация прошла успешно")
