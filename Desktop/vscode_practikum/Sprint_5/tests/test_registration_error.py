from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
class TestRegistrationError:
    #Перейди на сайт
    def test_user_error_password(self, driver, user_error_password):
        #Найти кнопку "Войти в аккаунт" и кликнуть по ней
        driver.find_element(*Locators.LOGIN_MAIN_BTN).click()

        #Найти кнопку "Зарегистрироваться" и кликнуть по ней
        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(Locators.REG_BTN_TRANSITION)).click()
        
        #Заполнить поля регистрации c невалидным значением пароля:
        driver.find_element(*Locators.REG_NAME_INPUT).send_keys(user_error_password["name"])
        driver.find_element(*Locators.REG_EMAIL_INPUT).send_keys(user_error_password["email"])
        driver.find_element(*Locators.REG_PASSWORD_INPUT).send_keys(user_error_password["password"])

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.REG_SUBMIT_BTN)).click()
        error_password = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.REG_ERROR_TEXT))
        
        assert 'Некорректный пароль' in error_password.text
        print("'Некорректный пароль'")
