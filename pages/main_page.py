import allure
from selenium.webdriver.common.keys import Keys

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Принимаем куки')
    def accept_cookie(self):
        self.click_to_element(MainPageLocators.button_cookie)

    @allure.step('Нажимаем на вопрос по ID')
    def click_question(self, question_id):
        locator = self.format_locators(MainPageLocators.question_locator, question_id)
        self.click_to_element(locator)

    @allure.step('Получаем ответ на вопрос')
    def get_answer_text(self, question_id):
        locator = self.format_locators(MainPageLocators.answer_locator, question_id)
        return self.get_text_from_element(locator)

    @allure.step('Проверяем ответ на вопрос')
    def check_answer_for_question(self, question_id):
        self.click_question(question_id)
        return self.get_answer_text(question_id)

    @allure.step('Нажимаем на верхнюю кнопку Заказать')
    def click_for_order_button_up(self):
        self.click_to_element(MainPageLocators.order_button_up)

    @allure.step('Нажимаем на нижнюю кнопку Заказать')
    def click_for_order_button_down(self):
        self.click_to_element(MainPageLocators.order_button_down)

    @allure.step('Прокручиваем к нижней кнопке Заказать')
    def scroll_for_order_button_down(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    @allure.step('Создаем заказ')
    def created_order(self, button):
        self.click_to_element(button)