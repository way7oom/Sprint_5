from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
class TestLoginFromPassword:
    #Перейди на сайт
    def test_driver(self, driver, reg_user):
        #Найти кнопку "Войти в аккаунт" и кликнуть по ней
        driver.find_element(*Locators.LOGIN_MAIN_BTN).click()

        #Найти кнопку "Восстановление пароля" и кликнуть по ней:
        driver.find_element(*Locators.FORGOT_PASSWORD_LINK).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.RECOVERY_HEADER))

        #Найти кнопку "Войти" и кликнуть по ней:
        driver.find_element(*Locators.INPUT_LINK).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_FORM_HEADER))

        #Заполняем поля email и пароль зарегистрированного пользователя:
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(reg_user['email'])
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(reg_user["password"])

        #Кликаем по кнопке "Войти":
        driver.find_element(*Locators.SUBMIT_LOGIN_BTN).click()
        input_account = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.ORDER_BTN))

        assert 'Оформить заказ' in input_account.text
        print("Проверка кнопки Войти через восстановление пароля прошла успешно")
