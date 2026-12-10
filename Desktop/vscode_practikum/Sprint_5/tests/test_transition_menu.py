from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
class TestTransitionMenu:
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
    
        #Найти кнопку "Соусы" на главной странице в меню и кликнуть по ней
        driver.find_element(*Locators.SAUCE_BTN).click()
        sauce = driver.find_element(*Locators.HDG_SAUCE)
        driver.execute_script("arguments[0].click;", sauce)
        sauce_heading = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.HDG_SAUCE))
        assert sauce_heading.is_displayed()
        assert "Соусы" in sauce_heading.text
        print("Вкладка Соусы успешно проверена")

        #Найти кнопку "Начинки" на главной странице в меню и кликнуть по ней
        driver.find_element(*Locators.FILLINGS_BTN).click()
        filling = driver.find_element(*Locators.HDG_FILLINGS)
        driver.execute_script("arguments[0].click;", filling)
        fillings_heading = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.HDG_FILLINGS))
        assert fillings_heading.is_displayed() 
        assert "Начинки" in fillings_heading.text
        print("Вкладка Начинки успешно проверена")
        
        #Найти кнопку "Бургер" на главной странице в меню и кликнуть по ней 
        driver.find_element(*Locators.BULKI_BTN).click()
        bulki = driver.find_element(*Locators.HDG_BULKI)
        driver.execute_script("arguments[0].scrollIntoView();", bulki) 
        bulki_heading = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.HDG_BULKI))
        assert bulki_heading.is_displayed() 
        assert "Булки" in bulki_heading.text
        print("Вкладка бургер успешно проверена")

