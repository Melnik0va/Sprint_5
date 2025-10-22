# locators/locators.py
from selenium.webdriver.common.by import By


class RegistrationLocators:
    LOGIN_REG_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    EMAIL_FIELD = (By.XPATH, "//input[@name='email' and @placeholder='Введите Email']")
    PASSWORD_FIELD = (By.XPATH, "//input[@name='password' and @placeholder='Пароль']")
    CONFIRM_PASSWORD_FIELD = (By.XPATH, "//input[@name='submitPassword' and @placeholder='Повторите пароль']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
    USER_AVATAR = (By.XPATH, "//button[@class='circleSmall']")
    USER_NAME = (By.XPATH, "//h3[@class='profileText name' and text()='User.']")

    EMAIL_ERROR_MESSAGE = (By.XPATH, "//span[contains(text(), 'Ошибка')]")
    EMAIL_FIELD_ERROR_PARENT = (By.XPATH, "//input[@name='email' and @placeholder='Введите Email']/ancestor::div[contains(@class, 'input_inputError__fLUP9')]")
    PASSWORD_FIELD_ERROR_PARENT = (By.XPATH, "//input[@name='password' and @placeholder='Пароль']/ancestor::div[contains(@class, 'input_inputError__fLUP9')]")
    CONFIRM_PASSWORD_FIELD_ERROR_PARENT = (By.XPATH, "//input[@name='submitPassword' and @placeholder='Повторите пароль']/ancestor::div[contains(@class, 'input_inputError__fLUP9')]")


class LoginLocators:
    LOGIN_REG_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    EMAIL_FIELD = (By.XPATH, "//input[@name='email' and @placeholder='Введите Email']")
    PASSWORD_FIELD = (By.XPATH, "//input[@name='password' and @placeholder='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    USER_AVATAR = (By.XPATH, "//button[@class='circleSmall']")
    USER_NAME = (By.XPATH, "//h3[@class='profileText name' and text()='User.']")
    PLACE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")  # Кнопка для проверки расположения аватара


class LogoutLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
    LOGIN_REG_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")


class CreateAdLocators:
    PLACE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    MODAL_AUTH_MESSAGE = (By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")
    TITLE_FIELD = (By.XPATH, "//input[@name='name' and @placeholder='Название']")
    DESCRIPTION_FIELD = (By.XPATH, "//textarea[@name='description' and @placeholder='Описание товара']")
    PRICE_FIELD = (By.XPATH, "//input[@name='price' and @placeholder='Стоимость']")
    CATEGORY_DROPDOWN_INPUT = (By.XPATH, "//input[@name='category' and @readonly='']")
    CATEGORY_DROPDOWN_BUTTON = (By.XPATH, "//input[@name='category' and @readonly='']/following-sibling::button")
    CATEGORY_OPTION = (By.XPATH, "//button[contains(@class, 'dropDownMenu_btn__o8ARs') and .//span[text()='Книги']]")
    CITY_DROPDOWN_INPUT = (By.XPATH, "//input[@name='city' and @readonly='']")
    CITY_DROPDOWN_BUTTON = (By.XPATH, "//input[@name='city' and @readonly='']/following-sibling::button")
    CITY_OPTION = (By.XPATH, "//button[contains(@class, 'dropDownMenu_btn__o8ARs') and .//span[text()='Казань']]")
    CONDITION_RADIO = (By.XPATH, "//div[@class='radioUnput_inputRegular__FbVbr']")
    PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
    PROFILE_LINK = (By.XPATH, "//button[@class='circleSmall']")
    MY_ADS_BLOCK = (By.XPATH, "//h1[@class='h1' and text()='Мои объявления']")
    SCROLL_PAGE = (By.XPATH, "//a[contains(text(), 'О нас')]")
    AD_ITEM = (By.XPATH, "//div[@class='description']")
