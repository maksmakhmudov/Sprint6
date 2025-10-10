import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step('Находим элемент с ожиданием')
    def find_element_with_wait(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Кликаем на элемент')
    def click_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        element.click()

    @allure.step('Добавляем текст в элемент')
    def add_text_to_element(self, locator, text):
        element = self.find_element_with_wait(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Получаем текст элемента')
    def get_text_from_element(self, locator):
        element = self.find_element_with_wait(locator)
        return element.text

    @allure.step('Форматируем локаторы')
    def format_locators(self, locator, value):
        by, selector = locator
        return by, selector.format(value)