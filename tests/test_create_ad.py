# tests/test_create_ad.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import LoginLocators, CreateAdLocators
from selenium.webdriver.common.action_chains import ActionChains

class TestCreateAd:
    def test_create_ad_unauthorized(self, browser):
        # Открытие страницы
        browser.get("https://qa-desk.stand.praktikum-services.ru/")

        # Нажатие кнопки «Разместить объявление»
        browser.find_element(*CreateAdLocators.PLACE_AD_BUTTON).click()

        # Ожидание появления модального окна с сообщением
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(CreateAdLocators.MODAL_AUTH_MESSAGE))

        # Проверка: отображается модальное окно с заголовком
        modal_message = browser.find_element(*CreateAdLocators.MODAL_AUTH_MESSAGE)
        assert modal_message.is_displayed()
        assert "Чтобы разместить объявление, авторизуйтесь" in modal_message.text

    def test_create_ad_authorized(self, browser):
        # Авторизация под заранее созданным пользователем
        browser.get("https://qa-desk.stand.praktikum-services.ru/")

        # Нажатие кнопки «Вход и регистрация»
        browser.find_element(*LoginLocators.LOGIN_REG_BUTTON).click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(LoginLocators.EMAIL_FIELD))

        # Заполнение формы логина
        browser.find_element(*LoginLocators.EMAIL_FIELD).send_keys("existing3.user@example.com")  # Замени на реальный email
        browser.find_element(*LoginLocators.PASSWORD_FIELD).send_keys("Ckj;ysqGfhjkm")  # Замени на реальный пароль
        browser.find_element(*LoginLocators.LOGIN_BUTTON).click()

        # Ожидание перехода на главную страницу
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(LoginLocators.USER_AVATAR))

        # Нажатие кнопки «Разместить объявление»
        browser.find_element(*CreateAdLocators.PLACE_AD_BUTTON).click()

        # Ожидание появления формы создания объявления
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(CreateAdLocators.TITLE_FIELD))

        # Заполнение всех полей формы
        browser.find_element(*CreateAdLocators.TITLE_FIELD).send_keys("Тестовое объявление")
        browser.find_element(*CreateAdLocators.DESCRIPTION_FIELD).send_keys("Описание тестового товара")
        browser.find_element(*CreateAdLocators.PRICE_FIELD).send_keys("1000")  # Числовой формат

        # Выбор "Категория" (Книги)
        browser.find_element(*CreateAdLocators.CATEGORY_DROPDOWN_INPUT)
        category_button = browser.find_element(*CreateAdLocators.CATEGORY_DROPDOWN_BUTTON)
        category_button.click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(CreateAdLocators.CATEGORY_OPTION))
        browser.find_element(*CreateAdLocators.CATEGORY_OPTION).click()

        # Выбор "Город" (Казань)
        browser.find_element(*CreateAdLocators.CITY_DROPDOWN_INPUT)
        city_button = browser.find_element(*CreateAdLocators.CITY_DROPDOWN_BUTTON)
        city_button.click()
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(CreateAdLocators.CITY_OPTION))
        browser.find_element(*CreateAdLocators.CITY_OPTION).click()

        # Выбор RadioButton "Состояние товара"
        browser.find_element(*CreateAdLocators.CONDITION_RADIO).click()

        # Нажатие кнопки "Опубликовать"
        browser.find_element(*CreateAdLocators.PUBLISH_BUTTON).click()

        # Ожидание успешной публикации
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(CreateAdLocators.PROFILE_LINK))

        # Переход в профиль пользователя с проверкой кликабельности
        profile_link = WebDriverWait(browser, 10).until(EC.element_to_be_clickable(CreateAdLocators.PROFILE_LINK))
        ActionChains(browser).move_to_element(profile_link).click().perform()

        # Ожидание загрузки профиля и прокрутка до блока "Мои объявления"
        my_ads_block = WebDriverWait(browser, 10).until(EC.visibility_of_element_located(CreateAdLocators.MY_ADS_BLOCK))
        browser.execute_script("arguments[0].scrollIntoView(true);", my_ads_block)
        ActionChains(browser).scroll_to_element(CreateAdLocators.SCROLL_PAGE)
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located(CreateAdLocators.SCROLL_PAGE))
        # Проверка: в блоке "Мои объявления" отображается созданное объявление
        ad_items = browser.find_elements(*CreateAdLocators.AD_ITEM)
        assert len(ad_items) > 0, "Созданное объявление не отображается в блоке 'Мои объявления'"
        assert any("Тестовое объявление" in item.text for item in ad_items), "Название объявления не найдено"