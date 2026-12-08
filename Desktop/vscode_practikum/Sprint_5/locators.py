from selenium.webdriver.common.by import By

class Locators:
    SB_URL = "https://stellarburgers.education-services.ru/"
    #ОБЩИЕ ЭЛЕМЕНТЫ
    LOGIN_MAIN_BTN = (By.XPATH, "//button[text()='Войти в аккаунт']") #Кнопка на главной
    PERSONAL_ACCOUNT_BTN = (By.XPATH, "//a[@href='/account']") #Кнопка "Личный кабинет" в шапке
    LOGIN_FORM_HEADER = (By.XPATH, "//h2[text()='Вход']") #Заголовок "Вход" на форме
    ORDER_BTN = (By.XPATH, "//button[text()='Оформить заказ']") #Маркер успешного входа
    SAVE_BTN = (By.XPATH, "//button[text()='Сохранить']") #Кнопка сохранить в "ЛИчном кабинете"
    CONST_BTN = (By.XPATH, "//p[text()='Конструктор']") #Кнопка конструктор
    BURGER = (By.XPATH, "//h1[text()='Соберите бургер']") #Переход на главную страницу
    LOGO_BTN = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a") #Переход по кнопке логотипа на главную страницу
    LOGOUT_BTN = (By.XPATH, "//button[text()='Выход']") #Кнопка "Выход" из личного кабинета
    
    #ФОРМА ВХОДА
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']") #Поле "Имя" в форме входа в аккаунт
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']") #Поле "Пароль" в форме входа в аккаунт
    SUBMIT_LOGIN_BTN = (By.XPATH, "//button[text()='Войти']") #Кнопка "Войти"

    #ФОРМА РЕГИСТРАЦИИ
    REG_BTN_TRANSITION = (By.XPATH, "//a[text()='Зарегистрироваться']") #Переход на форму регистрации
    REG_NAME_INPUT = (By.XPATH, "(//input[@name='name'])[1]") #Поле 'Имя'
    REG_EMAIL_INPUT = (By.XPATH, "(//input[@name='name'])[2]") #Поле 'email'
    REG_PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']") #Поле 'Пароль'
    REG_SUBMIT_BTN = (By.XPATH, "//button[text()='Зарегистрироваться']") #Кнопка "Зарегистрироваться"
    REG_ERROR_TEXT = (By.XPATH, "//p[@class='input__error text_type_main-default']") #Ошибка некорректного пароля

    #ВОССТАНОВЛЕНИЕ ПАРОЛЯ
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[@href='/forgot-password']") #Ссылка на востановление пароля
    INPUT_LINK = (By.XPATH, "//a[@href='/login']") #Кнопка "Войти" 
    RECOVERY_HEADER = (By.XPATH, "//h2[text()='Восстановление пароля']") #Форма восстановления пароля

    #МЕНЮ НА ГЛАВНОЙ СТРАНИЦЕ
    HDG_BULKI = (By.XPATH, "//h2[text()='Булки']") #Заголовок меню с "Булками"
    HDG_SAUCE = (By.XPATH, "//h2[text()='Соусы']") #Заголовок меню с "Соусами"
    HDG_FILLINGS = (By.XPATH, "//h2[text()='Начинки']") #Заголовок меню с "Начинками"
    BULKI_BTN = (By.XPATH, "//span[text()='Булки']") #Кнопка "Булки" на панели в меню на главной странице
    SAUCE_BTN = (By.XPATH, "//span[text()='Соусы']") #Кнопка "Соусы" на панели в меню на главной странице
    FILLINGS_BTN = (By.XPATH, "//span[text()='Начинки']") #Кнопка "Начинки" на панели в меню на главной странице
    