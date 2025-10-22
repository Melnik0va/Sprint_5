# tests/test_logout.py

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import LoginLocators, LogoutLocators

class TestLogout:
    def test_user_logout(self, browser):
        # Авторизация под заранее созданным пользователем
        browser.get("https://qa-desk.stand.praktikum-services.ru/")

        # Нажатие кнопки «Вход и регистрация»
        browser.find_element(*LoginLocators.LOGIN_REG_BUTTON).click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(LoginLocators.EMAIL_FIELD))

        # Заполнение формы логина
        browser.find_element(*LoginLocators.EMAIL_FIELD).send_keys("existing3.user@example.com")
        browser.find_element(*LoginLocators.PASSWORD_FIELD).send_keys("Ckj;ysqGfhjkm")
        browser.find_element(*LoginLocators.LOGIN_BUTTON).click()

        # Ожидание перехода на главную страницу
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(LoginLocators.USER_AVATAR))

        # Нажатие кнопки «Выйти»
        browser.find_element(*LogoutLocators.LOGOUT_BUTTON).click()

        # Ожидание появления кнопки «Вход и регистрация» после выхода
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(LogoutLocators.LOGIN_REG_BUTTON))

        # Проверка: аватар и имя пользователя больше не отображаются
        assert not browser.find_elements(*LoginLocators.USER_AVATAR)  # Проверяем, что элементов аватара нет
        assert not browser.find_elements(*LoginLocators.USER_NAME)  # Проверяем, что элементов имени нет

        # Проверка: отображается кнопка «Вход и регистрация»
        login_reg_button = browser.find_element(*LogoutLocators.LOGIN_REG_BUTTON)
        assert login_reg_button.is_displayed()
        assert "Вход и регистрация"