# tests/test_login.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import LoginLocators

class TestLogin:
    def test_user_login(self, browser):
        # Открытие страницы
        browser.get("https://qa-desk.stand.praktikum-services.ru/")

        # Нажатие кнопки «Вход и регистрация»
        browser.find_element(*LoginLocators.LOGIN_REG_BUTTON).click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(LoginLocators.EMAIL_FIELD))

        # Заполнение поля Email и нажатие кнопки «Войти»
        browser.find_element(*LoginLocators.EMAIL_FIELD).send_keys("existing.user@example.com")
        browser.find_element(*LoginLocators.PASSWORD_FIELD).send_keys("Test1234")
        browser.find_element(*LoginLocators.LOGIN_BUTTON).click()

        # Проверка перехода на главную страницу и отображения аватара и имени
        assert browser.current_url == "https://qa-desk.stand.praktikum-services.ru/login"
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(LoginLocators.USER_AVATAR))
        assert browser.find_element(*LoginLocators.USER_AVATAR).is_displayed()
        assert browser.find_element(*LoginLocators.USER_NAME).text == "User."