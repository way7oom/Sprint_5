from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
class TestRegistrationConstruction:
    #Перейди на сайт
    def test_reg_user(self, driver, reg_user):

        #Найти кнопку "Войти в аккаунт" и кликнуть по ней
        driver.find_element(*Locators.LOGIN_MAIN_BTN).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_FORM_HEADER))

        #Заполняем поля email и пароль зарегистрированного пользователя:
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(reg_user['email'])
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(reg_user["password"])

        #Найти кнопку "Войти" и кликнуть по ней:
        driver.find_element(*Locators.SUBMIT_LOGIN_BTN).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.ORDER_BTN))

        #Найти кнопку "Личный кабинет" на главной странице и кликнуть по ней:
        driver.find_element(*Locators.PERSONAL_ACCOUNT_BTN).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.SAVE_BTN))

        driver.find_element(*Locators.CONST_BTN).click()
        const_btn = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.BURGER))

        assert 'Соберите бургер' in const_btn.text
        print("Проверка перехода из личного кабинета в конструктор прошла успешно")
