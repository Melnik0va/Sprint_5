# tests/test_registration.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from locators.locators import RegistrationLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import uuid

class TestRegistration:
    def test_successful_registration(self, browser):
        # Открытие страницы
        browser.get("https://qa-desk.stand.praktikum-services.ru/") 

        # Нажатие кнопки «Вход и регистрация»
        browser.find_element(*RegistrationLocators.LOGIN_REG_BUTTON).click()

        # Нажатие кнопки «Нет аккаунта»
        browser.find_element(*RegistrationLocators.NO_ACCOUNT_BUTTON).click()

        # Генерация уникального email
        unique_email = f"user_{uuid.uuid4()}@test.com"

        # Заполнение формы регистрации
        browser.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(unique_email)
        browser.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys("Test1234")
        browser.find_element(*RegistrationLocators.CONFIRM_PASSWORD_FIELD).send_keys("Test1234")
        browser.find_element(*RegistrationLocators.CREATE_ACCOUNT_BUTTON).click()

        # Проверка перехода на главную страницу и отображения аватара и имени
        assert browser.current_url == "https://qa-desk.stand.praktikum-services.ru/regiatration"
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(RegistrationLocators.USER_AVATAR))
        assert browser.find_element(*RegistrationLocators.USER_AVATAR).is_displayed()
        assert browser.find_element(*RegistrationLocators.USER_NAME).text == "User."

    def test_registration_with_invalid_email(self, browser):
        # Открытие страницы
        browser.get("https://qa-desk.stand.praktikum-services.ru/")

        # Нажатие кнопки «Вход и регистрация»
        browser.find_element(*RegistrationLocators.LOGIN_REG_BUTTON).click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(RegistrationLocators.NO_ACCOUNT_BUTTON))

        # Нажатие кнопки «Нет аккаунта»
        browser.find_element(*RegistrationLocators.NO_ACCOUNT_BUTTON).click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_FIELD))

        # Заполнение поля Email некорректным значением
        invalid_email = "выф" 
        browser.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(invalid_email)

        # Нажатие кнопки «Создать аккаунт»
        browser.find_element(*RegistrationLocators.CREATE_ACCOUNT_BUTTON).click()

        # Ожидание появления состояния ошибки
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_ERROR_MESSAGE))

        # Проверка: поля выделены красным (проверка родительского div с классом ошибки)
        email_error_parent = browser.find_element(*RegistrationLocators.EMAIL_FIELD_ERROR_PARENT)
        password_error_parent = browser.find_element(*RegistrationLocators.PASSWORD_FIELD_ERROR_PARENT)
        confirm_password_error_parent = browser.find_element(*RegistrationLocators.CONFIRM_PASSWORD_FIELD_ERROR_PARENT)

        assert "input_inputError__fLUP9" in email_error_parent.get_attribute("class")
        assert "input_inputError__fLUP9" in password_error_parent.get_attribute("class")
        assert "input_inputError__fLUP9" in confirm_password_error_parent.get_attribute("class")

        # Проверка сообщения об ошибке под полем Email
        error_message = browser.find_element(*RegistrationLocators.EMAIL_ERROR_MESSAGE)
        assert error_message.is_displayed()
        assert "Ошибка" in error_message.text

    def test_registration_existing_user(self, browser):
        # Открытие страницы
        browser.get("https://qa-desk.stand.praktikum-services.ru/")

        # Нажатие кнопки «Вход и регистрация»
        browser.find_element(*RegistrationLocators.LOGIN_REG_BUTTON).click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(RegistrationLocators.NO_ACCOUNT_BUTTON))

        # Нажатие кнопки «Нет аккаунта»
        browser.find_element(*RegistrationLocators.NO_ACCOUNT_BUTTON).click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_FIELD))

        # Заполнение всех полей данными существующего пользователя
        existing_email = "existing3.user@example.com"  # Замени на реальный email существующего пользователя
        browser.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(existing_email)
        browser.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys("Ckj;ysqGfhjkm")
        browser.find_element(*RegistrationLocators.CONFIRM_PASSWORD_FIELD).send_keys("Ckj;ysqGfhjkm")

        # Нажатие кнопки «Создать аккаунт»
        browser.find_element(*RegistrationLocators.CREATE_ACCOUNT_BUTTON).click()

        # Ожидание появления состояния ошибки
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_ERROR_MESSAGE))

        # Проверка: поля выделены красным (проверка родительского div с классом ошибки)
        email_error_parent = browser.find_element(*RegistrationLocators.EMAIL_FIELD_ERROR_PARENT)
        password_error_parent = browser.find_element(*RegistrationLocators.PASSWORD_FIELD_ERROR_PARENT)
        confirm_password_error_parent = browser.find_element(*RegistrationLocators.CONFIRM_PASSWORD_FIELD_ERROR_PARENT)

        assert "input_inputError__fLUP9" in email_error_parent.get_attribute("class")
        assert "input_inputError__fLUP9" in password_error_parent.get_attribute("class")
        assert "input_inputError__fLUP9" in confirm_password_error_parent.get_attribute("class")

        # Проверка сообщения об ошибке под полем Email
        error_message = browser.find_element(*RegistrationLocators.EMAIL_ERROR_MESSAGE)
        assert error_message.is_displayed()
        assert "Ошибка" in error_message.text
